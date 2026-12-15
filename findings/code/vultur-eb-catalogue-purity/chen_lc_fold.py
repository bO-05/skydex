#!/usr/bin/env python3
"""
Chen ZTF EB purity audit: light-curve fold workstream only.
Implements frozen gates in GATES.md exactly as documented in lc_fold.log header.
Fetch: IRSA ZTF r-band, POS=CIRCLE ra dec 0.0014 deg (~5.04 arcsec radius),
BAD_CATFLAGS_MASK=32768. Max 6 concurrent, retries with backoff, per-target
checkpoint in lc_cache/ (resume: existing non-empty cache file is reused).
"""
import csv, io, json, math, os, sys, time, threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import quote

import numpy as np
import pandas as pd
import requests

BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "sample.csv"
CACHE = BASE / "lc_cache"
OUT = BASE / "lc_fold.csv"
LOG = BASE / "lc_fold.log"
CACHE.mkdir(exist_ok=True)

log_lock = threading.Lock()
log_lines = []
def log(msg):
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    with log_lock:
        log_lines.append(line)
        print(line, flush=True)

HEADER_NOTES = """Chen ZTF EB purity audit - LC fold workstream
Gates: GATES.md (frozen 2026-12-14), implemented as written. Interpretation notes:
- Query radius 0.0014 deg = 5.04 arcsec (per task); oid chosen = nearest oid
  (median ra/dec of its epochs) to Chen position, required <=5 arcsec.
- Clean: catflags==0, 0<magerr<0.25, then |mag - median|<=1.5 where median is
  over epochs passing catflags+magerr cuts. Identical for SR controls.
- Phase = ((mjd-T0)/Per) mod 1. EA (and SR controls, per task): in-eclipse
  circular phase distance to 0 <0.05; reference phase in [0.15,0.85] excluding
  [0.45,0.55]. Depth = mean(in)-mean(ref).
- EW: minima windows dist<0.05 to phase 0 and 0.5; maxima windows dist<0.05
  to 0.25 and 0.75. Depth = mean(mean_min1,mean_min2)-mean(mean_max1,mean_max2)
  (unweighted mean of window means, per 'mean of two minima windows vs maxima').
- Depth error: per-window scatter std(ddof=1)/sqrt(N); EA quadrature of the two
  windows; EW quadrature of (window_err/2) over the four windows. NaN if any
  required window has N<2 (credible count gate fails anyway in that case).
- Credible: >=100 clean; EA/SR >=8 in-eclipse; EW >=8 in EACH minima window
  (combined >=16, literal reading of GATES.md); >=3 distinct eclipse nights
  (unique floor(mjd) among in-eclipse/minima epochs); depth>=0.08 mag;
  depth>=5*depth_err; depth>=3*shift_depth (windows shifted +0.25 phase,
  i.e. phases recomputed as phase-0.25; pass if shift_depth<=0);
  odd/even primary-depth ratio in [0.4,2.5] when both parities have >=4
  primary epochs, else waived (waived IDs listed at end of log).
  Odd/even: cycle=floor((mjd-T0)/Per) parity among primary-window epochs
  (EA/SR in-eclipse; EW phase-0 minima only); each parity depth vs the full
  reference/maxima mean. Ratio=odd_depth/even_depth.
- Alias: same fold/depth definition at Per/2 and 2Per (same T0);
  alias_flag if either alias depth >1.5*depth(Per). Not in credible gate.
- Unmeasurable (credible=False, excluded from purity denominator):
  fetch_error, no oid within 5 arcsec, no clean epochs, or any window needed
  for depth empty (depth undefined). Failing count/depth/shift/odd-even gates
  with a computable depth = measurable but not credible.
- n_epochs_raw = epochs returned for chosen oid before cleaning
  (if no oid chosen: total rows returned).
- Fetch history: run 1 (6 concurrent) was SIGTERM-killed by the runtime after
  ~115 min with 131/180 checkpointed in lc_cache/ and repeated local-proxy
  disconnects on slow IRSA responses; resumed from cache at lower
  parallelism. Per-run stdout preserved in lc_fold_run*_stdout.txt; this log
  contains the final (completing) run.
"""

