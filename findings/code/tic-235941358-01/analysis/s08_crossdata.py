"""Skydex entry, step 8: other data on TIC 235941358 beyond the fit (cross-checks asked for after the first draft).

 A. TESS coverage after sector 86: tess-point (v0.9.5 pointing table, sectors 1-134), TESScut sector list, MAST light-curve
    products (SPOC, TESS-SPOC, QLP and other HLSPs).
 B. Depth by reduction: the first-half / second-half depth difference (749 vs 589 ppm) mixes SPOC 2-min (2019-20) with
    TESS-SPOC FFI (2021-24).  Here every public light curve of the star (SPOC 2-min PDCSAP and SAP, TESS-SPOC FFI incl.
    the 30-min S17-26 products not used in the fit, QLP) is cut into the same transit windows, detrended as in s01 and
    fitted with the best-model shape (exposure-integrated at each product's cadence; shape fixed, depth free).  The same
    2019-20 transits seen by two pipelines, and the 2021-24 transits seen by two pipelines, separate a change in the
    star/companion from a change in reduction.  Crowding keywords (CROWDSAP, FLFRCSAP) are recorded per sector.
 C. Gaia DR4 epoch photometry (DataLink EPOCH_PHOTOMETRY, G/BP/RP per field-of-view transit): fold at the TESS ephemeris,
    count transits that fall in a transit, and give the G precision per transit and the resulting depth constraint.

usage: python skydex/tic235941358/s08_crossdata.py   -> out/skydex/crossdata.json, out/skydex/export/depth_by_reduction.csv,
       out/skydex/export/gaia_epoch_phot_fold.csv ; downloads cached in out/skydex/raw/cross/
"""
import csv, io, json, math, time, urllib.parse, urllib.request, zipfile
from datetime import date
from pathlib import Path
import numpy as np, batman
from astropy.io import fits
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; HERE.mkdir(parents=True, exist_ok=True)
EX = HERE / "export"; EX.mkdir(exist_ok=True)
RAW = HERE / "raw" / "cross"; RAW.mkdir(parents=True, exist_ok=True)
TIC, SID = 235941358, "2294770622181866496"
RA, DEC = 295.0799388, 79.7201711
UA = {"User-Agent": "catalog-check-script/0.1"}
fit = json.load(open(HERE / "fit_rho.json")); B = fit["best"]
P, T0 = B["P"], B["t0"]
sP, sT0 = fit["sigma_P_s"] / 86400, fit["sigma_T0_min"] / 1440
aR = (6.674e-8 * 10 ** B["log10_rho"] * (P * 86400) ** 2 / (3 * math.pi)) ** (1 / 3)
sq = math.sqrt(B["q1"]); U = [2 * sq * B["q2"], sq * (1 - 2 * B["q2"])]
T14 = fit["T14_h"][1] / 24
out = dict(date=date.today().isoformat())


def model(t, cad_s):
    p = batman.TransitParams(); p.t0 = T0; p.per = P; p.rp = B["k"]; p.a = aR; p.inc = math.degrees(math.acos(B["b"] / aR))
    p.ecc = 0; p.w = 90; p.limb_dark = "quadratic"; p.u = U
    ss = max(1, int(round(cad_s / 60)))
    m = batman.TransitModel(p, t, supersample_factor=ss, exp_time=cad_s / 86400) if ss > 1 else batman.TransitModel(p, t)
    return m.light_curve(p) - 1


DMAX = -float(model(np.linspace(T0 - 0.1, T0 + 0.1, 2001), 120).min())    # 2-min model depth (the quoted 673 ppm)

# ------------------------------------------------------------------ A. TESS coverage
from tess_stars2px import tess_stars2px_function_entry as t2p
from astroquery.mast import Tesscut, Observations
r = t2p(TIC, RA, DEC)
tp = sorted(set(int(s) for s in r[3]))
cut = Tesscut.get_sectors(coordinates=f"{RA} {DEC}")
obs = Observations.query_criteria(target_name=str(TIC), obs_collection=["TESS", "HLSP"])
prods = {}
for o in obs:
    s = o["sequence_number"]
    if s is None or str(s) == "--": continue
    prods.setdefault(str(o["provenance_name"]), set()).add(int(s))
