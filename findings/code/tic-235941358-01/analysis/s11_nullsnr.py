"""Skydex entry, step 11: null-calibrated S/N of the transit fit (answer to the independent critique, 2026-12-16).

The S/N quoted from the MCMC, sqrt(delta chi2) = 19.7, uses per-window white-noise errors.  Here the exact s01 window
procedure (+-0.40 d windows, quadratic baseline outside +-0.07 d, 4-sigma clipping, same coverage rules) is repeated at
null ephemerides (the real P with T0 shifted by 0.6-15.4 d in 0.04-d steps, so no null window contains a transit),
and the best-fit model shape is matched-filtered in each.  The spread of the null statistic calibrates the real one.
reads  out/audit/lc_cache/235941358.pkl, out/skydex/fit_rho.json
writes out/skydex/export/null_phase_snr.csv (offset_d, n_windows, z) -- the real ephemeris is the row with offset 0
usage: python skydex/tic235941358/s11_nullsnr.py
"""
import json, math, pickle
from pathlib import Path
import numpy as np, batman
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; ROOT = HERE.parents[1]; EX = HERE / "export"
WIN, MASK, MODWIN, DUR = 0.40, 0.07, 0.16, 1.19 / 24
fit = json.load(open(HERE / "fit_rho.json")); b = fit["best"]; P, T0 = b["P"], b["t0"]
aR = (6.674e-8 * 10 ** b["log10_rho"] * (P * 86400) ** 2 / (3 * math.pi)) ** (1 / 3)
sq = math.sqrt(b["q1"]); U = [2 * sq * b["q2"], sq * (1 - 2 * b["q2"])]
secs, fsecs = pickle.load(open(ROOT / "out/audit/lc_cache/235941358.pkl", "rb"))
LCS = []
for s in list(secs) + list(fsecs):
    t, f = np.asarray(s["t"], float), np.asarray(s["f"], float); ok = np.isfinite(t) & np.isfinite(f)
    if ok.sum() >= 50: LCS.append((t[ok], f[ok]))


def shape(dt, cad):
    """Best-fit model (ppm, negative in transit) at time offsets dt from mid-transit, integrated over the exposure."""
    p = batman.TransitParams(); p.t0 = 0.0; p.per = P; p.rp = b["k"]; p.a = aR; p.inc = math.degrees(math.acos(b["b"] / aR))
    p.ecc = 0; p.w = 90; p.limb_dark = "quadratic"; p.u = U
    ss = max(1, int(round(cad * 86400 / 120)))
    m = batman.TransitModel(p, dt, supersample_factor=ss, exp_time=cad) if ss > 1 else batman.TransitModel(p, dt)
    return (m.light_curve(p) - 1) * 1e6


def stat(t0):
    num = den = 0.0; nw = 0
    for t, f in LCS:
        cad = float(np.median(np.diff(t)))
        if cad > 0.01: continue                                   # 30-min sectors are not in the fit
        for n in range(int(math.floor((t.min() - t0) / P)), int(math.ceil((t.max() - t0) / P)) + 1):
            dt = t - (t0 + n * P); w = np.abs(dt) < WIN; oot = w & (np.abs(dt) > MASK); need = DUR / cad
            if (np.abs(dt) < DUR / 2).sum() < 0.5 * need or (oot & (dt < 0)).sum() < need or (oot & (dt > 0)).sum() < need: continue
            keep = oot.copy()
            for _ in range(3):
                c = np.polyfit(dt[keep], f[keep], 2); r = f / np.polyval(c, dt) - 1
                sd = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep]))); keep = oot & (np.abs(r) < 4 * sd)
            y = (f / np.polyval(c, dt) - 1) * 1e6
            g = w & ((np.abs(y) < 5 * sd * 1e6) | (np.abs(dt) < MASK)) & (np.abs(dt) < MODWIN)
            m = shape(dt[g], cad); e = sd * 1e6
            num += float((y[g] * m).sum()) / e ** 2; den += float((m * m).sum()) / e ** 2; nw += 1
    return num / math.sqrt(den) if den > 0 else float("nan"), nw      # positive for a dip (y and m both negative)


rows = [(0.0,) + stat(T0)]
for off in np.arange(0.6, P - 0.6 + 1e-9, 0.04):
    rows.append((float(off),) + stat(T0 + off))
z = np.array([r[1] for r in rows[1:]])
print(f"real: z = {rows[0][1]:.2f} on {rows[0][2]} windows; nulls: {z.size}, mean {z.mean():+.2f}, sd {z.std(ddof=1):.3f}, "
      f"max {z.max():.2f} -> calibrated S/N {(rows[0][1] - z.mean()) / z.std(ddof=1):.1f}")
with open(EX / "null_phase_snr.csv", "w") as fh:
    fh.write("# TIC 235941358: matched-filter statistic of the best-fit model in s01-style windows at null ephemerides (s11_nullsnr.py).\n")
    fh.write("# offset_d = shift of T0 at the real period; row 0 is the real ephemeris. z = sum(y m / e^2) / sqrt(sum(m^2 / e^2)), dip positive.\n")
    fh.write("offset_d,n_windows,z\n")
    for o, zz, nw in rows: fh.write(f"{o:.2f},{nw},{zz:.4f}\n")