def fetch_one(row, retries=int(os.environ.get("LC_RETRIES", "4"))):
    """Return (path_or_None, error_str). Checkpoint to CACHE/<ID>.csv."""
    tid = row["ID"]
    cache_path = CACHE / f"{tid}.csv"
    if cache_path.exists() and cache_path.stat().st_size > 0:
        # validate it parses / has expected header or is a valid empty result
        try:
            head = cache_path.read_text(errors="replace")[:2000]
            if "oid" in head or head.strip() == "":
                return cache_path, ""
        except Exception:
            pass
    pos = f"CIRCLE {row['RAJ2000']} {row['DEJ2000']} 0.0014"
    url = ("https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?"
           f"POS={quote(pos)}&BANDNAME=r&FORMAT=csv&BAD_CATFLAGS_MASK=32768")
    last_err = ""
    for attempt in range(retries):
        try:
            t0 = time.time()
            r = requests.get(url, timeout=300,
                             headers={"User-Agent": "chen-purity-audit/1.0"})
            dt = time.time() - t0
            if r.status_code != 200:
                last_err = f"HTTP {r.status_code}: {r.text[:200]!r}"
                log(f"{tid} attempt {attempt+1} {last_err} ({dt:.1f}s)")
            else:
                text = r.text
                # IRSA may return an error page with 200; check header
                first = text.lstrip().splitlines()[0] if text.strip() else ""
                if text.strip() and "oid" not in first:
                    last_err = f"unexpected response head: {first[:200]!r}"
                    log(f"{tid} attempt {attempt+1} {last_err} ({dt:.1f}s)")
                else:
                    tmp = cache_path.with_suffix(".tmp")
                    tmp.write_text(text)
                    tmp.replace(cache_path)
                    log(f"{tid} fetched {len(text)} bytes in {dt:.1f}s "
                        f"(attempt {attempt+1})")
                    return cache_path, ""
        except Exception as e:
            last_err = f"{type(e).__name__}: {e}"
            log(f"{tid} attempt {attempt+1} error {last_err}")
        if attempt < retries - 1:
            wait = min(120, 10 * (2 ** attempt))
            log(f"{tid} backoff {wait}s")
            time.sleep(wait)
    return None, last_err

def sep_arcsec(ra1, dec1, ra2, dec2):
    # small-angle, exact enough at arcsec scales; use haversine for safety
    r = math.pi / 180.0
    dra = (ra1 - ra2) * r; ddec = (dec1 - dec2) * r
    a = (math.sin(ddec/2)**2 +
         math.cos(dec1*r) * math.cos(dec2*r) * math.sin(dra/2)**2)
    return 2 * math.asin(min(1.0, math.sqrt(a))) / r * 3600.0

def circ_dist(phase, center):
    d = np.abs(phase - center) % 1.0
    return np.minimum(d, 1.0 - d)

def window_stats(mags):
    """(mean, err) with err=std(ddof=1)/sqrt(N); nan err if N<2."""
    n = len(mags)
    if n == 0:
        return np.nan, np.nan
    mean = float(np.mean(mags))
    if n < 2:
        return mean, np.nan
    return mean, float(np.std(mags, ddof=1) / math.sqrt(n))