out["tess_coverage"] = dict(
    tess_point_sectors=tp, tess_point_version="0.9.5 (pointing table for sectors 1-134, unofficial)",
    tesscut_sectors=sorted(int(s) for s in cut["sector"]),
    mast_products={k: sorted(v) for k, v in prods.items()},
    last_sector_with_data=max(max(v) for v in prods.values()),
    next_sectors=[s for s in tp if s > 86],
    note="sectors 87-118 do not cover the star; next coverage S119, then S123-126 and S129 (TESS years 9-10)")
print("A.", json.dumps(out["tess_coverage"]))

# ------------------------------------------------------------------ B. depth by reduction
DL = "https://mast.stsci.edu/api/v0.1/Download/file?uri="


def get_file(uri):
    fn = RAW / "tess" / uri.split("/")[-1]; fn.parent.mkdir(exist_ok=True)
    if not fn.exists():
        for k in range(4):
            try:
                b = urllib.request.urlopen(urllib.request.Request(DL + uri, headers=UA), timeout=180).read()
                if b[:6] == b"SIMPLE": fn.write_bytes(b); break
            except Exception:
                time.sleep(3 * (k + 1))
    return fn if fn.exists() else None


lcs = []     # (product, sector, cadence_s, t, f, crowdsap, flfrcsap)
spoc = Observations.query_criteria(target_name=str(TIC), obs_collection="TESS", dataproduct_type="timeseries")
for o in spoc:
    if "-s0014-s0026" in str(o["obs_id"]): continue
    pl = Observations.get_product_list(o)
    for p in pl:
        if str(p["productFilename"]).endswith("_lc.fits"):
            fn = get_file(p["dataURI"])
            with fits.open(fn) as h:
                d, hd = h[1].data, h[1].header
                q = np.asarray(d["QUALITY"], int); t = np.asarray(d["TIME"], float)
                for col, name in (("PDCSAP_FLUX", "SPOC 2-min PDCSAP"), ("SAP_FLUX", "SPOC 2-min SAP")):
                    f = np.asarray(d[col], float); ok = np.isfinite(t) & np.isfinite(f) & (q == 0)
                    lcs.append((name, int(h[0].header["SECTOR"]), 120, t[ok], f[ok] / np.median(f[ok]), hd.get("CROWDSAP"), hd.get("FLFRCSAP")))
hl = Observations.query_criteria(target_name=str(TIC), provenance_name=["TESS-SPOC", "QLP"])
for o in hl:
    uri = str(o["dataURL"])
    if not uri.endswith(".fits"): continue
    prov = str(o["provenance_name"]); fn = get_file(uri)
    if fn is None: print("  download failed", uri); continue
    with fits.open(fn) as h:
        d, hd, h0 = h[1].data, h[1].header, h[0].header
        cols = d.columns.names; t = np.asarray(d["TIME"], float); q = np.asarray(d["QUALITY"], int)
        fcol = "PDCSAP_FLUX" if "PDCSAP_FLUX" in cols else ("KSPSAP_FLUX" if "KSPSAP_FLUX" in cols else "SAP_FLUX")
        f = np.asarray(d[fcol], float); ok = np.isfinite(t) & np.isfinite(f) & (q == 0)
        cad = float(np.median(np.diff(t[ok]))) * 86400
        lcs.append((f"{prov} {fcol.split('_')[0]}", int(h0.get("SECTOR", o["sequence_number"])), round(cad), t[ok], f[ok] / np.median(f[ok]),
                    hd.get("CROWDSAP", h0.get("CROWDSAP")), hd.get("FLFRCSAP", h0.get("FLFRCSAP"))))
print("B. light curves:", sorted(set((x[0], x[1], x[2]) for x in lcs)))

