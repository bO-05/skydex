"""Characterise every uncatalogued Tier A star: joint period, amplitudes, light-curve shape, split halves, a coarse type.

Usage: uv run --project ../pn-binaries python -I scripts/h05_characterise.py
Writes results/candidates.csv.
"""
import sys
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "pn-binaries/scripts"))
import numpy as np, pandas as pd
import pnlib


def lsq(t, m, e, freqs):
    w = 1 / e**2
    cols = [np.ones_like(t)]
    for f in freqs:
        cols += [np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
    A = np.c_[tuple(cols)]
    cov = np.linalg.pinv((A * w[:, None]).T @ A); c = cov @ (A * w[:, None]).T @ m
    chi = float(np.sum(w * (m - A @ c) ** 2))
    return c, cov * chi / max(1, len(t) - len(c)), chi


def one(a):
    sid, f0 = a
    sets = {"gaia": pnlib.load_gaia(ROOT / "data/gaia_epoch" / f"{sid}.csv", "g")}
    for b, v in pnlib.load_ztf(ROOT / "data/ztf" / f"{sid}.csv").items():
        if len(v[0]) >= pnlib.MIN_ZTF:
            sets[f"ztf_{b}"] = v
    scale = {k: max(1.0, np.sqrt(lsq(*v, [f0])[2] / (len(v[0]) - 3))) for k, v in sets.items()}
    span = max(v[0].max() for v in sets.values()) - min(v[0].min() for v in sets.values())
    grid = f0 + np.linspace(-0.6, 0.6, 2401) / span
    chi = np.zeros_like(grid)
    for k, (t, m, e) in sets.items():
        chi += np.array([lsq(t, m, e * scale[k], [f])[2] for f in grid])
    i = int(np.argmin(chi)); f = float(grid[i]); ins = grid[chi <= chi[i] + 1]; ferr = float((ins.max() - ins.min()) / 2)
    out = dict(source_id=sid, freq=f, period_d=1 / f, period_err_d=ferr / f**2, n_gaia=len(sets["gaia"][0]))
    ph = {}
    for k, (t, m, e) in sets.items():
        c, cov, _ = lsq(t, m, e, [f, 2 * f])
        a1 = float(np.hypot(c[1], c[2])); th = np.arctan2(-c[2], -c[1])
        v = np.array([np.cos(2 * th), np.sin(2 * th)])
        out[f"amp_{k}"] = a1
        out[f"r21_{k}"] = float(np.hypot(c[3], c[4]) / a1)
        out[f"shape_{k}"] = float((c[3] * v[0] + c[4] * v[1]) / a1)
        c3, cov3, _ = lsq(t, m, e, [f, 2 * f, f / 2])
        out[f"sub_{k}"] = float(np.hypot(c3[5], c3[6]) / a1)
        out[f"sub_err_{k}"] = float(np.sqrt((cov3[5, 5] + cov3[6, 6]) / 2) / a1)
        ph[k] = (th / (2 * np.pi)) % 1.0
        tm = np.median(t); hp = []
        for sel in (t <= tm, t > tm):
            if sel.sum() >= 10:
                cc, cv, _ = lsq(t[sel], m[sel], e[sel], [f])
                hp.append(((np.arctan2(-cc[2], -cc[1]) / (2 * np.pi)) % 1.0, np.sqrt((cv[1, 1] + cv[2, 2]) / 2) / max(np.hypot(cc[1], cc[2]), 1e-9) / (2 * np.pi)))
        if len(hp) == 2:
            out[f"half_dphi_{k}"] = float(((hp[1][0] - hp[0][0] + 0.5) % 1.0) - 0.5)
            out[f"half_dphi_err_{k}"] = float(np.hypot(hp[0][1], hp[1][1]))
        out[f"n_{k}"] = len(t)
    for k in sets:
        if k != "gaia":
            out[f"phase_off_{k}"] = float(((ph[k] - ph["gaia"] + 0.5) % 1.0) - 0.5)
    # time of maximum light (Gaia), BJD
    t = sets["gaia"][0]; c, _, _ = lsq(*sets["gaia"], [f]); phi = (np.arctan2(-c[2], -c[1]) / (2 * np.pi)) % 1.0
    out["t0_max_bjd"] = float((np.round(np.median(t) * f - phi) + phi) / f + pnlib.GAIA_T0)
    return out


if __name__ == "__main__":
    ta = pd.read_csv(ROOT / "results/hsd_tierA.csv", dtype={"source_id": "int64"})
    ta = ta[(ta.role == "uncatalogued") & ta.tierA]
    with Pool(16) as pool:
        res = pd.DataFrame(pool.map(one, [(int(r.source_id), float(r.f_gaia)) for r in ta.itertuples()]))
    ann = pd.read_csv(ROOT / "results/screen_annot.csv", dtype={"source_id": "int64"}, keep_default_na=False)
    out = ta[["source_id", "k", "band", "fap_gaia", "fap_ztf", "perm_fap_gaia", "perm_fap_ztf"]].merge(res, on="source_id").merge(
        ann[["source_id", "ra", "dec", "Gmag", "BP-RP", "phot_variable_best_class", "in_vari_eclipsing_binary"]], on="source_id")
    amp_z = out[["amp_ztf_g", "amp_ztf_r"]].max(axis=1)
    sub_sig = np.maximum(out.sub_gaia / out.sub_err_gaia, 0)
    def typ(r):
        subs = [(r.get(f"sub_{k}"), r.get(f"sub_err_{k}")) for k in ("gaia", "ztf_g", "ztf_r")]
        unequal = any(np.isfinite(s) and np.isfinite(se) and s > 0.15 and s / se > 4 for s, se in subs if s is not None)
        r21 = np.nanmax([r.get("r21_gaia", np.nan), r.get("r21_ztf_g", np.nan), r.get("r21_ztf_r", np.nan)])
        if unequal:
            return "alternate minima unequal: orbital period is twice the listed one (eclipsing or ellipsoidal)"
        if r.get("r21_gaia", 0) > 0.35:
            return "strongly non-sinusoidal (eclipses or pulsation)"
        return "near-sinusoidal (heated companion, ellipsoidal, or rotation)"
    out["light_curve_type"] = out.apply(typ, axis=1)
    out.sort_values("Gmag").to_csv(ROOT / "results/candidates.csv", index=False)
    pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
    print(out.light_curve_type.value_counts().to_string())
    print("phase offset ZTF-Gaia |median|:", round(float(np.nanmedian(np.abs(out[["phase_off_ztf_g", "phase_off_ztf_r"]].to_numpy()))), 3),
          "| split-half |dphi| over 3 sigma (Gaia):", int((np.abs(out.half_dphi_gaia) > 3 * out.half_dphi_err_gaia).sum()), "of", len(out))
    print(out[["source_id", "Gmag", "BP-RP", "period_d", "amp_gaia", "amp_ztf_g", "amp_ztf_r", "r21_gaia", "sub_gaia", "phot_variable_best_class"]].round(4).head(40).to_string(index=False))
