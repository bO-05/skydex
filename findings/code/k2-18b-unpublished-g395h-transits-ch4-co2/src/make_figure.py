"""Skydex figure + plot data: new-pair spectrum with best-fit full and no-CH4 models; CO2 sensitivity."""
import sys, json, io, contextlib, numpy as np
sys.path.insert(0, "src")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from forward import Model, K218

def binned(spec, rj):
    r = json.load(open(rj)); sp = r["species"]; b = r["best"]
    D = np.genfromtxt(spec, delimiter=",", names=True)
    with contextlib.redirect_stdout(io.StringIO()):
        m = Model(species=sp, npress=60)
    wl, d = m.spectrum({s: b[f"log_{s}"] for s in sp}, T=b["T"], logpc=b["logPc"], rp_ref=b["fR"] * K218["Rp"])
    return D, m.bin(wl, d, D["wave_lo"], D["wave_hi"]), b["offset2"]

D, full, off = binned("spectra/combined_new_eureka.csv", "retrievals/new_full.json")
_, noch4, off_n = binned("spectra/combined_new_eureka.csv", "retrievals/new_noCH4.json")
B = np.genfromtxt("spectra/combined_bench_eureka.csv", delimiter=",", names=True)
bfull = json.load(open("retrievals/bench_full.json"))["best"]["offset2"]
wc = 0.5 * (D["wave_lo"] + D["wave_hi"]); n2 = D["det"] == 2
y = D["depth_ppm"] - np.where(n2, off, 0)              # put NRS2 on NRS1 scale
yb = B["depth_ppm"] - np.where(B["det"] == 2, bfull, 0)
noch4_s = noch4 + np.where(n2, off_n - off, 0)          # same reference as y
grid = [-4, -3.5, -3, -2.5, -2]
f_new = [0.006, 0.022, 0.034, 0.080, 0.112]; f_all = [0.016, 0.042, 0.092, 0.242, 0.314]

fig, ax = plt.subplots(2, 1, figsize=(8, 6.4), gridspec_kw=dict(height_ratios=[2, 1]))
for lo, hi, c in [(3.20, 3.45, "#f4a26133"), (4.22, 4.38, "#2a9d8f33"), (4.58, 4.82, "#88888833")]:
    ax[0].axvspan(lo, hi, color=c, lw=0)
ax[0].errorbar(wc, yb, B["err_ppm"], fmt="s", ms=2.5, color="#aaaaaa", elinewidth=0.6, label="o004+o007 (published visits, our reduction)")
ax[0].errorbar(wc, y, D["err_ppm"], fmt="o", ms=3, color="#257de0", elinewidth=0.8, label="o005+o006 (new)")
for sel in [~n2, n2]:
    ax[0].plot(wc[sel], full[sel] - np.where(n2, off, 0)[sel], color="#e76f51", lw=1.6, label="best fit (all gases)" if sel is n2 else None)
    ax[0].plot(wc[sel], noch4_s[sel] - np.where(n2, off, 0)[sel], color="k", lw=1, ls="--", label="best fit without CH4" if sel is n2 else None)
ax[0].text(3.32, ax[0].get_ylim()[1] * 0.999, "CH4", ha="center", va="top", fontsize=8)
ax[0].text(4.30, ax[0].get_ylim()[1] * 0.999, "CO2", ha="center", va="top", fontsize=8)
ax[0].text(4.70, ax[0].get_ylim()[1] * 0.999, "CO", ha="center", va="top", fontsize=8)
ax[0].set_xlabel("Wavelength (µm)"); ax[0].set_ylabel("Transit depth (ppm)")
ax[0].set_title("K2-18 b, JWST NIRSpec G395H: unpublished GO 2372 visits", fontsize=10)
ax[0].legend(fontsize=7, loc="lower right")
ax[1].axvspan(-3.36 - 0.76, -2.83 + 0.48, color="#2a9d8f22", lw=0, label="Hu+2025 log CO2 (1σ range)")
ax[1].plot(grid, np.array(f_new) * 100, "o-", color="#257de0", label="o005+o006")
ax[1].plot(grid, np.array(f_all) * 100, "s-", color="#444444", label="all four visits")
ax[1].axhline(95, color="#e76f51", ls=":", lw=1); ax[1].text(-3.98, 88, "95% needed to test the claim", fontsize=7, color="#e76f51", va="top")
ax[1].set_ylim(0, 100); ax[1].set_xlabel("Injected log CO2 (volume mixing ratio)"); ax[1].set_ylabel("Recovered ≥3σ (%)")
ax[1].legend(fontsize=7, loc="center right")
fig.tight_layout(); fig.savefig("skydex/figure.png", dpi=130)

r = lambda v, k=1: round(float(v), k)
plot = dict(mode="spectrum", x_label="Wavelength (um)", y_label="Transit depth (ppm; NRS2 offset removed)", series=[
    dict(label="o005+o006 new visits", style="points", color="#257de0", points=[[r(a, 3), r(b), r(e)] for a, b, e in zip(wc, y, D["err_ppm"])]),
    dict(label="Best fit, all gases", style="line", color="#e76f51", points=[[r(a, 3), r(b)] for a, b in zip(wc, full - np.where(n2, off, 0))]),
    dict(label="Best fit without CH4", style="line", color="#222222", points=[[r(a, 3), r(b)] for a, b in zip(wc, noch4_s - np.where(n2, off, 0))]),
    dict(label="o004+o007 (published visits, our reduction)", style="points", color="#aaaaaa", points=[[r(a, 3), r(b), r(e)] for a, b, e in zip(wc, yb, B["err_ppm"])]),
])
json.dump(plot, open("skydex/plot.json", "w"))
print("ok", len(wc))
