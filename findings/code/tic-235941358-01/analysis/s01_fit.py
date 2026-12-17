"""Skydex entry, step 1: transit fit of TIC 235941358 (audit action 5).

batman quadratic limb darkening, exposure-integrated per cadence (2-min SPOC, 10-min and 200-s TESS-SPOC FFI),
circular orbit, emcee.  Free: T0, P, k = Rp/R*, b, rho* (g/cc), q1, q2 (Kipping 2013).
Priors: u1, u2 Gaussian around Claret (2017) TESS LSM values for Teff 5500 K, logg 4.5, [M/H] -0.5 (0.31, 0.27) with
sigma 0.10; b uniform in [0, 1 + k] (grazing allowed); k uniform in [0.005, 0.5];
run "rho": rho* Gaussian from Gaia (M = 0.79 +- 0.07 Msun, R = 0.78 +- 0.06 Rsun -> sampled), run "free": log rho* uniform.
Each transit window (+-0.40 d) is detrended with a quadratic fitted outside +-0.07 d; errors are the out-of-transit
scatter of that window times a red-noise factor (beta, per cadence group, from binned residuals at 1 h).

usage: python skydex/tic235941358/s01_fit.py [--steps=6000] [--walkers=32] [--run=rho|free|both]
reads  out/audit/lc_cache/235941358.pkl (built by out/audit/a04_deep.py from public MAST light curves)
writes out/skydex/fit_<run>.json, out/skydex/windows.csv (frozen fit input), out/skydex/chain_<run>.npy
"""
import json, math, pickle, sys, time, warnings
from pathlib import Path
import numpy as np, batman, emcee
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; HERE.mkdir(parents=True, exist_ok=True)
ROOT = HERE.parents[1]
TIC = 235941358
P0, T00 = 15.958582, 2035.7077          # audit refined ephemeris (2-min + FFI box fit)
DUR = 1.19 / 24
WIN, MASK, MODWIN = 0.40, 0.07, 0.16    # detrend window, transit mask, model window (days)
U_PRIOR = ((0.31, 0.10), (0.27, 0.10))
M_STAR, R_STAR = (0.79, 0.07), (0.78, 0.06)
G = 6.674e-8
opt = {a[2:].split("=")[0]: a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--") and "=" in a}
NSTEP, NWALK = int(opt.get("steps", 6000)), int(opt.get("walkers", 32))
RUNS = ["rho", "free"] if opt.get("run", "both") == "both" else [opt["run"]]


def group_of(cad):
    return "2min" if cad < 0.002 else ("200s" if cad < 0.004 else ("10min" if cad < 0.01 else "30min"))


def build_windows():
    secs, fsecs = pickle.load(open(ROOT / "out/audit/lc_cache" / f"{TIC}.pkl", "rb"))
    rows = []   # (group, sector, epoch, t, y, e)
    for s in list(secs) + list(fsecs):
        t, f = np.asarray(s["t"], float), np.asarray(s["f"], float)
        ok = np.isfinite(t) & np.isfinite(f)
        t, f = t[ok], f[ok]
        if t.size < 50: continue
        cad = float(np.median(np.diff(t))); g = group_of(cad)
        n0 = int(math.floor((t.min() - T00) / P0)); n1 = int(math.ceil((t.max() - T00) / P0))
        for n in range(n0, n1 + 1):
            tc = T00 + n * P0; dt = t - tc
            w = np.abs(dt) < WIN
            oot = w & (np.abs(dt) > MASK)
            inn = np.abs(dt) < DUR / 2
            need = DUR / cad
            if inn.sum() < 0.5 * need or (oot & (dt < 0)).sum() < need or (oot & (dt > 0)).sum() < need:
                continue
            keep = oot.copy()
            for _ in range(3):                       # quadratic baseline with 4-sigma clipping
                c = np.polyfit(dt[keep], f[keep], 2)
                r = f / np.polyval(c, dt) - 1
                sd = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep])))
                keep = oot & (np.abs(r) < 4 * sd)
            y = f / np.polyval(c, dt) - 1
            good = w & ((np.abs(y) < 5 * sd) | (np.abs(dt) < MASK))   # never clip in-transit points
            for ti, yi in zip(t[good], y[good]):
                rows.append((g, int(s["sector"]), n, ti, yi, sd))
    return rows


