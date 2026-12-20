#!/usr/bin/env python3
"""OCS-PI-RECOMP-2 — Q2 recompute under the A5.1 one-sided T3 prior.

Anchor: paper/I-PREREGISTRATION.md sec. 1 Q2, sec. 6.2, sec. 9.9 as amended by
A1.5, A1.6, A3.5 and A5 (RATIFIED by Tim 2026-10-11). A5.1 replaces the
RECOMP-TIER-1 T3 prior (log-normal centred on T3, width 1 dex) with a
log-uniform prior on [T3/100, T3], so T3 is an assumed ceiling, as
sec. 6.2 pre-registers, never a central estimate. This is a post-result
correction toward the pre-registered text: the original-scope result is
preserved in a5_original/ and printed next to the new one (sec. 10 disclosure).
T1 and T2 are unchanged. Depends on the A5.2 tier table (paper/i/q2/tiers.csv;
calibration verdict parsed from TIER_REPORT.md, never assumed).

Tremou's closed-form formula, its constants, and the per-cluster d and S are REUSED
from paper/i/scripts/q2_tremou.py (imported, never copied). Distance errors are the
Baumgardt & Hilker v4 catalogue Rsun_err, attached through tiers.csv's bh_v4_name.

Method (A1.6, fixed — do not change): per cluster and scenario, N_MC draws of
    log M = 0.743 log d + 0.372 log S + 2.134 - 0.515 (log n - log 0.2) + eps
    d   ~ Normal(Tremou's adopted d, catalogue Rsun_err), resampled while <= 0
    S   fixed at Tremou's 3-sigma radio limit
    eps ~ Normal(0, 0.39 dex)  [the eta f_b^2 non-density term, read from
         ingredients.json; NOT double-counted — Tremou's 0.43 is 0.39 plus their
         0.3-dex density term in quadrature, and the density term is replaced here
         by the tier prior]
    n = 2 n_e with n_e drawn from the cluster's tier prior; S4 draws n directly,
    log-normal centred on Tremou's published n = 0.2 with 0.3 dex width.
The reported limit is the 95th percentile of M over draws. Seeds derive from a
master seed, are deterministic, and are logged per unit. The A5.1 re-run uses
the SAME master seed as the original run; every unit is recomputed because the
prior changed (the checkpoint file is not carried over).

Scenarios (sec. 6.2): S1 tiered, T2 lower bound L = T3/10; S2 T3-only, all clusters;
S3 tiered, L = T3/100; S4 published Tremou prior (comparison). Reported rows: HN,
the A1.5 pure half-normal T2 variant (the five T2 clusters; identical to S1
elsewhere by construction, so emitted for T2 only); T3V10, the A5.1 reported
variant of the T3 family, log-uniform on [T3/10, T3] (the 44 T3 clusters;
identical to S1 elsewhere by construction, so emitted for T3 only); and
Tremou's printed closed-form limits (from q2_tremou.read_clusters).

Headline (sec. 6.2, sec. 9.9): per scenario, the number of clusters whose 95 per
cent limit is below 1e3 Msun; the headline is [min, max] over the scenarios that
count. The A5.2 calibration verdict is applied mechanically: "T3 retained" keeps
S2 and the T3 rows in the headline; "T3 excluded from headline" reports them but
leaves them out of the headline range.

Resource rules (Tim 2026-10-09, binding): single CPU process (no worker pool at
all, so well under the 8-process cap), BLAS thread caps set before numpy loads,
system-memory ceiling at 97 per cent with pause-and-wait (Tim ruling 2026-10-10,
commit 64f2305: running above 90 per cent is OK; above 97 per cent sleep 30 s
and re-check, auto-resume at <= 97 per cent, never compute above the ceiling,
FLAG only if paused more than 3 h in total), 8 GiB own-process-tree RSS hard
stop, one
.jsonl checkpoint record per completed unit with fsync, progress.log lines with
units done/total, elapsed, projection and peak RSS, resume from checkpoint, and
a first-5-per-cent timing check against the 6 h RECOMP budget. No GPU imports.
The whole A5.1 re-run is ~25 s and well under 100 MB, so it runs directly.

Outputs: paper/i/q2/q2_limits.csv (limit_p95_M_Msun populated per A5.4),
paper/i/q2/recomp_checkpoint.jsonl, paper/i/q2/progress.log, plus a stdout
summary (Q2_REPORT.md is written from these outputs).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"  # resource rules: pin BLAS threads before numpy loads

import csv
import datetime as _dt
import hashlib
import json
import math
import sys
import time

import numpy as np
from scipy.special import exp1 as _exp1
from scipy.stats import truncnorm as _truncnorm
import psutil

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER_I = os.path.dirname(HERE)
for _p in (HERE, os.path.join(PAPER_I, "scripts")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

import q2_tremou  # reuse: closed form, constants, per-cluster Tremou table
from tiers import (T1_MEAN, T1_SIGMA, T1_CLUSTER, T3_DIVISOR,  # reuse: T1/T3 priors
                   T3_DIVISOR_REPORTED, sample_t3_loguniform)

DATA = os.path.join(PAPER_I, "data")
TREMOU_DIR = os.path.join(DATA, "tremou2018")
TIERS_CSV = os.path.join(HERE, "tiers.csv")
TIER_REPORT = os.path.join(HERE, "TIER_REPORT.md")
BH4_CSV = os.path.join(DATA, "bh_v4_structural.csv")
CKPT = os.path.join(HERE, "recomp_checkpoint.jsonl")
PROGRESS = os.path.join(HERE, "progress.log")
OUT_CSV = os.path.join(HERE, "q2_limits.csv")

MASTER_SEED = 20261009
N_DRAWS = q2_tremou.N_MC          # 200_000 >= the brief's 1e5 floor
N_EXPONENT = 0.515                # brief method, A1.6 (V3(b) re-derived -0.5154)
N_REF = q2_tremou.N_REF           # 0.2 cm^-3, Tremou's total gas density
HEADLINE_SCENARIOS = ("S1", "S2", "S3")
LIMIT_MSUN = 1e3
MEM_CEILING_PCT = 97.0            # Tim ruling 2026-10-10 (commit 64f2305): >90% system RAM OK;
                                  # hard OOM ceiling - pause-and-wait above it, never compute above it
MEM_PAUSE_S = 30.0                # ceiling re-check interval while paused
MEM_PAUSE_FLAG_S = 3.0 * 3600.0   # FLAG only if paused more than 3 h in total
OWN_RSS_LIMIT_B = 8 * 2**30       # own process tree must stay under 8 GiB RSS (hard stop + FLAG)
BUDGET_H = 6.0                    # RECOMP budget
SCENARIO_ORDER = ("S1", "S2", "S3", "S4", "HN", "T3V10")

with open(os.path.join(TREMOU_DIR, "ingredients.json"), encoding="utf-8") as _fh:
    INGREDIENTS = json.load(_fh)
EPS_DEX = float(INGREDIENTS["uncertainties_secIII11"]["logM_scatter_from_eta_fb2_dex"])
assert abs(EPS_DEX - 0.39) < 1e-12, EPS_DEX  # A1.6: 1.5 dex x 0.259


def tier_verdict():
    """RECOMP-TIER-1 calibration verdict, parsed from TIER_REPORT.md (mechanical)."""
    with open(TIER_REPORT, encoding="utf-8") as fh:
        text = fh.read()
    if "Verdict: T3 excluded from headline" in text:
        return "T3 excluded from headline"
    if "Verdict: T3 retained" in text:
        return "T3 retained"
    raise SystemExit("FLAG: no parseable calibration verdict in TIER_REPORT.md")


# --- tier / scenario priors -------------------------------------------------

def sample_t1(rng, size):
    """T1: Gaussian at the Abbate 2018 n_e, truncated at 0, by exact inverse CDF."""
    a = (0.0 - T1_MEAN) / T1_SIGMA
    return _truncnorm.ppf(rng.random(size), a, np.inf, loc=T1_MEAN, scale=T1_SIGMA)


def sample_lognormal10(rng, size, centre, width_dex):
    """Log-normal with median `centre` and the given dex width."""
    return 10.0 ** (math.log10(centre) + width_dex * rng.standard_normal(size))


def sample_halfnormal(rng, size, sigma):
    """A1.5 reported row: pure half-normal on [0, inf) with scale sigma."""
    return np.abs(rng.normal(0.0, sigma, size))


def sample_t2(rng, size, sigma_z, lo):
    """T2: p(n_e) prop. n^-1 exp(-n^2/(2 sigma_z^2)) on [lo, inf), exact inverse CDF.

    With u = n^2/(2 sigma_z^2) the CDF is [E1(a) - E1(u)]/E1(a), a = lo^2/(2 sigma_z^2),
    so u solves E1(u) = (1-p) E1(a). E1 is monotone; invert by vectorized bisection
    on log u (100 halvings of a >= 14-dex span resolve below double precision).
    """
    a = lo * lo / (2.0 * sigma_z * sigma_z)
    e1a = float(_exp1(a))
    target = (1.0 - rng.random(size)) * e1a
    v_lo = np.full(size, math.log(a))
    span = math.log(max(40.0 / a, 7.4)) + 2.0  # E1(a e^span) sits below any 1/N target
    v_hi = np.full(size, math.log(a) + span)
    for _ in range(100):
        v_mid = 0.5 * (v_lo + v_hi)
        too_small = _exp1(np.exp(v_mid)) > target  # E1 decreasing in u
        v_lo = np.where(too_small, v_mid, v_lo)
        v_hi = np.where(too_small, v_hi, v_mid)
    u = np.exp(0.5 * (v_lo + v_hi))
    return sigma_z * np.sqrt(2.0 * u)


def fixed_sampler(value):
    """Deterministic sampler for the zero-scatter identity tests (R-a, R-b)."""
    return lambda rng, size: np.full(size, float(value))


def scenario_priors(rec):
    """[(scenario, prior_dict)] for one cluster, in SCENARIO_ORDER
    (HN: T2 only; T3V10: T3 only — each identical to S1 elsewhere by
    construction, so emitted for its own tier only)."""
    t3, sz = rec["T3"], rec["sigma_Z"]
    t3_prior = {
        "label": "T3 log-uniform[T3/%d=%.4g, T3=%.4g] assumed ceiling (A5.1)"
                 % (int(T3_DIVISOR), t3 / T3_DIVISOR, t3),
        "sample": (lambda rng, size, c=t3: sample_t3_loguniform(rng, size, c,
                                                               T3_DIVISOR)),
        "returns_n": False,
    }
    t3_variant_prior = {
        "label": "A5.1 reported variant: log-uniform[T3/%d=%.4g, T3=%.4g]"
                 % (int(T3_DIVISOR_REPORTED), t3 / T3_DIVISOR_REPORTED, t3),
        "sample": (lambda rng, size, c=t3: sample_t3_loguniform(
            rng, size, c, T3_DIVISOR_REPORTED)),
        "returns_n": False,
    }
    t1_prior = {
        "label": "T1 trunc-normal(mean=%.2f, sigma=%.2f) at 0 (Abbate 2018)" % (T1_MEAN, T1_SIGMA),
        "sample": sample_t1,
        "returns_n": False,
    }
    out = []
    for scen in ("S1", "S3"):
        if rec["cluster"] == T1_CLUSTER:
            out.append((scen, t1_prior))
        elif rec["tier"] == "T2":
            lo = rec["L10"] if scen == "S1" else rec["L100"]
            prior = {
                "label": "T2 n^-1 exp(-n^2/(2 sig^2)) on [L,inf), sig=%.4g, L=%.4g (%s)"
                         % (sz, lo, "T3/10" if scen == "S1" else "T3/100"),
                "sample": (lambda rng, size, s=sz, l=lo: sample_t2(rng, size, s, l)),
                "returns_n": False,
            }
            out.append((scen, prior))
        else:
            out.append((scen, t3_prior))
    out.append(("S2", t3_prior))  # T3 only, every cluster
    out.append(("S4", {
        "label": "Tremou published: n lognormal(0.2, 0.3 dex)",
        "sample": (lambda rng, size: sample_lognormal10(rng, size, N_REF, 0.3)),
        "returns_n": True,
    }))
    if rec["tier"] == "T2":
        out.append(("HN", {
            "label": "A1.5 reported row: pure half-normal(%.4g) on [0,inf)" % sz,
            "sample": (lambda rng, size, s=sz: sample_halfnormal(rng, size, s)),
            "returns_n": False,
        }))
    if rec["tier"] == "T3":
        out.append(("T3V10", t3_variant_prior))
    return out


# --- inputs -----------------------------------------------------------------

def load_tiers():
    with open(TIERS_CSV, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    out = {}
    for r in rows:
        out[r["cluster"]] = {
            "tier": r["tier"],
            "T3": float(r["T3_n_e_cm3"]),
            "sigma_Z": float(r["sigma_Z_cm3"]) if r["sigma_Z_cm3"] else None,
            "L10": float(r["L_T3_over_10_cm3"]),
            "L100": float(r["L_T3_over_100_cm3"]),
            "bh_name": r["bh_v4_name"],
        }
    return out


def load_distance_errors():
    with open(BH4_CSV, encoding="utf-8") as fh:
        next(fh)  # provenance comment
        return {r["Cluster"]: float(r["Rsun_err"]) for r in csv.DictReader(fh)}


def build_records():
    """One record per Tremou cluster: d, S, printed limit, tier row, d error."""
    tiers = load_tiers()
    derr = load_distance_errors()
    clusters = q2_tremou.read_clusters(
        os.path.join(TREMOU_DIR, "tremou2018_per_cluster.csv"))
    assert len(clusters) == 50, len(clusters)
    recs = []
    for cl in clusters:
        t = tiers[cl["id"]]  # KeyError here would mean a skipped cluster: never invent
        rec = {
            "cluster": cl["id"], "table": cl["table"],
            "d_kpc": cl["d_kpc"], "S_uJy": cl["S_uJy"], "M_printed": cl["M_printed"],
            "closed_logM": q2_tremou.closed_form(cl["d_kpc"], cl["S_uJy"]),
            "d_err_kpc": derr[t["bh_name"]],
        }
        rec.update(t)
        recs.append(rec)
    assert len(recs) == 50
    return recs


# --- Monte Carlo unit -------------------------------------------------------

def unit_seed(cluster, scenario):
    digest = hashlib.sha256(
        ("%d|%s|%s" % (MASTER_SEED, cluster, scenario)).encode()).digest()
    return int.from_bytes(digest[:8], "big")


def logM_draws(rec, prior, seed, n_draws, eps_dex=EPS_DEX, draw_d=True):
    """log M draws for one unit. Draw order eps -> d -> prior is fixed (R-d)."""
    rng = np.random.default_rng(seed)
    eps = rng.normal(0.0, eps_dex, n_draws) if eps_dex > 0 else np.zeros(n_draws)
    if draw_d and rec["d_err_kpc"] > 0:
        d = rng.normal(rec["d_kpc"], rec["d_err_kpc"], n_draws)
        guard = 0
        while bool((d <= 0).any()):  # unreachable at these sigma; kept finite
            n_bad = int((d <= 0).sum())
            d[d <= 0] = rng.normal(rec["d_kpc"], rec["d_err_kpc"], n_bad)
            guard += 1
            if guard > 100:
                raise RuntimeError("distance resampling did not converge")
    else:
        d = np.full(n_draws, rec["d_kpc"])
    x = np.maximum(prior["sample"](rng, n_draws), 1e-30)
    n = x if prior["returns_n"] else 2.0 * x
    return (q2_tremou.CLOSED["a"] * np.log10(d)
            + q2_tremou.CLOSED["b"] * math.log10(rec["S_uJy"])
            + q2_tremou.CLOSED["c"]
            - N_EXPONENT * (np.log10(n) - math.log10(N_REF)) + eps)


def run_unit(rec, prior, seed, n_draws, eps_dex=EPS_DEX, draw_d=True):
    logm = logM_draws(rec, prior, seed, n_draws, eps_dex, draw_d)
    med, p95 = np.percentile(logm, [50.0, 95.0])
    return {"median_logM_dex": float(med), "p95_logM_dex": float(p95),
            "median_M_Msun": float(10.0 ** med), "p95_M_Msun": float(10.0 ** p95)}


# --- checkpoint / progress --------------------------------------------------

def load_checkpoint():
    done = {}
    if os.path.exists(CKPT):
        with open(CKPT, encoding="utf-8") as fh:
            for ln in fh:
                ln = ln.strip()
                if ln:
                    rec = json.loads(ln)
                    done[rec["unit"]] = rec
    return done


def append_checkpoint(rec):
    with open(CKPT, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


def log_progress(msg):
    line = "%s %s" % (_dt.datetime.now().isoformat(timespec="seconds"), msg)
    with open(PROGRESS, "a", encoding="utf-8") as fh:
        fh.write(line + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    print(line, flush=True)


# --- outputs ----------------------------------------------------------------

def headline_from_records(done, recs, verdict):
    """Scenario counts of 95% limits below 1e3 Msun; headline over what counts."""
    by_scen = {}
    for ck in done.values():
        by_scen.setdefault(ck["scenario"], []).append(ck)
    for scen in ("S1", "S2", "S3", "S4"):
        assert len(by_scen.get(scen, [])) == 50, (scen, len(by_scen.get(scen, [])))
    assert len(by_scen.get("HN", [])) == 5
    assert len(by_scen.get("T3V10", [])) == 44  # reported row: T3 clusters only
    counts = {s: sum(1 for ck in v if ck["p95_M_Msun"] < LIMIT_MSUN)
              for s, v in by_scen.items()}
    printed = sum(1 for rec in recs if rec["M_printed"] < LIMIT_MSUN)
    if verdict == "T3 retained":
        head = [counts[s] for s in HEADLINE_SCENARIOS]
    else:  # S2 and the T3 rows reported but out of the headline
        head = [sum(1 for ck in by_scen[s]
                    if ck["p95_M_Msun"] < LIMIT_MSUN and ck["tier"] != "T3")
                for s in ("S1", "S3")]
    return counts, printed, (min(head), max(head))


def write_csv(done, recs):
    cols = ["scenario", "cluster", "tier", "prior", "d_kpc", "d_err_kpc", "S_uJy",
            "n_draws", "seed", "median_logM_dex", "p95_logM_dex", "median_M_Msun",
            "limit_p95_M_Msun", "limit_below_1e3", "closed_logM_dex",
            "M_printed_Tremou_Msun"]
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as fh:
        fh.write("# OCS-PI-RECOMP-2 (A5.1): Q2 per-cluster x scenario 95% IMBH limits; generated by paper/i/q2/recomp.py\n")
        fh.write("# T3 family log-uniform on [T3/100, T3] (A5.1); T3V10 = reported variant [T3/10, T3], T3 clusters only\n")
        fh.write("# master seed %d; %d draws per unit (>= 1e5); eps = %.2f dex (ingredients.json eta f_b^2 term); n = 2 n_e; limit = 95th percentile of M\n"
                 % (MASTER_SEED, N_DRAWS, EPS_DEX))
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        n = 0
        for scen in SCENARIO_ORDER:
            for rec in recs:
                ck = done.get("%s|%s" % (scen, rec["cluster"]))
                if ck is not None:
                    row = dict(ck)
                    # A5.4 (referee F1): the checkpoint carries p95_M_Msun; the
                    # column is named limit_p95_M_Msun — map it explicitly.
                    row["limit_p95_M_Msun"] = ck["p95_M_Msun"]
                    w.writerow(row)
                    n += 1
    return n


# --- main -------------------------------------------------------------------

def main():
    verdict = tier_verdict()
    recs = build_records()
    units = []
    for rec in recs:
        for scen, prior in scenario_priors(rec):
            units.append((scen, rec, prior))
    total = len(units)  # 50 x 4 scenarios + 5 HN + 44 T3V10 rows = 249
    assert total == 249, total

    done = load_checkpoint()
    todo = [(s, r, p) for (s, r, p) in units if "%s|%s" % (s, r["cluster"]) not in done]
    proc = psutil.Process()
    peak_rss = proc.memory_info().rss / 2**20
    t0 = time.time()
    done_run = 0
    log_progress("run start: %d units total, %d resumed from checkpoint, "
                 "master_seed=%d, n_draws=%d, eps=%.2f dex, verdict=%r"
                 % (total, total - len(todo), MASTER_SEED, N_DRAWS, EPS_DEX, verdict))

    timing_n = max(1, math.ceil(0.05 * total))
    budget_checked = len(todo) < timing_n  # nothing left to time
    paused_total_s = 0.0
    for scen, rec, prior in todo:
        # Tim ruling 2026-10-10 (commit 64f2305): running above 90 per cent system
        # RAM is OK. Hard ceiling 97 per cent: pause-and-wait - the checkpoint is
        # already durable after every completed unit, so sleep, re-check every
        # 30 s, auto-resume at <= 97 per cent, never compute above the ceiling,
        # FLAG only if paused more than 3 h in total. Own process tree RSS over
        # 8 GiB: checkpoint + FLAG + hard stop.
        while True:
            tree_rss = proc.memory_info().rss + sum(
                c.memory_info().rss for c in proc.children(recursive=True))
            if tree_rss > OWN_RSS_LIMIT_B:
                log_progress("FLAG: own process tree RSS %.2f GiB over the 8 GiB "
                             "hard limit - stopping, checkpoint durable (%d/%d units done)"
                             % (tree_rss / 2**30, len(done), total))
                print("FLAG: own RSS over the 8 GiB limit; rerun to resume from the checkpoint")
                return 5
            vm = psutil.virtual_memory().percent
            if vm <= MEM_CEILING_PCT:
                if paused_total_s > 0.0:
                    log_progress("memory ceiling cleared: system %.1f%% <= %.0f%% - "
                                 "resuming after %.1f min paused this run"
                                 % (vm, MEM_CEILING_PCT, paused_total_s / 60.0))
                break
            if paused_total_s == 0.0:
                log_progress("memory ceiling hit: system %.1f%% > %.0f%% - pause-and-wait "
                             "with checkpoint durable (%d/%d units done), re-check every %.0f s"
                             % (vm, MEM_CEILING_PCT, len(done), total, MEM_PAUSE_S))
            elif int(paused_total_s) % 600 == 0:
                log_progress("still paused at the %.0f%% ceiling: %.0f min total, system "
                             "%.1f%%, %d/%d units done"
                             % (MEM_CEILING_PCT, paused_total_s / 60.0, vm, len(done), total))
            time.sleep(MEM_PAUSE_S)
            paused_total_s += MEM_PAUSE_S
            if paused_total_s > MEM_PAUSE_FLAG_S:
                log_progress("FLAG: memory pause %.1f h exceeds the %.1f h total at the "
                             "%.0f%% ceiling - stopping, checkpoint durable (%d/%d units done); "
                             "rerun to resume"
                             % (paused_total_s / 3600.0, MEM_PAUSE_FLAG_H, MEM_CEILING_PCT,
                                len(done), total))
                print("FLAG: paused over 3 h; rerun to resume from the checkpoint")
                return 3
        seed = unit_seed(rec["cluster"], scen)
        t_u = time.time()
        res = run_unit(rec, prior, seed, N_DRAWS, EPS_DEX, True)
        ck = {"unit": "%s|%s" % (scen, rec["cluster"]), "scenario": scen,
              "cluster": rec["cluster"], "tier": rec["tier"],
              "prior": prior["label"], "seed": seed, "n_draws": N_DRAWS,
              "d_kpc": rec["d_kpc"], "d_err_kpc": rec["d_err_kpc"],
              "S_uJy": rec["S_uJy"], "closed_logM_dex": rec["closed_logM"],
              "M_printed_Tremou_Msun": rec["M_printed"],
              "unit_elapsed_s": round(time.time() - t_u, 4),
              "ts": _dt.datetime.now().isoformat(timespec="seconds")}
        ck.update(res)
        ck["limit_below_1e3"] = bool(ck["p95_M_Msun"] < LIMIT_MSUN)
        append_checkpoint(ck)
        done[ck["unit"]] = ck
        done_run += 1
        peak_rss = max(peak_rss, proc.memory_info().rss / 2**20)
        if done_run % 25 == 0:
            el = time.time() - t0
            log_progress("units %d/%d done, elapsed %.1fs this run, projected "
                         "remaining %.1fs, peak RSS %.0f MiB"
                         % (len(done), total, el,
                            el * (total - len(done)) / done_run, peak_rss))
        if not budget_checked and done_run >= timing_n:
            el = time.time() - t0
            proj_h = el / done_run * total / 3600.0
            log_progress("budget check after first %d units: projected total "
                         "%.4f h against the %.0f h limit" % (done_run, proj_h, BUDGET_H))
            budget_checked = True
            if proj_h > BUDGET_H:
                log_progress("FLAG: projected total exceeds the budget - stopping "
                             "after the checkpoint; rerun to resume")
                print("FLAG: budget projection %.2f h > %.0f h" % (proj_h, BUDGET_H))
                return 4

    n_rows = write_csv(done, recs)
    counts, printed, headline = headline_from_records(done, recs, verdict)
    log_progress("run complete: %d/%d units, %.1fs this run (%.1f min paused at the "
                 "%.0f%% ceiling), peak RSS %.0f MiB, csv rows %d"
                 % (len(done), total, time.time() - t0, paused_total_s / 60.0,
                    MEM_CEILING_PCT, peak_rss, n_rows))
    print("verdict applied: %r" % verdict)
    print("SCENARIO-COUNTS: S1=%d S2=%d S3=%d S4=%d HN=%d/5 T3V10=%d/44 "
          "PRINTED=%d HEADLINE=[%d,%d] VERDICT=%s"
          % (counts["S1"], counts["S2"], counts["S3"], counts["S4"],
             counts.get("HN", 0), counts.get("T3V10", 0), printed,
             headline[0], headline[1], verdict.replace(" ", "_")))
    print("outputs: %s | %s | %s" % (OUT_CSV, CKPT, PROGRESS))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