WIN, MASK = 0.40, 0.07
rows = []    # product, sector, cadence, epoch, depth, err
for prod, sec, cad, t, f, crowd, flfr in lcs:
    n0 = int(math.floor((t.min() - T0) / P)); n1 = int(math.ceil((t.max() - T0) / P))
    for n in range(n0, n1 + 1):
        tc = T0 + n * P; dt = t - tc
        w = np.abs(dt) < WIN; oot = w & (np.abs(dt) > MASK); need = max(2, (T14 / (cad / 86400)))
        if (np.abs(dt) < T14 / 2).sum() < 0.5 * need or (oot & (dt < 0)).sum() < need or (oot & (dt > 0)).sum() < need: continue
        keep = oot.copy()
        for _ in range(3):
            c = np.polyfit(dt[keep], f[keep], 2); y = f / np.polyval(c, dt) - 1
            sd = 1.4826 * np.median(np.abs(y[keep] - np.median(y[keep]))); keep = oot & (np.abs(y) < 4 * sd)
        good = w & ((np.abs(y) < 5 * sd) | (np.abs(dt) < MASK))
        m = model(t[good], cad)
        a = float((y[good] * m).sum() / (m ** 2).sum()); sa = sd / math.sqrt((m ** 2).sum())
        rows.append((prod, sec, cad, n, a * DMAX * 1e6, sa * DMAX * 1e6, crowd, flfr))
rows.sort(key=lambda r: (r[0], r[3]))
with open(EX / "depth_by_reduction.csv", "w") as fh:
    fh.write("# Per-transit depth of TIC 235941358 in every public TESS light curve, best-model shape fixed (2-min-equivalent depth, ppm)\n")
    fh.write("product,sector,cadence_s,epoch,depth_ppm,err_ppm,crowdsap,flfrcsap\n")
    for r_ in rows: fh.write(f"{r_[0]},{r_[1]},{r_[2]},{r_[3]},{r_[4]:.1f},{r_[5]:.1f},{r_[6]},{r_[7]}\n")


def wavg(d, s):
    d, s = np.asarray(d, float), np.asarray(s, float)
    if d.size == 0: return None
    w = 1 / s ** 2; m = float((d * w).sum() / w.sum()); e = float(1 / math.sqrt(w.sum()))
    chi = float((((d - m) / s) ** 2).sum()); scale = max(1.0, math.sqrt(chi / (d.size - 1))) if d.size > 1 else 1.0
    return dict(mean=m, err=e * scale, n=int(d.size), chi2=chi, err_white=e)


summ = {}
for prod in sorted(set(r_[0] for r_ in rows)):
    for era, lo, hi in (("2019-20 (S17-26)", 0, 30), ("2021-24 (S40-86)", 30, 100)):
        sel = [r_ for r_ in rows if r_[0] == prod and lo <= r_[1] < hi]
        if sel:
            summ[f"{prod} | {era}"] = dict(wavg([x[4] for x in sel], [x[5] for x in sel]),
                                          crowdsap=sorted(set(x[6] for x in sel if x[6] is not None)))
for k, v in summ.items(): print(f"  {k:45s} {v['mean']:6.0f} +- {v['err']:4.0f} ppm  n={v['n']:2d}  CROWDSAP {v['crowdsap']}")


def diff(a, b):
    A, B_ = summ.get(a), summ.get(b)
    if not A or not B_: return None
    d = A["mean"] - B_["mean"]; e = math.hypot(A["err"], B_["err"])
    return dict(a=a, b=b, diff_ppm=d, err_ppm=e, sigma=d / e)


# same epochs, two pipelines (paired, so the star's own transit-to-transit noise cancels only partly: different apertures)
def paired(pa, pb, lo, hi):
    A = {r_[3]: r_ for r_ in rows if r_[0] == pa and lo <= r_[1] < hi}; Bq = {r_[3]: r_ for r_ in rows if r_[0] == pb and lo <= r_[1] < hi}
    common = sorted(set(A) & set(Bq))
    if not common: return None
    a = wavg([A[n][4] for n in common], [A[n][5] for n in common]); b = wavg([Bq[n][4] for n in common], [Bq[n][5] for n in common])
    return dict(a=pa, b=pb, epochs=len(common), a_mean=a["mean"], a_err=a["err"], b_mean=b["mean"], b_err=b["err"], diff_ppm=a["mean"] - b["mean"])