def depth_at(mjd, mag, per, t0, typ, phase_shift=0.0):
    """Return dict with depth, err, window masks/counts for a fold.
    phase_shift: windows shifted by +phase_shift (implemented as phase-shift).
    """
    phase = (((mjd - t0) / per) % 1.0 - phase_shift) % 1.0
    if typ == "EW":
        masks = {
            "min1": circ_dist(phase, 0.0) < 0.05,
            "min2": circ_dist(phase, 0.5) < 0.05,
            "max1": circ_dist(phase, 0.25) < 0.05,
            "max2": circ_dist(phase, 0.75) < 0.05,
        }
        stats = {k: window_stats(mag[m]) for k, m in masks.items()}
        if any(np.isnan(stats[k][0]) for k in masks):
            depth, err = np.nan, np.nan
        else:
            depth = ((stats["min1"][0] + stats["min2"][0]) / 2
                     - (stats["max1"][0] + stats["max2"][0]) / 2)
            errs = [stats[k][1] for k in masks]
            err = (math.sqrt(sum((e/2)**2 for e in errs))
                   if all(np.isfinite(errs)) else np.nan)
        ref_mean = ((stats["max1"][0] + stats["max2"][0]) / 2
                    if np.isfinite(stats["max1"][0]) and np.isfinite(stats["max2"][0])
                    else np.nan)
        return dict(depth=depth, err=err, masks=masks, phase=phase,
                    ref_mean=ref_mean,
                    primary_mask=masks["min1"],
                    eclipse_mask=masks["min1"] | masks["min2"])
    else:  # EA and SR-as-EA
        in_mask = circ_dist(phase, 0.0) < 0.05
        ref_mask = ((phase >= 0.15) & (phase <= 0.85)
                    & ~((phase >= 0.45) & (phase <= 0.55)))
        in_mean, in_err = window_stats(mag[in_mask])
        ref_mean, ref_err = window_stats(mag[ref_mask])
        if np.isnan(in_mean) or np.isnan(ref_mean):
            depth, err = np.nan, np.nan
        else:
            depth = in_mean - ref_mean
            err = (math.sqrt(in_err**2 + ref_err**2)
                   if np.isfinite(in_err) and np.isfinite(ref_err) else np.nan)
        return dict(depth=depth, err=err,
                    masks={"in": in_mask, "ref": ref_mask}, phase=phase,
                    ref_mean=ref_mean, primary_mask=in_mask,
                    eclipse_mask=in_mask)

def analyse(row, cache_path, fetch_error, df_override=None, oid_label=None,
            sep_override=None):
    out = dict(ID=row["ID"], role=row["role"], stratum=row["stratum"],
               Type=row["Type"], oid="", oid_sep_arcsec=np.nan,
               n_epochs_raw=0, n_clean=0, n_in_eclipse=0, n_eclipse_nights=0,
               depth_mag=np.nan, depth_err=np.nan, depth_snr=np.nan,
               shift_depth_mag=np.nan, odd_depth=np.nan, even_depth=np.nan,
               odd_even_ratio=np.nan, depth_half_period=np.nan,
               depth_double_period=np.nan, alias_flag=False, credible=False,
               unmeasurable_reason="", fetch_error=fetch_error or "")
    if fetch_error or (cache_path is None and df_override is None):
        out["unmeasurable_reason"] = "fetch_error"
        return out, False
    if df_override is not None:
        # sensitivity diagnostic only: caller supplies pre-merged epochs;
        # all rows treated as the chosen source, gate logic below unchanged
        df = df_override
        if len(df) == 0:
            out["unmeasurable_reason"] = "no_oid_within_5arcsec"
            return out, False
        out["oid"] = oid_label if oid_label is not None else "merged"
        out["oid_sep_arcsec"] = (round(sep_override, 3)
                                 if sep_override is not None else np.nan)
        out["n_epochs_raw"] = int(len(df))
        return _analyse_epochs(row, df, out)
    text = Path(cache_path).read_text(errors="replace")
    if not text.strip():
        out["unmeasurable_reason"] = "no_oid_within_5arcsec"
        return out, False
    try:
        df = pd.read_csv(io.StringIO(text))
    except Exception as e:
        out["fetch_error"] = f"parse_error: {e}"
        out["unmeasurable_reason"] = "fetch_error"
        return out, False
    if len(df) == 0 or "oid" not in df.columns:
        out["n_epochs_raw"] = int(len(df))
        out["unmeasurable_reason"] = "no_oid_within_5arcsec"
        return out, False
    # nearest oid by median position
    ra0, dec0 = float(row["RAJ2000"]), float(row["DEJ2000"])
    best = None
    for oid, g in df.groupby("oid"):
        sep = sep_arcsec(ra0, dec0, float(g["ra"].median()),
                         float(g["dec"].median()))
        if best is None or sep < best[1]:
            best = (oid, sep, g)
    oid, sep, g = best
    if sep > 5.0:
        out["n_epochs_raw"] = int(len(df))
        out["oid_sep_arcsec"] = round(sep, 3)
        out["unmeasurable_reason"] = "no_oid_within_5arcsec"
        return out, False
    out["oid"] = int(oid) if float(oid).is_integer() else oid
    out["oid_sep_arcsec"] = round(sep, 3)
    out["n_epochs_raw"] = int(len(g))
    return _analyse_epochs(row, g, out)

