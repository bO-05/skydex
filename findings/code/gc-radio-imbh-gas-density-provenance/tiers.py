"""OCS-PI-RECOMP-TIER-1: Q2 per-cluster gas-prior tier table (A5 revision, 2026-10-11).

Pre-reg paper/I-PREREGISTRATION.md sec. 6.2 as amended by A1.5, A1.12, A3.5 (A3
RATIFIED by Tim 2026-10-09) and A5.1/A5.2 (A5 RATIFIED by Tim 2026-10-11). One
row per Tremou et al. 2018 cluster:

  T1  47 Tuc only: Gaussian mean 0.23, sigma 0.05, truncated at 0 (Abbate et al.
      2018). M15 gets no T1 (A3.1: the Q1 pipeline is not used on M15).
  T2  clusters with a Zhang et al. 2025 Table S7 value (read as n_e per A1.5):
      p(n_e) proportional to n_e^-1 exp(-n_e^2 / (2 sigma_Z^2)) on [L, inf),
      L bracketed at {T3/10, T3/100}.
  T3  every other cluster: log-uniform on [T3/100, T3] (A5.1), i.e. log10 n_e
      uniform on [log10 T3 - 2, log10 T3]. T3 is the upper bound, never a
      central estimate, so it is used as an assumed ceiling, as sec. 6.2
      pre-registers. Reported variant (does not enter the headline):
      log-uniform on [T3/10, T3]. The original RECOMP-TIER-1 form (log-normal
      centred on T3, width 1 dex) is preserved in a5_original/tiers.csv.

Each cluster takes the highest tier available. r_c is the BH v4 core radius
everywhere, T3 included (A1.12). T3 values are recomputed here from the same
t3.py functions that produced paper/i/data/t3_inputs.csv (not read back from the
rounded CSV), so they match t3.py's output to full float precision.

Calibration rule (sec. 6.2 as amended by A5.2): T3 is compared with the
reference n_e on the set sec. 6.2 names, {47 Tuc, M5, M13, M15}: 0.23 for
47 Tuc, sigma_Z for the T2 clusters, and for M15 Anderson's < 5 cm^-3 limit
(primary) and Freire's ~0.2 (secondary) - both hard-coded references, no M15
data are read (T4 guard). A cluster fails where T3 exceeds any of its
references by more than 1 dex; >= 2 failing clusters exclude T3 from the
headline. The executed-set table (47 Tuc plus every T2 cluster, RECOMP-TIER-1)
is kept as a reported row in TIER_REPORT.md, and the paper notes the executed
set differed from the named one.

CPU-only; no Monte Carlo in the table build, no GPU imports. The A5.1 sampler
(sample_t3_loguniform) is defined here so the family has one definition; it
takes a numpy Generator but needs no numpy import of its own.

Output: paper/i/q2/tiers.csv (plus a summary to stdout).
"""
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER_I = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(PAPER_I, "scripts"))
import t3  # paper/i/scripts/t3.py: m_enc_plummer, n_e_steady, bh_lookup, norms

DATA = os.path.join(PAPER_I, "data")
T1_CLUSTER = "47 Tuc"
T1_MEAN = 0.23
T1_SIGMA = 0.05
T3_LABEL = "assumed ceiling (no-removal)"
# A5.1: ratified T3 family is log-uniform on [T3/T3_DIVISOR, T3]; the reported
# variant divides by 10 instead of 100. The upper bound is T3 itself in both.
T3_DIVISOR = 100.0
T3_DIVISOR_REPORTED = 10.0
# A5.2 calibration: the set sec. 6.2 names, and M15's two hard references.
CALIB_NAMED = ("47 Tuc", "M5", "M13", "M15")
M15_REF_PRIMARY = ("Anderson 1993 upper limit", 5.0)     # cm^-3, "< 5"
M15_REF_SECONDARY = ("Freire 2001 (field standard)", 0.2)  # cm^-3, "~0.2"


def sample_t3_loguniform(rng, size, t3, lo_div=T3_DIVISOR):
    """A5.1 T3 family: log10 n_e uniform on [log10(t3) - w, log10(t3)],
    w = log10(lo_div). lo_div=100 gives the ratified [T3/100, T3]; lo_div=10
    the reported [T3/10, T3] variant. The upper bound is T3 by construction,
    so no draw can exceed it. `rng` is a numpy Generator (10** works on its
    arrays without importing numpy here)."""
    w = math.log10(lo_div)
    return 10.0 ** (math.log10(t3) - w + w * rng.random(size))


