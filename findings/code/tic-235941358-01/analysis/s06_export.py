"""Skydex entry, step 6: frozen inputs, plot series, per-transit depths, secondary-eclipse check and the PS1 cutout.

reads  out/skydex/windows.csv, fit_rho.json, fit_free.json, chain_rho.npy, gaia.json, archival.json, known.json,
       triceratops.json, hires.json, hires_rv.csv (s10_hires.py), out/audit/lc_cache/235941358.pkl, out/skydex/raw/ps1_{g,r,i}.fits
writes out/skydex/export/: lc_windows.csv (frozen fit input + best model), binned_lightcurve.csv, model_curve.csv,
       transit_depths.csv, transit_times_2027.csv, summary.json, cutout.webp
usage: python skydex/tic235941358/s06_export.py
"""
import csv, json, math, pickle
from pathlib import Path
import numpy as np, batman
from astropy.io import fits
from PIL import Image
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; HERE.mkdir(parents=True, exist_ok=True)
ROOT = HERE.parents[1]
EX = HERE / "export"; EX.mkdir(exist_ok=True)
fit = json.load(open(HERE / "fit_rho.json")); fitf = json.load(open(HERE / "fit_free.json"))
b = fit["best"]
P, T0 = b["P"], b["t0"]
G = 6.674e-8
aR = (G * 10 ** b["log10_rho"] * (P * 86400) ** 2 / (3 * math.pi)) ** (1 / 3)
sq = math.sqrt(b["q1"]); U = [2 * sq * b["q2"], sq * (1 - 2 * b["q2"])]
CAD = {"2min": 120, "200s": 200, "10min": 600}


def model(t, cad_s):
    p = batman.TransitParams(); p.t0 = T0; p.per = P; p.rp = b["k"]; p.a = aR; p.inc = math.degrees(math.acos(b["b"] / aR))
    p.ecc = 0; p.w = 90; p.limb_dark = "quadratic"; p.u = U
    ss = max(1, int(round(cad_s / 120)))
    m = batman.TransitModel(p, t, supersample_factor=ss, exp_time=cad_s / 86400) if ss > 1 else batman.TransitModel(p, t)
    return m.light_curve(p) - 1


rows = list(csv.DictReader(open(HERE / "windows.csv")))
g = np.array([r["group"] for r in rows]); sec = np.array([int(r["sector"]) for r in rows]); ep = np.array([int(r["epoch"]) for r in rows])
t = np.array([float(r["btjd"]) for r in rows]); y = np.array([float(r["rel_flux_ppm"]) for r in rows]); e = np.array([float(r["err_ppm"]) for r in rows])
ph = (t - T0 + 0.5 * P) % P - 0.5 * P
keep = np.abs(ph) < 0.25
g, sec, ep, t, y, e, ph = g[keep], sec[keep], ep[keep], t[keep], y[keep], e[keep], ph[keep]
m = np.zeros_like(t)
for k, c in CAD.items():
    s = g == k
    if s.any(): m[s] = model(t[s], c) * 1e6
n_fit = np.round((t - T0) / P).astype(int)          # epoch relative to the fit reference
with open(EX / "lc_windows.csv", "w") as fh:
    fh.write("# TIC 235941358: detrended TESS flux within +-0.25 d of each transit (quadratic baseline outside +-0.07 d).\n")
    fh.write("# Sources: SPOC 2-min PDCSAP (S17-26) and TESS-SPOC FFI (S40-86) light curves from MAST. model_ppm = best MCMC model (exposure-integrated).\n")
    fh.write("cadence,sector,epoch,btjd,flux_ppm,err_ppm,model_ppm\n")
    for i in range(t.size):
        fh.write(f"{g[i]},{sec[i]},{n_fit[i]},{t[i]:.6f},{y[i]:.1f},{e[i]:.1f},{m[i]:.1f}\n")

# binned light curve (10-min bins, inverse-variance) and binned model
edges = np.arange(-0.25, 0.25 + 1e-9, 10 / 1440)
idx = np.digitize(ph, edges) - 1
binned = []
for i in range(len(edges) - 1):
    s = idx == i
    if s.sum() < 5: continue
    w = 1 / e[s] ** 2
    binned.append(((edges[i] + edges[i + 1]) / 2 * 24, (w * y[s]).sum() / w.sum(), 1 / math.sqrt(w.sum()), (w * m[s]).sum() / w.sum(), int(s.sum())))