def beta_factor(t, y, ep, mask_oot):
    """Red-noise factor at 1 h from out-of-transit residuals, per window."""
    ratios = []
    for n in np.unique(ep):
        m = (ep == n) & mask_oot
        if m.sum() < 30: continue
        tt, yy = t[m], y[m]
        cad = np.median(np.diff(tt)); nb = max(2, int(round((1 / 24) / cad)))
        k = (yy.size // nb) * nb
        if k < 3 * nb: continue
        b = yy[:k].reshape(-1, nb).mean(1)
        exp = yy.std() / math.sqrt(nb) * math.sqrt(b.size / max(1, b.size - 1))
        ratios.append(b.std() / exp)
    return max(1.0, float(np.median(ratios))) if ratios else 1.0


rows = build_windows()
arr = np.array([(r[3], r[4], r[5], r[1], r[2]) for r in rows], float)
grp = np.array([r[0] for r in rows])
out_csv = HERE / "windows.csv"
with open(out_csv, "w") as fh:
    fh.write("group,sector,epoch,btjd,rel_flux_ppm,err_ppm\n")
    for g, (t, y, e, s, n) in zip(grp, arr):
        fh.write(f"{g},{int(s)},{int(n)},{t:.6f},{y * 1e6:.1f},{e * 1e6:.1f}\n")
GROUPS = {}
for g in np.unique(grp):
    m = grp == g
    t, y, e, s, n = arr[m].T
    cad = {"2min": 120, "200s": 200, "10min": 600, "30min": 1800}[g] / 86400
    beta = beta_factor(t, y, n, np.abs(((t - T00 + 0.5 * P0) % P0) - 0.5 * P0) > MASK)
    mm = np.abs(((t - T00 + 0.5 * P0) % P0) - 0.5 * P0) < MODWIN
    GROUPS[g] = dict(t=t[mm], y=y[mm], e=e[mm] * beta, cad=cad, beta=beta, ss=max(1, int(round(cad / (120 / 86400)))),
                     n_tr=len(np.unique(n)), sectors=sorted(set(int(x) for x in s)), epochs=sorted(set(int(x) for x in n)))
    print(f"{g}: {mm.sum()} points in model window, {GROUPS[g]['n_tr']} transits, sectors {GROUPS[g]['sectors']}, beta {beta:.2f}")
ALL_EP = sorted(set(int(x) for x in arr[:, 4]))
NREF = int(round(np.median(ALL_EP)))
TREF0 = T00 + NREF * P0
print(f"{len(ALL_EP)} transits total; reference epoch n={NREF} (BTJD {TREF0:.4f})")

PARAMS = {}
for g, d in GROUPS.items():
    p = batman.TransitParams(); p.t0 = TREF0; p.per = P0; p.rp = 0.02; p.a = 30.; p.inc = 89.; p.ecc = 0.; p.w = 90.
    p.limb_dark = "quadratic"; p.u = [0.3, 0.3]
    mdl = batman.TransitModel(p, d["t"], supersample_factor=d["ss"], exp_time=d["cad"]) if d["ss"] > 1 else batman.TransitModel(p, d["t"])
    PARAMS[g] = (p, mdl)


def unpack(th):
    t0, per, k, b, lrho, q1, q2 = th
    return t0, per, k, b, 10 ** lrho, q1, q2


def aR_of(rho, per):
    return (G * rho * (per * 86400) ** 2 / (3 * math.pi)) ** (1 / 3)


def models(th):
    t0, per, k, b, rho, q1, q2 = unpack(th)
    aR = aR_of(rho, per)
    if b >= aR: return None
    sq = math.sqrt(q1); u = [2 * sq * q2, sq * (1 - 2 * q2)]
    out = {}
    for g, (p, mdl) in PARAMS.items():
        p.t0, p.per, p.rp, p.a = t0, per, k, aR
        p.inc = math.degrees(math.acos(b / aR)); p.u = u
        out[g] = mdl.light_curve(p) - 1
    return out


def rho_prior_logpdf(lrho):
    # rho = M / R^3 * 1.41 g/cc; propagate with a lognormal approximation
    mu = math.log10(M_STAR[0] / R_STAR[0] ** 3 * 1.408)
    sig = math.sqrt((M_STAR[1] / M_STAR[0]) ** 2 + (3 * R_STAR[1] / R_STAR[0]) ** 2) / math.log(10)
    return -0.5 * ((lrho - mu) / sig) ** 2


def logp(th, run):
    t0, per, k, b, lrho, q1, q2 = th
    if not (0.005 < k < 0.5 and 0 <= b < 1 + k and 0 < q1 < 1 and 0 < q2 < 1 and -1.5 < lrho < 1.5): return -np.inf
    if abs(t0 - TREF0) > 0.1 or abs(per - P0) > 0.01: return -np.inf
    sq = math.sqrt(q1); u1, u2 = 2 * sq * q2, sq * (1 - 2 * q2)
    lp = -0.5 * (((u1 - U_PRIOR[0][0]) / U_PRIOR[0][1]) ** 2 + ((u2 - U_PRIOR[1][0]) / U_PRIOR[1][1]) ** 2)
    if run == "rho": lp += rho_prior_logpdf(lrho)
    mo = models(th)
    if mo is None: return -np.inf
    return lp - 0.5 * sum(float(np.sum(((d["y"] - mo[g]) / d["e"]) ** 2)) for g, d in GROUPS.items())


def chi2_null():
    return sum(float(np.sum((d["y"] / d["e"]) ** 2)) for d in GROUPS.values())


def t14_t23(per, aR, b, k):
    inc = math.acos(b / aR)
    def tt(x):
        v = x ** 2 - b ** 2
        if v <= 0: return 0.0
        return per / math.pi * math.asin(min(1.0, math.sqrt(v) / (aR * math.sin(inc)))) * 24
    return tt(1 + k), tt(1 - k)


def q(x, p=(16, 50, 84)):
    return [float(v) for v in np.percentile(x, p)]


results = {}
for run in RUNS:
    rng = np.random.default_rng(42 if run == "rho" else 43)
    lr0 = math.log10(M_STAR[0] / R_STAR[0] ** 3 * 1.408)
    # starting points: spread across the (b, rho) degeneracy so the walkers can find both the central and grazing modes
    p0 = []
    while len(p0) < NWALK:
        th = [TREF0 + rng.normal(0, 0.002), P0 + rng.normal(0, 2e-6), rng.uniform(0.02, 0.05), rng.uniform(0.5, 1.02),
              lr0 + rng.normal(0, 0.2), rng.uniform(0.2, 0.5), rng.uniform(0.2, 0.45)]
        if np.isfinite(logp(th, run)): p0.append(th)
    sampler = emcee.EnsembleSampler(NWALK, 7, logp, args=(run,))
    t_start = time.time()
    sampler.run_mcmc(np.array(p0), NSTEP, progress=False)
    burn = NSTEP // 3
    ch = sampler.get_chain(discard=burn, flat=True, thin=5)
    lpch = sampler.get_log_prob(discard=burn, flat=True, thin=5)
    try: tau = sampler.get_autocorr_time(discard=burn, quiet=True).tolist()
    except Exception: tau = None
    np.save(HERE / f"chain_{run}.npy", ch.astype(np.float32))
    t0s, pers, ks, bs, rhos = ch[:, 0], ch[:, 1], ch[:, 2], ch[:, 3], 10 ** ch[:, 4]
    sq = np.sqrt(ch[:, 5]); u1s, u2s = 2 * sq * ch[:, 6], sq * (1 - 2 * ch[:, 6])
    aRs = np.array([aR_of(r, p_) for r, p_ in zip(rhos, pers)])
    Rs = rng.normal(R_STAR[0], R_STAR[1], ks.size)
    Rp = ks * Rs * 109.076
    tt = np.array([t14_t23(p_, a_, b_, k_) for p_, a_, b_, k_ in zip(pers, aRs, bs, ks)])
    best = ch[np.argmax(lpch)]
    mo = models(best)
    chi2_best = sum(float(np.sum(((d["y"] - mo[g]) / d["e"]) ** 2)) for g, d in GROUPS.items())
    npts = sum(d["y"].size for d in GROUPS.values())
    # depth of the best model (max fractional dimming at native cadence, no smearing)
    p = batman.TransitParams(); p.t0 = 0; p.per = best[1]; p.rp = best[2]; p.a = aR_of(10 ** best[4], best[1])
    p.inc = math.degrees(math.acos(best[3] / p.a)); p.ecc = 0; p.w = 90; p.limb_dark = "quadratic"
    sqb = math.sqrt(best[5]); p.u = [2 * sqb * best[6], sqb * (1 - 2 * best[6])]
    xx = np.linspace(-0.12, 0.12, 961)
    curve = batman.TransitModel(p, xx).light_curve(p) - 1
    # transit-time predictions for 2027 (BTJD 4406.5 to 4771.5 = 2027-01-01 to 2027-12-31 UTC approx)
    n_lo = int(math.ceil((4406.5 - np.median(t0s)) / np.median(pers))); n_hi = int(math.floor((4771.5 - np.median(t0s)) / np.median(pers)))
    pred = []
    for n in range(n_lo, n_hi + 1):
        tn = t0s + n * pers
        pred.append(dict(epoch_from_ref=n, btjd=float(np.median(tn)), bjd=float(np.median(tn) + 2457000), sigma_min=float(np.std(tn) * 1440)))
    res = dict(run=run, n_points=npts, groups={g: dict(n=int(d["y"].size), n_transits=d["n_tr"], sectors=d["sectors"], beta=d["beta"], supersample=d["ss"]) for g, d in GROUPS.items()},
               n_transits=len(ALL_EP), ref_epoch=NREF, steps=NSTEP, walkers=NWALK, burn=burn, autocorr=tau,
               acceptance=float(np.mean(sampler.acceptance_fraction)), minutes=(time.time() - t_start) / 60,
               chi2_null=chi2_null(), chi2_best=chi2_best, dchi2=chi2_null() - chi2_best,
               best=dict(zip(["t0", "P", "k", "b", "log10_rho", "q1", "q2"], [float(v) for v in best])),
               best_model_min_ppm=float(curve.min() * 1e6),
               T0_btjd=q(t0s), P_d=q(pers), k=q(ks), depth_k2_ppm=q(ks ** 2 * 1e6), b=q(bs), b_95=q(bs, (2.5, 97.5)),
               rho_gcc=q(rhos), aR=q(aRs), inc_deg=q(np.degrees(np.arccos(bs / aRs))), u1=q(u1s), u2=q(u2s),
               Rp_re=q(Rp), Rp_re_95=q(Rp, (2.5, 97.5)), T14_h=q(tt[:, 0]), T23_h=q(tt[:, 1]),
               frac_grazing=float(np.mean(bs > 1 - ks)), frac_b_gt_0p9=float(np.mean(bs > 0.9)),
               sigma_T0_min=float(np.std(t0s) * 1440), sigma_P_s=float(np.std(pers) * 86400),
               predictions_2027=pred,
               priors=dict(u=U_PRIOR, rho=("gaussian in log10 from M, R" if run == "rho" else "uniform in log10 rho"), M_star=M_STAR, R_star=R_STAR, b="uniform [0, 1+k]", ecc=0))
    results[run] = res
    json.dump(res, open(HERE / f"fit_{run}.json", "w"), indent=1)
    print(f"[{run}] {res['minutes']:.1f} min, acc {res['acceptance']:.2f}, tau {None if tau is None else [round(x) for x in tau]}")
    print(f"  T0 = {res['T0_btjd'][1]:.5f} +{res['T0_btjd'][2]-res['T0_btjd'][1]:.5f} -{res['T0_btjd'][1]-res['T0_btjd'][0]:.5f}  P = {res['P_d'][1]:.6f} +- {np.std(pers):.6f}")
    print(f"  k = {res['k']}, b = {res['b']} (95% {res['b_95']}), rho = {res['rho_gcc']}, aR = {res['aR']}")
    print(f"  Rp = {res['Rp_re']} Re (95% {res['Rp_re_95']}), T14 = {res['T14_h']} h, T23 = {res['T23_h']} h, grazing frac {res['frac_grazing']:.2f}")
    print(f"  dchi2 vs no transit {res['dchi2']:.1f}; best chi2 {chi2_best:.1f} / {npts}; 2027 sigma ~ {pred[0]['sigma_min']:.1f}-{pred[-1]['sigma_min']:.1f} min")