eras = ("2019-20 (S17-26)", "2021-24 (S40-86)")
out["depth_by_reduction"] = dict(
    method="per-transit scale of the best model (shape fixed, exposure-integrated at each cadence), quadratic baseline outside +-0.07 d within +-0.40 d; "
           "errors from window scatter, inflated by sqrt(chi2/dof) when > 1; depths are 2-min-equivalent (the fit's 673 ppm scale)",
    model_depth_2min_ppm=DMAX * 1e6, groups=summ,
    early_vs_late={p: diff(f"{p} | {eras[0]}", f"{p} | {eras[1]}") for p in sorted(set(r_[0] for r_ in rows))},
    same_transits_2019_20=[paired("SPOC 2-min PDCSAP", p, 0, 30) for p in sorted(set(r_[0] for r_ in rows)) if p != "SPOC 2-min PDCSAP"],
    same_transits_2021_24=[paired("TESS-SPOC PDCSAP", "QLP KSPSAP", 30, 100), paired("TESS-SPOC PDCSAP", "QLP SAP", 30, 100)])
for k, v in out["depth_by_reduction"]["early_vs_late"].items():
    if v: print(f"  early-late {k:25s} {v['diff_ppm']:+5.0f} +- {v['err_ppm']:.0f} ppm ({v['sigma']:+.1f} sigma)")
for v in out["depth_by_reduction"]["same_transits_2019_20"] + out["depth_by_reduction"]["same_transits_2021_24"]:
    if v: print(f"  paired {v['a']} vs {v['b']}: {v['epochs']} transits, {v['a_mean']:.0f}+-{v['a_err']:.0f} vs {v['b_mean']:.0f}+-{v['b_err']:.0f}")

# ------------------------------------------------------------------ C. Gaia DR4 epoch photometry
fn = RAW / "gaia_dr4_epoch_photometry.zip"
if not fn.exists():
    data = urllib.parse.urlencode({"ID": f"Gaia DR4 {SID}", "RELEASE": "Gaia DR4", "RETRIEVAL_TYPE": "EPOCH_PHOTOMETRY",
                                   "DATA_STRUCTURE": "DATAMODEL_STANDARD", "FORMAT": "csv", "USE_ZIP_ALWAYS": "true", "VALID_DATA": "false"}).encode()
    fn.write_bytes(urllib.request.urlopen(urllib.request.Request("https://gea.esac.esa.int/data-server/data", data=data, headers=UA), timeout=500).read())
z = zipfile.ZipFile(fn)
ep = list(csv.DictReader(io.StringIO(z.read([n for n in z.namelist() if n.endswith(".csv")][0]).decode())))
tg = np.array([float(r_["g_obs_time"]) for r_ in ep if r_["g_flux"]]) + 2455197.5 - 2457000     # TCB days since 2010.0 -> BJD(TCB) - 2457000 (TCB-TDB ~ 20 s, ignored)
fg = np.array([float(r_["g_flux"]) for r_ in ep if r_["g_flux"]]); eg = np.array([float(r_["g_flux_error"]) for r_ in ep if r_["g_flux"]])
med = np.median(fg); rel = (fg / med - 1) * 1e6; rel_e = eg / med * 1e6
nn = np.round((tg - T0) / P); ph = tg - (T0 + nn * P)
s_eph = np.sqrt(sT0 ** 2 + (nn * sP) ** 2)
mdl = model(tg, 4.4) * 1e6        # one CCD crossing of the G field lasts 4.4 s; a FoV transit samples ~9 CCDs within ~40 s
intr = np.abs(ph) < T14 / 2
rob = 1.4826 * np.median(np.abs(rel - np.median(rel)))
oot = ~intr
with open(EX / "gaia_epoch_phot_fold.csv", "w") as fh:
    fh.write("# Gaia DR4 epoch G photometry of source 2294770622181866496 (ESA/Gaia/DPAC), folded on the TESS ephemeris\n")
    fh.write("bjd_tcb_minus_2457000,g_rel_ppm,g_err_ppm,hours_from_mid,ephemeris_sigma_min,model_ppm\n")
    for i in np.argsort(np.abs(ph)): fh.write(f"{tg[i]:.5f},{rel[i]:.0f},{rel_e[i]:.0f},{ph[i] * 24:.3f},{s_eph[i] * 1440:.1f},{mdl[i]:.0f}\n")