def load_tremou():
    path = os.path.join(DATA, "tremou2018", "tremou2018_per_cluster.csv")
    with open(path, encoding="utf-8") as fh:
        next(fh)
        return [r["ID"] for r in csv.DictReader(fh)]


def load_zhang():
    """Zhang S7 1-sigma values keyed by Tremou ID, plus raw rows for audit."""
    alias = {
        "NGC 5904 (M5)": "M5",
        "NGC 6205 (M13)": "M13",
        "Terzan 5": "Terzan 5",
        "NGC 6626 (M28)": "M28",
        "NGC 6266 (M62)": "M62",
    }
    out = {}
    with open(os.path.join(DATA, "zhang2025_ne.csv"), encoding="utf-8") as fh:
        lines = [ln for ln in fh if not ln.startswith("#")]
        for row in csv.DictReader(lines):
            out[alias[row["cluster"]]] = {
                "source_name": row["cluster"],
                "sigma_Z": float(row["n_upper_1sigma_cm3"]),
            }
    return out


def t3_values():
    """Recompute T3 exactly as t3.py does, keyed by Tremou ID."""
    tab = t3.bh_lookup()
    f_phase = (t3.T_UPRGB + t3.T_AGB) / t3.T_MS
    out = {}
    for cid in load_tremou():
        k = t3.norm(cid).replace("terzan", "ter").replace("djorg", "djor")
        b = tab.get(k)
        if b is None:
            out[cid] = None
            continue
        M = float(b["Mass_Msun"])
        rc = float(b["rc_pc"])
        n_g = t3.m_enc_plummer(rc, M, rc) / t3.MEAN_M_LUM * t3.F_TURNOFF * f_phase
        mdot = n_g * t3.MDOT_PER_GIANT
        out[cid] = {"T3": t3.n_e_steady(mdot, rc), "r_c_pc": rc, "bh": b["Cluster"]}
    return out


def delta_dex(t3_val, ref):
    return math.log10(t3_val / ref)