def _analyse_epochs(row, g, out):
    # clean
    gg = g[(g["catflags"] == 0) & (g["magerr"] > 0) & (g["magerr"] < 0.25)].copy()
    if len(gg) == 0:
        out["unmeasurable_reason"] = "no_clean_epochs"
        return out, False
    med = gg["mag"].median()
    gg = gg[np.abs(gg["mag"] - med) <= 1.5]
    out["n_clean"] = int(len(gg))
    if len(gg) == 0:
        out["unmeasurable_reason"] = "no_clean_epochs"
        return out, False
    mjd = gg["mjd"].to_numpy(dtype=float)
    mag = gg["mag"].to_numpy(dtype=float)
    per, t0, typ = float(row["Per"]), float(row["T0"]), row["Type"]
    main = depth_at(mjd, mag, per, t0, typ)
    out["n_in_eclipse"] = int(main["eclipse_mask"].sum())
    out["n_eclipse_nights"] = int(len(np.unique(
        np.floor(mjd[main["eclipse_mask"]])))) if out["n_in_eclipse"] else 0
    # empty-window check
    if typ == "EW":
        empty = [k for k, m in main["masks"].items() if m.sum() == 0]
    else:
        empty = [k for k, m in main["masks"].items() if m.sum() == 0]
    if empty:
        out["unmeasurable_reason"] = "empty_window:" + ",".join(empty)
        # still record alias/shift if computable? depth undefined -> leave nan
        return out, False
    out["depth_mag"] = main["depth"]
    out["depth_err"] = main["err"]
    out["depth_snr"] = (main["depth"] / main["err"]
                        if np.isfinite(main["err"]) and main["err"] > 0 else np.nan)
    shift = depth_at(mjd, mag, per, t0, typ, phase_shift=0.25)
    out["shift_depth_mag"] = shift["depth"]
    half = depth_at(mjd, mag, per / 2, t0, typ)
    double = depth_at(mjd, mag, per * 2, t0, typ)
    out["depth_half_period"] = half["depth"]
    out["depth_double_period"] = double["depth"]
    out["alias_flag"] = bool(
        (np.isfinite(half["depth"]) and half["depth"] > 1.5 * main["depth"]) or
        (np.isfinite(double["depth"]) and double["depth"] > 1.5 * main["depth"]))
    # odd/even primary
    cycles = np.floor((mjd - t0) / per).astype(np.int64)
    prim = main["primary_mask"]
    odd_m = prim & (cycles % 2 == 1)
    even_m = prim & (cycles % 2 == 0)
    n_odd, n_even = int(odd_m.sum()), int(even_m.sum())
    if n_odd > 0:
        out["odd_depth"] = float(np.mean(mag[odd_m]) - main["ref_mean"])
    if n_even > 0:
        out["even_depth"] = float(np.mean(mag[even_m]) - main["ref_mean"])
    if n_odd > 0 and n_even > 0 and out["even_depth"] != 0:
        out["odd_even_ratio"] = out["odd_depth"] / out["even_depth"]
    oe_waived = not (n_odd >= 4 and n_even >= 4)
    # credible gate
    if typ == "EW":
        count_ok = (main["masks"]["min1"].sum() >= 8
                    and main["masks"]["min2"].sum() >= 8)
    else:
        count_ok = out["n_in_eclipse"] >= 8
    oe_ok = True if oe_waived else (
        np.isfinite(out["odd_even_ratio"])
        and 0.4 <= out["odd_even_ratio"] <= 2.5)
    shift_ok = (np.isfinite(shift["depth"])
                and (shift["depth"] <= 0
                     or main["depth"] >= 3 * shift["depth"]))
    out["credible"] = bool(
        out["n_clean"] >= 100 and count_ok
        and out["n_eclipse_nights"] >= 3
        and main["depth"] >= 0.08
        and np.isfinite(main["err"]) and main["depth"] >= 5 * main["err"]
        and shift_ok and oe_ok)
    return out, oe_waived