with open(EX / "binned_lightcurve.csv", "w") as fh:
    fh.write("hours_from_mid,flux_ppm,err_ppm,model_ppm,n_points\n")
    for r in binned: fh.write(f"{r[0]:.4f},{r[1]:.1f},{r[2]:.1f},{r[3]:.1f},{r[4]}\n")
xs = np.linspace(-0.25, 0.25, 241)
mc = model(xs + T0, 120) * 1e6
with open(EX / "model_curve.csv", "w") as fh:
    fh.write("hours_from_mid,model_ppm_2min\n")
    for a, c in zip(xs * 24, mc): fh.write(f"{a:.4f},{c:.1f}\n")

# per-transit depths: scale of the best model fitted to each transit (shape fixed)
dmax = -float(mc.min())
dep = []
for n in np.unique(n_fit):
    s = n_fit == n
    w = 1 / e[s] ** 2
    if (m[s] ** 2 * w).sum() <= 0: continue
    a = (y[s] * m[s] * w).sum() / (m[s] ** 2 * w).sum(); sa = 1 / math.sqrt((m[s] ** 2 * w).sum())
    dep.append((int(n), float(T0 + n * P), str(g[s][0]), int(sec[s][0]), a * dmax, sa * dmax))
dep = np.array(dep, dtype=object)
d, sd = dep[:, 4].astype(float), dep[:, 5].astype(float)
wm = (d / sd ** 2).sum() / (1 / sd ** 2).sum(); chi = float((((d - wm) / sd) ** 2).sum())
odd = dep[:, 0].astype(int) % 2 == 1
def wavg(x, s): return float((x / s ** 2).sum() / (1 / s ** 2).sum()), float(1 / math.sqrt((1 / s ** 2).sum()))
with open(EX / "transit_depths.csv", "w") as fh:
    fh.write("epoch,tc_btjd,cadence,sector,depth_ppm,err_ppm\n")
    for r in dep: fh.write(f"{r[0]},{r[1]:.5f},{r[2]},{r[3]},{r[4]:.1f},{r[5]:.1f}\n")