def main():
    tremou = load_tremou()
    zhang = load_zhang()
    t3v = t3_values()

    zhang_missing = sorted(set(zhang) - set(tremou))
    rows = []
    skipped = []
    for cid in tremou:
        tv = t3v.get(cid)
        if tv is None:
            skipped.append((cid, "no T3 (no BH v4 match); no value invented"))
            rows.append({
                "cluster": cid, "tier": "MISSING", "prior_family": "",
                "prior_parameters": "", "source": "", "notes":
                "no T3 available; tier not assigned",
                "T3_n_e_cm3": "", "r_c_pc": "", "bh_v4_name": "",
                "sigma_Z_cm3": "", "L_T3_over_10_cm3": "", "L_T3_over_100_cm3": "",
                "calib_reference": "", "calib_delta_dex": "",
                "calib_delta_dex_alt": "",
            })
            continue
        if cid in zhang_missing:
            skipped.append((cid, "Zhang S7 cluster not in Tremou sample; skipped"))
            continue
        T3, rc = tv["T3"], tv["r_c_pc"]
        base = {
            "cluster": cid, "T3_n_e_cm3": repr(T3), "r_c_pc": repr(rc),
            "bh_v4_name": tv["bh"],
        }
        if cid == T1_CLUSTER:
            base.update({
                "tier": "T1",
                "prior_family": "Gaussian truncated at 0",
                "prior_parameters": "mean=%.4g cm^-3, sigma=%.4g cm^-3, truncated at 0"
                                    % (T1_MEAN, T1_SIGMA),
                "source": "Abbate et al. 2018",
                "notes": "published n_e likelihood (sec. 6.2 T1)",
                "sigma_Z_cm3": "",
            })
        elif cid in zhang:
            sz = zhang[cid]["sigma_Z"]
            base.update({
                "tier": "T2",
                "prior_family": "p(n_e) prop. n_e^-1 exp(-n_e^2/(2 sigma_Z^2)) on [L, inf)",
                "prior_parameters": "sigma_Z=%.4g cm^-3; L in {%.6g, %.6g} cm^-3 "
                                    "(T3/10, T3/100)" % (sz, T3 / 10.0, T3 / 100.0),
                "source": "Zhang2025 Table S7 limit (%s), read as n_e per A1.5; "
                          "prior form = analysis assumption (I:255)"
                          % zhang[cid]["source_name"],
                "notes": "1-sigma upper limit; no published likelihood",
                "sigma_Z_cm3": repr(sz),
                "prior_form_source": "ANALYSIS",
            })
        else:
            base.update({
                "tier": "T3",
                "prior_family": "Log-uniform on [T3/%d, T3]" % int(T3_DIVISOR),
                "prior_parameters": "log10 n_e uniform on [log10(T3)-%.1f, "
                                    "log10(T3)] = [%.6g, %.6g] cm^-3; "
                                    "reported variant [T3/%d, T3] = [%.6g, %.6g] cm^-3"
                                    % (math.log10(T3_DIVISOR), T3 / T3_DIVISOR, T3,
                                       int(T3_DIVISOR_REPORTED),
                                       T3 / T3_DIVISOR_REPORTED, T3),
                "source": "t3.py stellar-wind envelope (BH v4 mass and r_c)",
                "notes": T3_LABEL + "; upper bound = T3, never a central estimate",
                "sigma_Z_cm3": "",
            })
        base["L_T3_over_10_cm3"] = repr(T3 / 10.0)
        base["L_T3_over_100_cm3"] = repr(T3 / 100.0)
        base["calib_reference"] = ""
        base["calib_delta_dex"] = ""
        base["calib_delta_dex_alt"] = ""
        rows.append(base)

    # Calibration (sec. 6.2 as amended by A5.2): the verdict is stated on the
    # set sec. 6.2 names, {47 Tuc, M5, M13, M15}. References: T1_MEAN for
    # 47 Tuc, sigma_Z for the T2 clusters, and for M15 the two hard-coded
    # references (no M15 data read, T4 guard). The RECOMP-TIER-1 executed set
    # (47 Tuc + every T2 cluster) is kept as reported rows: those deltas are
    # recorded too, but only named-set clusters enter the verdict count.
    calib = []
    for r in rows:
        refs = None
        if r["cluster"] == T1_CLUSTER:
            refs = [("Abbate 2018 mean (T1)", T1_MEAN)]
        elif r["cluster"] == "M15":
            refs = [M15_REF_PRIMARY, M15_REF_SECONDARY]
        elif r["tier"] == "T2":
            refs = [("Zhang 2025 sigma_Z (executed-set reported row)",
                     float(r["sigma_Z_cm3"]))]
        if refs is None:
            continue
        d = delta_dex(float(r["T3_n_e_cm3"]), refs[0][1])
        r["calib_reference"] = refs[0][0]
        r["calib_delta_dex"] = "%.6f" % d
        if len(refs) > 1:
            r["calib_delta_dex_alt"] = "%.6f" % delta_dex(
                float(r["T3_n_e_cm3"]), refs[1][1])
        calib.append((r["cluster"], float(r["T3_n_e_cm3"]), refs, d,
                      r["cluster"] in CALIB_NAMED))

    def cluster_fails(entry):
        # a named-set cluster fails if T3 exceeds ANY of its references by >1 dex
        cid, t3v, refs, _, _ = entry
        return any(delta_dex(t3v, rv) > 1.0 for _, rv in refs)

    named = [e for e in calib if e[4]]
    n_exceed = sum(1 for e in named if cluster_fails(e))
    verdict = "T3 excluded from headline" if n_exceed >= 2 else "T3 retained"

    cols = ["cluster", "tier", "prior_family", "prior_parameters", "source",
            "notes", "T3_n_e_cm3", "r_c_pc", "bh_v4_name", "sigma_Z_cm3",
            "L_T3_over_10_cm3", "L_T3_over_100_cm3", "calib_reference",
            "calib_delta_dex", "calib_delta_dex_alt", "prior_form_source"]
    out = os.path.join(HERE, "tiers.csv")
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    counts = {}
    for r in rows:
        counts[r["tier"]] = counts.get(r["tier"], 0) + 1
    print("rows:", len(rows), "tier counts:", counts)
    print("zhang clusters missing from Tremou (skipped):", zhang_missing or "none")
    print("clusters with no T3:", [c for c, _ in skipped if "no T3" in _] or "none")
    print("calibration delta-dex (primary ref):",
          {c: round(d, 4) for c, _, refs, d, _ in calib})
    print("M15 secondary ref delta-dex:",
          round(delta_dex(float(next(r for r in rows if r["cluster"] == "M15")
                          ["T3_n_e_cm3"]), M15_REF_SECONDARY[1]), 4))
    print("named set %s: %d of %d exceed 1 dex -> verdict: %s"
          % (list(CALIB_NAMED), n_exceed, len(named), verdict))
    print("executed-set reported rows (outside the named set):",
          [c for c, _, _, _, inm in calib if not inm] or "none")
    print("wrote", out)
    return verdict


if __name__ == "__main__":
    main()