def main():
    sample = pd.read_csv(SAMPLE, dtype={"ID": str})
    log(f"sample rows: {len(sample)}")
    if "--test-one" in sys.argv:
        row = sample.iloc[0].to_dict()
        path, err = fetch_one(row)
        print("path", path, "err", err)
        if path:
            df = pd.read_csv(path)
            print(df.columns.tolist())
            print(df.head(3).to_string())
            print("rows", len(df), "oids", df["oid"].nunique() if "oid" in df else None)
            res, waived = analyse(row, path, err)
            print(res, "oe_waived", waived)
        return
    rows = sample.to_dict("records")
    fetched = {}
    workers = int(os.environ.get("LC_WORKERS", "6"))
    log(f"max_workers={workers} retries={os.environ.get('LC_RETRIES','4')} "
        f"cached={sum(1 for r in rows if (CACHE/(r['ID']+'.csv')).exists())}")
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(fetch_one, r): r["ID"] for r in rows}
        done = 0
        for fut in as_completed(futs):
            tid = futs[fut]
            try:
                fetched[tid] = fut.result()
            except Exception as e:
                fetched[tid] = (None, f"executor_error: {e}")
            done += 1
            if done % 20 == 0 or done == len(rows):
                log(f"fetch progress {done}/{len(rows)}")
    results, waived_ids = [], []
    for r in rows:  # preserve sample order
        path, err = fetched[r["ID"]]
        res, waived = analyse(r, path, err)
        results.append(res)
        if waived:
            waived_ids.append(r["ID"])
    cols = ["ID","role","stratum","Type","oid","oid_sep_arcsec","n_epochs_raw",
            "n_clean","n_in_eclipse","n_eclipse_nights","depth_mag","depth_err",
            "depth_snr","shift_depth_mag","odd_depth","even_depth",
            "odd_even_ratio","depth_half_period","depth_double_period",
            "alias_flag","credible","unmeasurable_reason","fetch_error"]
    out_df = pd.DataFrame(results, columns=cols)
    out_df.to_csv(OUT, index=False)
    log(f"wrote {OUT} rows={len(out_df)}")
    # summary
    log("=== SUMMARY ===")
    for (stratum, typ), g in out_df.groupby(["stratum", "Type"], sort=True):
        meas = g[g["unmeasurable_reason"] == ""]
        log(f"{stratum} {typ}: n={len(g)} measurable={len(meas)} "
            f"credible={int(g['credible'].sum())} "
            f"unmeasurable={len(g)-len(meas)} alias={int(g['alias_flag'].sum())}")
    for typ, g in out_df.groupby("Type", sort=True):
        meas = g[g["unmeasurable_reason"] == ""]
        log(f"Type {typ}: n={len(g)} measurable={len(meas)} "
            f"credible={int(g['credible'].sum())} "
            f"rate_measurable={g['credible'].sum()}/{len(meas)}")
    sr = out_df[out_df["role"] == "sr_control"]
    sr_meas = sr[sr["unmeasurable_reason"] == ""]
    log(f"SR controls: n={len(sr)} measurable={len(sr_meas)} "
        f"credible={int(sr['credible'].sum())}")
    errs = out_df[out_df["fetch_error"] != ""]
    log(f"fetch errors: {len(errs)} {errs['ID'].tolist()}")
    unm = out_df[out_df["unmeasurable_reason"] != ""]
    log(f"unmeasurable: {len(unm)} reasons={unm['unmeasurable_reason'].value_counts().to_dict()}")
    log(f"odd/even clause waived (<4 in a parity): {len(waived_ids)} {waived_ids}")
    LOG.write_text(HEADER_NOTES + "\n" + "\n".join(log_lines) + "\n")
    log(f"wrote {LOG}")

if __name__ == "__main__":
    main()