close = np.argsort(np.abs(ph))[:5]
bp_rp = {b: float(np.std([float(r_[f"{b}_flux"]) for r_ in ep if r_[f"{b}_flux"]]) / np.median([float(r_[f"{b}_flux"]) for r_ in ep if r_[f"{b}_flux"]]) * 1e6) for b in ("bp", "rp")}
out["gaia_epoch_photometry"] = dict(
    n_g=int(tg.size), span_d=float(tg.max() - tg.min()), first_btjd=float(tg.min()), last_btjd=float(tg.max()),
    g_rms_ppm=float(np.std(rel)), g_robust_rms_ppm=float(rob), g_median_err_ppm=float(np.median(rel_e)), bp_rms_ppm=bp_rp["bp"], rp_rms_ppm=bp_rp["rp"],
    duty_cycle=T14 / P, expected_in_transit=float(tg.size * T14 / P), n_in_transit=int(intr.sum()),
    ephemeris_sigma_min_at_gaia=[float(s_eph.min() * 1440), float(s_eph.max() * 1440)],
    in_transit=[dict(btjd=float(tg[i]), hours_from_mid=float(ph[i] * 24), g_rel_ppm=float(rel[i]), err_ppm=float(rel_e[i]), model_ppm=float(mdl[i])) for i in np.where(intr)[0]],
    closest=[dict(hours_from_mid=float(ph[i] * 24), g_rel_ppm=float(rel[i]), err_ppm=float(rel_e[i])) for i in close],
    single_point_depth_3sigma_ppm=float(3 * rob),
    note="G-band fluxes per field-of-view transit; one transit-length window is 0.37% of the orbit, so a constraint on the dip needs points inside it")
if intr.any():
    w = 1 / np.maximum(rel_e[intr], rob) ** 2
    out["gaia_epoch_photometry"]["in_transit_mean_ppm"] = float((rel[intr] * w).sum() / w.sum())
    out["gaia_epoch_photometry"]["in_transit_err_ppm"] = float(1 / math.sqrt(w.sum()))
    out["gaia_epoch_photometry"]["in_transit_model_ppm"] = float(mdl[intr].mean())
print("C.", json.dumps({k: v for k, v in out["gaia_epoch_photometry"].items() if k not in ("closest",)}))

# Lomb-Scargle of the G photometry (variability / rotation, for the record)
from astropy.timeseries import LombScargle
ls = LombScargle(tg, rel, rel_e); fq, pw = ls.autopower(minimum_frequency=1 / 100, maximum_frequency=1 / 0.5, samples_per_peak=20)
i = int(np.argmax(pw))
out["gaia_epoch_photometry"]["ls_best_period_d"] = float(1 / fq[i]); out["gaia_epoch_photometry"]["ls_power"] = float(pw[i])
out["gaia_epoch_photometry"]["ls_fap"] = float(ls.false_alarm_probability(pw[i]))
print(f"   Gaia G LS: P = {1 / fq[i]:.3f} d, power {pw[i]:.3f}, FAP {out['gaia_epoch_photometry']['ls_fap']:.2g}")

# ------------------------------------------------------------------ D. Gaia DR4 close-companion tables and recovery curve
def tap(adql, timeout=300):
    url = "https://gea.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql})
    return list(csv.DictReader(io.StringIO(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read().decode())))


def sep_as(ra, de):
    return math.hypot((float(ra) - RA4) * math.cos(math.radians(DE4)), float(de) - DE4) * 3600


src = tap(f"SELECT ra, dec FROM gaiadr4.gaia_source WHERE source_id = {SID}")[0]; RA4, DE4 = float(src["ra"]), float(src["dec"])
cone = lambda r: f"1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {RA4}, {DE4}, {r / 3600}))"
allsrc = tap(f"SELECT source_id, quality_flag, spurious_class, in_gaia_source, astrometric_params, ra, dec, parallax FROM gaiadr4.all_source_astrometry WHERE {cone(10)}")
others = [dict(source_id=r_["source_id"], sep_arcsec=round(sep_as(r_["ra"], r_["dec"]), 2), quality_flag=int(r_["quality_flag"]), spurious_class=int(r_["spurious_class"]),
               astrometric_params=r_["astrometric_params"], parallax=r_["parallax"] or None) for r_ in allsrc if r_["source_id"] != SID]
