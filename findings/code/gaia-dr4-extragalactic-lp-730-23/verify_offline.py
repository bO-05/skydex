#!/usr/bin/env python3
"""100% offline raw per-CCD Gaia DR4 EPOCH_ASTROMETRY verification for LP 730-23 + 5
extragalactic-origin (retrograde & Gaia-Sausage-Enceladus) exoplanet/substellar candidates
and 2 documented controls (G 165-38, TYC 3039-527-1). Zero network access required."""
import csv
import math
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
YEAR_NS = 365.25 * 86400.0 * 1e9

TARGETS = [
    ("LP 730-23", "Gaia-ASOI-04289", "lp730_23_epoch_astrometry.csv"),
    ("G 17-27",   "Gaia-ASOI-04471", "g17_27_epoch_astrometry.csv"),
    ("WT 697",    "Gaia-ASOI-06281", "wt697_epoch_astrometry.csv"),
    ("LP 888-25", "Gaia-ASOI-00039", "lp888_25_epoch_astrometry.csv"),
    ("LP 576-37", "Gaia-ASOI-02496", "lp576_37_epoch_astrometry.csv"),
    ("LP 719-26", "Gaia-ASOI-03578", "lp719_26_epoch_astrometry.csv"),
    ("G 165-38",  "Gaia-ASOI-06917", "g165_38_epoch_astrometry.csv"),
]

def parse_arr(cell, cast=float):
    out = []
    for tok in cell.strip().strip("()").split(","):
        tok = tok.strip()
        if cast is bool:
            out.append(tok.lower() == "true")
        elif tok in ("", "NaN", "null", "None"):
            out.append(float("nan"))
        else:
            out.append(cast(tok))
    return out

def fnum(val):
    try:
        v = float(val)
        return v if math.isfinite(v) else None
    except Exception:
        return None

def load_epochs(path):
    with open(path, "r") as f:
        rows = list(csv.DictReader(f))
    t_days, tau_yr, psi_deg, w_mas, sig_mas, f_plx = [], [], [], [], [], []
    n_mp = sum(1 for r in rows if "true" in r.get("is_multipeak", "").lower())
    n_bl = sum(1 for r in rows if "true" in r.get("is_blended", "").lower())
    for r in rows:
        bary, fw = fnum(r.get("obs_time_bary_corr")), fnum(r.get("parallax_factor_al"))
        if bary is None or fw is None:
            continue
        t_ns = parse_arr(r["obs_time_tcb"])
        psi = parse_arr(r["scan_pos_angle"])
        w = parse_arr(r["centroid_pos_al"])
        e = parse_arr(r["centroid_pos_error_al"])
        used = parse_arr(r["used_by_agis_al"], bool)
        exc = fnum(r.get("agis_source_excess_noise")) or 0.0
        for k in range(1, min(10, len(w))):
            if not used[k]:
                continue
            if not all(math.isfinite(x) for x in (w[k], e[k], psi[k], t_ns[k])):
                continue
            if abs(w[k]) > 1e5 or e[k] > 1e4 or e[k] <= 0:
                continue
            tau = (t_ns[k] + bary) / YEAR_NS - 7.5
            t_days.append(tau * 365.25)
            tau_yr.append(tau)
            psi_deg.append(psi[k])
            w_mas.append(w[k])
            sig_mas.append(math.hypot(e[k], exc))
            f_plx.append(fw)
    return {
        "n_ccds": len(w_mas), "n_mp": n_mp, "n_bl": n_bl,
        "t": np.array(t_days), "tau": np.array(tau_yr),
        "psi": np.radians(np.array(psi_deg)),
        "w": np.array(w_mas), "sig": np.array(sig_mas), "f_plx": np.array(f_plx),
    }

def wls(X, y, sig):
    inv = 1.0 / sig
    beta, _, _, _ = np.linalg.lstsq(X * inv[:, None], y * inv, rcond=None)
    return beta, float(np.sum(((y - X @ beta) / sig) ** 2))

def thiele_innes_a0(A, B, F, G):
    u = 0.5 * (A*A + B*B + F*F + G*G)
    v = A*G - B*F
    return math.sqrt(u + math.sqrt(max(0.0, u*u - v*v)))

def main():
    cat = pd.read_csv(HERE / "catalog.csv", dtype={"gaia_dr4_source_id": str})
    cmap = {r["gaia_candidate_id"]: r for _, r in cat.iterrows()}
    for name, cid, fn in TARGETS:
        row = cmap[cid]
        d = load_epochs(HERE / fn)
        assert d["n_mp"] == 0 and d["n_bl"] == 0
        sinp, cosp = np.sin(d["psi"]), np.cos(d["psi"])
        X5 = np.column_stack([sinp, cosp, d["tau"]*sinp, d["tau"]*cosp, d["f_plx"]])
        Xsc = np.column_stack([X5, np.cos(2*d["psi"]), np.sin(2*d["psi"]), np.cos(3*d["psi"]), np.sin(3*d["psi"])])
        _, chi5 = wls(X5, d["w"], d["sig"])
        _, chisc = wls(Xsc, d["w"], d["sig"])
        P = float(row["period_d"])
        ang = 2.0 * np.pi * d["t"] / P
        ca, sa = np.cos(ang), np.sin(ang)
        Xorb = np.column_stack([X5, ca*cosp, ca*sinp, sa*cosp, sa*sinp])
        Xboth = np.column_stack([Xsc, ca*cosp, ca*sinp, sa*cosp, sa*sinp])
        _, chiorb = wls(Xorb, d["w"], d["sig"])
        bb, chib = wls(Xboth, d["w"], d["sig"])
        a0_j = thiele_innes_a0(*bb[9:13])
        d_orb = chisc - chib
        d_sc = chiorb - chib
        print(f"{name:10s} ({cid}) | {d['n_ccds']:4d} CCDs (0 MP/bl) | dchi2(orb|2psi3psi)={d_orb:6.1f} | dchi2(2psi3psi|orb)={d_sc:4.1f} | joint a0={a0_j:.3f} mas | {row['tier']}")
        assert d_orb > 90.0
        if row["tier"] == "GOLD-FLAGSHIP":
            assert d_sc < 10.0

    ep = pd.read_csv(HERE / "tyc3039_epoch_photometry.csv")[["g_obs_time", "g_mag"]].dropna()
    std_mmag = float(ep["g_mag"].std() * 1000.0)
    print(f"TYC 3039-527-1 epoch phot: N={len(ep)}, std={std_mmag:.2f} mmag (flat)")
    assert len(ep) == 111 and std_mmag < 5.0
    prim = cat[cat["tier"].isin(["GOLD-FLAGSHIP", "SILVER-FLAGSHIP"])]
    excl = prim[prim["andrae23_mh_xgboost"] <= -0.95]
    print(f"Andrae+23 disk/Splash excluded (mh_xgboost <= -0.95): {len(excl)}/6 -> {excl['simbad_name'].tolist()}")
    lp719_mh = float(cat.loc[cat["gaia_candidate_id"] == "Gaia-ASOI-03578", "andrae23_mh_xgboost"].iloc[0])
    assert len(excl) == 4 and lp719_mh > -0.70
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
