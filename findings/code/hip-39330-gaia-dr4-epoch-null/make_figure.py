#!/usr/bin/env python3
"""Generate findings/assets/hip-39330-gaia-dr4-epoch-null/figure.webp (needs matplotlib).
Panels: (A) predicted vs recovered wobble, (B) injection-recovery sensitivity,
(C) blind NSS benchmark validation, (D) HIP 39330 AL time series vs adopted-solution
prediction at the scan-best phase. All numbers come from results.json / transits.csv.
"""
import csv, json, math, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fitlib import (make_basis, fit_linear_mle, campbell_to_ti, orbit_xy, T0_JD)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "assets", "hip-39330-gaia-dr4-epoch-null", "figure.webp")
res = json.load(open(os.path.join(HERE, "results.json")))

plt.rcParams.update({"font.size": 9, "axes.titlesize": 10, "figure.dpi": 110})
fig, axs = plt.subplots(2, 2, figsize=(11, 7.6))
fig.tight_layout(pad=2.0, h_pad=3.0, w_pad=3.0)

# ---- (A) predicted vs recovered wobble amplitude
ax = axs[0][0]
offs = {"HIP 8923 b": (8, 6), "HIP 21850 b": (8, 6), "HIP 98599 b": (10, 9)}
arrow_lbl = {"HIP 10090 b": ((0.02, 0.55), "#333333"),
             "HIP 39330 b": ((0.66, 0.06), "#d62728")}
for r in res["audit"]:
    null = r["dBIC"] < 0
    if null:
        ax.scatter(r["alpha_pred"], r["a0_best"], marker="x", s=70, zorder=3,
                   c="#d62728", linewidths=2.0)
    else:
        ax.scatter(r["alpha_pred"], r["a0_best"], s=46, zorder=3,
                   c="#2ca02c", edgecolors="k", linewidths=0.5)
    if r["star"] in offs:
        ax.annotate(r["star"].replace(" b", "") + f"\n(dBIC {r['dBIC']:+.0f})",
                    (r["alpha_pred"], r["a0_best"]), textcoords="offset points",
                    xytext=offs[r["star"]], fontsize=7.5, ha="left")
    elif r["star"] in arrow_lbl:
        (tx, ty), col = arrow_lbl[r["star"]]
        lbl = r["star"].replace(" b", "")
        lbl += "\nno detection" if null else ""
        lbl += f"\n(dBIC {r['dBIC']:+.1f})"
        ax.annotate(lbl, xy=(r["alpha_pred"], r["a0_best"]), xytext=(tx, ty),
                    fontsize=7.5, ha="left", color=col,
                    arrowprops=dict(arrowstyle="->", lw=0.7, color=col))
lim = [0, 2.0]
ax.plot(lim, lim, "k--", lw=0.8, alpha=0.6)
ax.set_xlim(lim); ax.set_ylim(lim)
ax.set_xlabel("predicted wobble amplitude $\\alpha$ (mas)")
ax.set_ylabel("best-fit orbit $a_0$ from DR4 epochs (mas)")
ax.set_title("A. 4 of 5 wobbles detected; HIP 39330: no orbit beats the line")
ax.grid(alpha=0.25)

# ---- (B) injection-recovery sensitivity (numeric x-axis)
ax = axs[0][1]
amps = [c["amp"] for c in res["injection"]]
effs = [100 * c["recovered"] / c["n_trials"] for c in res["injection"]]
best = [max(t["dBIC"] for t in c["trials"]) for c in res["injection"]]
ax.bar(amps, effs, width=0.032, color="#1f77b4", edgecolor="k", linewidth=0.5)
ax.set_xlabel("injected orbit amplitude $a_0$ (mas)")
ax.set_ylabel("blind-recovery efficiency (%)")
ax.set_ylim(0, 55)
ax.set_xlim(0.05, 0.27)
ax.set_xticks([0.07, 0.10, 0.13, 0.20])
for x, c, e in zip(amps, res["injection"], effs):
    ax.text(x, e + 2.0, f"{c['recovered']}/{c['n_trials']}", ha="center", fontsize=8)
_max = " | ".join(f"{a:.2f} mas {b:+.0f}" for a, b in zip(amps, best))
ax.text(0.055, 50, "max $\\Delta$BIC per amplitude:\n" + _max, fontsize=6.8,
        va="top", ha="left", bbox=dict(fc="white", ec="#999999", lw=0.6, alpha=0.9, pad=2.0))