out["gaia_dr4_companions"] = dict(
    gaia_source_within_5as=[r_["source_id"] for r_ in tap(f"SELECT source_id FROM gaiadr4.gaia_source WHERE {cone(5)}") if r_["source_id"] != SID],
    gaia_source_environment=len(tap(f"SELECT source_id FROM gaiadr4.gaia_source_environment WHERE parent_source_id = {SID} OR {cone(10)}")),
    nss_resolved_pair=len(tap(f"SELECT source_id FROM gaiadr4.nss_resolved_pair WHERE source_id = {SID} OR source_id_secondary = {SID}")),
    optical_pair=len(tap(f"SELECT source_id FROM gaiadr4.optical_pair WHERE source_id = {SID} OR source_id_secondary = {SID}")),
    all_source_astrometry_within_10as=dict(n_other=len(others), n_with_parallax=sum(1 for o in others if o["parallax"]),
                                           quality_flags=sorted(set(o["quality_flag"] for o in others)), spurious_classes=sorted(set(o["spurious_class"] for o in others)),
                                           closest_arcsec=min((o["sep_arcsec"] for o in others), default=None)),
    dr3_neighbourhood=tap(f"SELECT dr3_source_id, angular_distance, magnitude_difference, probable_match FROM gaiadr4.dr3_neighbourhood WHERE source_id = {SID}"),
    vari_summary_rows=len(tap(f"SELECT source_id FROM gaiadr4.vari_summary WHERE source_id = {SID}")),
    vari_rotation_modulation_rows=len(tap(f"SELECT source_id FROM gaiadr4.vari_rotation_modulation WHERE source_id = {SID}")))
print("D.", json.dumps(out["gaia_dr4_companions"]))

# Recovery curve of close companions in the DR4 main catalogue, from imaging benchmarks (Ziegler et al. 2026, arXiv:2612.17811):
# P(rho, dm) = pmax / (1 + exp(-k (ln rho - ln theta50))), theta50 = a + (dm/b)^c, a = 0.184", b = 6.35, c = 3.27, k = 8.7, pmax = 0.96,
# valid for primaries G ~ 6-16 and dm <= 6 (red-optical contrast, close to the TESS band).  At rho = 1.4 theta50 the recovery is 91%.
# Written as a TRICERATOPS contrast curve (separation, dm): companions brighter than the curve at that separation are taken as excluded.
# Beyond dm = 6 the fit is not constrained: the curve jumps to 2.2", TRICERATOPS's own default limit, so fainter companions keep the default prior.
A_, B_, C_, K_, PMAX = 0.184, 6.35, 3.27, 8.7, 0.96
dms = np.arange(0.0, 6.01, 0.25)
seps = 1.4 * (A_ + (dms / B_) ** C_)
rec = PMAX / (1 + np.exp(-K_ * math.log(1.4)))
with open(EX / "gaia_dr4_contrast_curve.csv", "w") as fh:
    for s_, d_ in zip(seps, dms): fh.write(f"{s_:.4f},{d_:.2f}\n")
    fh.write("2.2000,6.01\n2.2000,20.00\n")
out["gaia_dr4_companions"]["recovery_curve"] = dict(
    source="Ziegler et al. 2026, arXiv:2612.17811 (DR4 main-catalogue recovery of 4300 imaged companions)",
    level=f"separation = 1.4 x theta50, recovery {rec:.2f}", points=[[round(float(s_), 3), float(d_)] for s_, d_ in zip(seps, dms)],
    dm_at={f"{x}as": float(B_ * max(0.0, x / 1.4 - A_) ** (1 / C_)) for x in (0.3, 0.5, 1.0, 1.5, 2.0)},
    caveats="a statistical recovery rate, not an imaging detection limit; nothing inside ~0.26 arcsec (22 au at 82.9 pc); "
            "RUWE 0.97 adds that a near-equal companion inside 0.2 arcsec is unlikely (98% of such unrecovered pairs have DR4 RUWE > 1.4) but says nothing on fainter ones")
print("   DR4 recovery-curve contrast at 0.5/1/2 arcsec:", {k: round(min(v, 6.0), 2) for k, v in out["gaia_dr4_companions"]["recovery_curve"]["dm_at"].items()})

json.dump(out, open(HERE / "crossdata.json", "w"), indent=1, default=str)
print("wrote", HERE / "crossdata.json")