per_transit = dict(n=len(d), n_positive=int((d > 0).sum()), mean_ppm=wm, chi2=chi, dof=len(d) - 1, odd=wavg(d[odd], sd[odd]), even=wavg(d[~odd], sd[~odd]),
                   first_half=wavg(d[: len(d) // 2], sd[: len(d) // 2]), second_half=wavg(d[len(d) // 2:], sd[len(d) // 2:]),
                   by_cadence={k: wavg(d[dep[:, 2] == k], sd[dep[:, 2] == k]) for k in CAD})
print("per-transit:", json.dumps(per_transit))

# secondary eclipse (phase 0.5) and the transit, same box statistic on the same detrending, all data
secs, fsecs = pickle.load(open(ROOT / "out/audit/lc_cache/235941358.pkl", "rb"))
T14 = fit["T14_h"][1] / 24
def box(phase0):
    ins, outs = [], []
    for s in list(secs) + list(fsecs):
        tt, ff = np.asarray(s["t"], float), np.asarray(s["f"], float); ok = np.isfinite(tt) & np.isfinite(ff); tt, ff = tt[ok], ff[ok]
        if tt.size < 50: continue
        tc0 = T0 + phase0 * P
        for n in range(int(math.floor((tt.min() - tc0) / P)), int(math.ceil((tt.max() - tc0) / P)) + 1):
            dt = tt - (tc0 + n * P); wdw = np.abs(dt) < 0.4; oo = wdw & (np.abs(dt) > 0.07)
            if (np.abs(dt) < T14 / 2).sum() < 3 or (oo & (dt < 0)).sum() < 20 or (oo & (dt > 0)).sum() < 20: continue
            c = np.polyfit(dt[oo], ff[oo], 2); r = ff / np.polyval(c, dt) - 1
            sdv = float(np.std(r[oo]))
            i_ = np.abs(dt) < T14 / 2; o_ = oo & (np.abs(dt) < 3 * T14)
            ins.append((r[i_].mean(), sdv / math.sqrt(i_.sum()))); outs.append((r[o_].mean(), sdv / math.sqrt(o_.sum())))
    a, b_ = np.array(ins), np.array(outs)
    dd = (b_[:, 0] - a[:, 0]) * 1e6; ss = np.hypot(a[:, 1], b_[:, 1]) * 1e6
    return wavg(dd, ss) + (len(dd),)
sec_box = box(0.5); pri_box = box(0.0)
print(f"box depth at transit {pri_box[0]:.0f} +- {pri_box[1]:.0f} ppm ({pri_box[2]} windows); at phase 0.5 {sec_box[0]:.0f} +- {sec_box[1]:.0f} ppm ({sec_box[2]} windows)")

# 2027 transit times with the T0-P covariance of the chain
ch = np.load(HERE / "chain_rho.npy").astype(float)
t0s, ps = ch[:, 0], ch[:, 1]
rho_tp = float(np.corrcoef(t0s, ps)[0, 1])
with open(EX / "transit_times_2027.csv", "w") as fh:
    fh.write("epoch_from_ref,mid_btjd,mid_bjd_tdb,sigma_min,window_3sigma_start_bjd,window_3sigma_end_bjd\n")
    for pr in fit["predictions_2027"]:
        s_ = pr["sigma_min"] / 1440; half = fit["T14_h"][2] / 48
        fh.write(f"{pr['epoch_from_ref']},{pr['btjd']:.5f},{pr['bjd']:.5f},{pr['sigma_min']:.1f},{pr['bjd'] - 3 * s_ - half:.5f},{pr['bjd'] + 3 * s_ + half:.5f}\n")

# PS1 gri cutout, 180" (720 px at 0.25"/px) -> 512 px, North up, East left, asinh stretch
ims = []
for f in "irg":
    d_ = fits.getdata(HERE / "raw" / f"ps1_{f}.fits").astype(float)
    d_ = np.nan_to_num(d_, nan=np.nanmax(d_)); d_ -= np.median(d_)          # NaN = saturated core: fill with the maximum
    ims.append(d_ / np.percentile(d_, 99.5))
rgb = np.dstack([np.arcsinh(25 * np.clip(x, 0, None)) / np.arcsinh(25 * 3.0) for x in ims])
rgb = (np.clip(rgb, 0, 1) * 255).astype(np.uint8)[::-1]          # FITS row 0 is South: flip so North is up
Image.fromarray(rgb).resize((512, 512), Image.LANCZOS).save(EX / "cutout.webp", "WEBP", quality=82, method=6)
print("cutout", (EX / "cutout.webp").stat().st_size, "bytes")

def hires_summary():
    """s10_hires.py results without the bulky arrays (CCF samples, per-order line counts)."""
    if not (HERE / "hires.json").exists(): return None
    h = json.load(open(HERE / "hires.json"))
    for e in h["exposures"]:
        e["wave"] = {k: v for k, v in e["wave"].items() if k not in ("per_order_n", "m", "vote_shifts")}
    for v in h["sb2"].values():
        v.pop("ccf_v", None); v.pop("ccf", None)
    return h


summary = dict(
    fit_rho={k: fit[k] for k in ("T0_btjd", "P_d", "sigma_T0_min", "sigma_P_s", "k", "depth_k2_ppm", "b", "b_95", "rho_gcc", "aR", "inc_deg", "Rp_re", "Rp_re_95", "T14_h", "T23_h",
                                  "frac_grazing", "frac_b_gt_0p9", "u1", "u2", "dchi2", "chi2_best", "chi2_null", "n_points", "n_transits", "best", "best_model_min_ppm", "priors", "autocorr", "steps", "walkers", "groups")},
    fit_free={k: fitf[k] for k in ("P_d", "k", "b", "b_95", "rho_gcc", "aR", "Rp_re", "Rp_re_95", "T14_h", "frac_grazing", "dchi2")},
    t0_p_correlation=rho_tp, per_transit=per_transit, box_transit=pri_box, box_phase_half=sec_box,
    gaia=json.load(open(HERE / "gaia.json")), archival=json.load(open(HERE / "archival.json")),
    triceratops={k: v for k, v in json.load(open(HERE / "triceratops.json")).items() if k != "stars"} if (HERE / "triceratops.json").exists() else None,
    known=json.load(open(HERE / "known.json")),
    crossdata=json.load(open(HERE / "crossdata.json")) if (HERE / "crossdata.json").exists() else None,
    external=json.load(open(HERE / "external.json")) if (HERE / "external.json").exists() else None,
    hires=hires_summary())
json.dump(summary, open(EX / "summary.json", "w"), indent=1, default=str)
print("T0-P correlation", rho_tp)
import shutil
for f in ("gaia_epoch_rv.csv", "cfa_rv.csv", "hires_rv.csv"):
    shutil.copy(HERE / f, EX / f)
shutil.copy(Path(__file__).resolve().parent / "verify.py", EX / "verify.py")