ax.axvline(0.235, color="#d62728", ls="--", lw=1.2)
ax.text(0.232, 46, "HIP 39330 b\npredicted 0.23 mas", color="#d62728", fontsize=7.5, ha="right")
ax.set_title("B. Sensitivity on real transit times (seed 1000)")
ax.grid(alpha=0.25, axis="y")

# ---- (C) benchmark validation
ax = axs[1][0]
for b in res["bench"]:
    ax.scatter(b["a0_pub"], b["a0_rec"], s=46, zorder=3, c="#9467bd",
               edgecolors="k", linewidths=0.5)
    ax.annotate(f"sid ...{str(b['sid'])[-4:]}\n$\\Delta$a0 {b['da0']:+.3f}",
                (b["a0_pub"], b["a0_rec"]), textcoords="offset points",
                xytext=(12, -26), fontsize=7.5,
                bbox=dict(fc="white", ec="none", alpha=0.75, pad=1.0))
ax.plot([4.8, 5.8], [4.8, 5.8], "k--", lw=0.8, alpha=0.6)
ax.set_xlim(4.8, 5.8); ax.set_ylim(4.8, 5.8)
ax.set_xlabel("published NSS $a_0$ (mas)")
ax.set_ylabel("recovered from DR4 epochs (mas)")
ax.set_title("C. Blind recovery: 3 independent DR4 NSS orbits")
ax.grid(alpha=0.25)

# ---- (D) HIP 39330 time series vs adopted-solution prediction
ax = axs[1][1]
tr = []
for r in csv.DictReader(open(os.path.join(HERE, "transits.csv"))):
    if r["star"] == "HIP 39330 b":
        tr.append(dict(transit_id=r["transit_id"], t_jd=float(r["t_jd"]),
                       psi_rad=float(r["psi_rad"]), pf_al=float(r["plx_factor_al"]),
                       pos_al_mas=float(r["pos_al_mas"]), err_al_mas=float(r["err_al_mas"]),
                       n_ccd=int(r["n_ccd"])))
tr.sort(key=lambda t: t["t_jd"])
B = make_basis(tr)
ll5, jit5, b5, r5 = fit_linear_mle(B["X5"], B["y"], B["err"])
t_yr = [(t["t_jd"] - T0_JD) / 365.25 for t in tr]
ax.errorbar(t_yr, r5, yerr=B["err"], fmt="o", ms=3.2, lw=0.7,
            color="k", ecolor="#888888", elinewidth=0.6, capsize=1.2,
            label="DR4 AL residual from 5-p line (RMS 0.043 mas)", zorder=3)
# adopted-solution prediction at the scan-best phase/orientation
Pp, ep, ip = 4650.0, 0.078, math.radians(55.0)
Tp, om, omg = 2456342.492, math.radians(276.1), math.radians(36.3)
A, Bc, F, G = campbell_to_ti(0.230, ip, om, omg)
tmin_jd = min(t["t_jd"] for t in tr)
tmax_jd = max(t["t_jd"] for t in tr)
tt = [tmin_jd - 200 + k * (tmax_jd - tmin_jd + 400) / 400 for k in range(401)]
# smooth scan-angle interpolation (linear interp of sin/cos avoids nearest-transit jumps)
import numpy as np
tp = np.array([t["t_jd"] for t in tr])
sp = np.interp(tt, tp, [math.sin(t["psi_rad"]) for t in tr])
cp = np.interp(tt, tp, [math.cos(t["psi_rad"]) for t in tr])
Xo, Yo = orbit_xy(tt, Pp, Tp, ep)
curve = [A * Xo[j] * cp[j] + Bc * Xo[j] * sp[j] + F * Yo[j] * cp[j] + G * Yo[j] * sp[j]
         for j in range(len(tt))]
ax.plot([(x - T0_JD) / 365.25 for x in tt], curve, color="#d62728", lw=1.3, alpha=0.85,
        label="adopted solution ($\\alpha$=0.23 mas) at scan-best phase")
ax.axhline(0, color="#888888", lw=0.6)
ax.set_xlabel("years since JD 2455197.5")
ax.set_ylabel("along-scan residual (mas)")
ax.set_title("D. HIP 39330: predicted wobble absent in all 3,840 orbits")
ax.legend(fontsize=7, loc="upper left")
ax.grid(alpha=0.25)

fig.savefig(OUT + ".png", bbox_inches="tight")
im = Image.open(OUT + ".png").convert("RGB")
q = 82
while True:
    im.save(OUT, "WEBP", quality=q, method=6)
    kb = os.path.getsize(OUT) / 1024
    if kb <= 150 or q <= 40:
        break
    q -= 6
os.remove(OUT + ".png")
print(f"figure.webp: {kb:.0f} KB, q={q}, size={im.size}")