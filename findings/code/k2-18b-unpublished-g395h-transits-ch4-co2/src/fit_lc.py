"""Least-squares transit fitter for white and spectroscopic light curves.

Model: batman quadratic-LD transit x polynomial-in-time baseline (FROZEN.md).
White fit: free t0, rp, a/R*, inc, c0..; LD fixed (ExoTiC-LD) or free.
Channel fit: t0, a/R*, inc fixed from white; free rp, c0..; LD fixed per channel or u1 free.
Errors: per-channel white-noise sigma from residuals, inflated by the time-averaging beta.

Usage:
  python src/fit_lc.py <lc file (Eureka LCData .h5 or tool-2 lc.npz)> <planet> <out.csv>
        [--baseline 1|2] [--trim_min 15] [--ld fixed|u1free] [--ldfile ld.csv]
"""
import argparse, json, os, sys
import numpy as np
import batman
from scipy.optimize import least_squares

PLANETS = {  # period (d), starting guesses; P fixed
    "wasp39b": dict(P=4.0552941, t0=None, rp=0.145, a=11.4, inc=87.8),
    "k218b": dict(P=32.940045, t0=None, rp=0.0539, a=81.3, inc=89.58),
}


def read_lc(path):
    if path.endswith(".npz"):
        d = np.load(path)
        return dict(time=d["time"], flux=d["flux"], err=d["err"], wlo=d["wave_lo"],
                    whi=d["wave_hi"], white=d["white"])
    import xarray as xr
    ds = xr.open_dataset(path)
    flux = np.asarray(ds["data"]); err = np.asarray(ds["err"])
    if "mask" in ds:
        m = np.asarray(ds["mask"]).astype(bool)
        flux = np.where(m, np.nan, flux)
    wlo = np.asarray(ds["wave_low"]); whi = np.asarray(ds["wave_hi"])
    time = np.asarray(ds["time"])
    white = np.asarray(ds["flux_white"]) if "flux_white" in ds else np.nanmean(flux, 0)
    norm = np.nanmedian(flux, axis=1, keepdims=True)
    return dict(time=time, flux=flux / norm, err=err / norm, wlo=wlo, whi=whi,
                white=white / np.nanmedian(white))


def transit(t, t0, rp, a, inc, u, P):
    p = batman.TransitParams()
    p.t0, p.per, p.rp, p.a, p.inc, p.ecc, p.w = t0, P, rp, a, inc, 0.0, 90.0
    p.limb_dark, p.u = "quadratic", list(u)
    return batman.TransitModel(p, t).light_curve(p)


STEP_T = None  # time of a detected flux step (e.g. mirror tilt event); None = no step term


def baseline(t, c):
    """c = [c0, c1, (c2)] polynomial in (t - mean), plus a trailing step amplitude if STEP_T is set."""
    x = t - t.mean()
    if STEP_T is None:
        return np.polyval(c[::-1], x)
    return np.polyval(c[:-1][::-1], x) * (1 + c[-1] * (t >= STEP_T))


def nbase(nb):
    return nb + (1 if STEP_T is not None else 0)


def find_step(t, res, win=10, thresh=5.0):
    """Largest jump in white-light residuals: median of next `win` minus previous `win` points.
    Returns (time, significance); a step is used only if significance > thresh (FROZEN change 1)."""
    sig = 1.4826 * np.nanmedian(np.abs(res - np.nanmedian(res)))
    se = sig * 1.2533 * np.sqrt(2.0 / win)
    best, bi = 0.0, None
    for i in range(win, len(res) - win):
        d = np.nanmedian(res[i:i + win]) - np.nanmedian(res[i - win:i])
        if abs(d) / se > best:
            best, bi = abs(d) / se, i
    return (0.5 * (t[bi - 1] + t[bi]) if bi is not None else None), best


def beta_factor(res, maxbin=None):
    n = len(res); s1 = np.std(res)
    betas = []
    for m in range(5, max(6, (maxbin or n // 10))):
        nb = n // m
        if nb < 5:
            break
        b = res[: nb * m].reshape(nb, m).mean(1)
        expect = s1 / np.sqrt(m) * np.sqrt(nb / (nb - 1))
        betas.append(np.std(b) / expect)
    return max(1.0, float(np.median(betas))) if betas else 1.0


def fit_white(t, f, P, guess, u, nb, ldfree):
    t0g = guess["t0"] if guess["t0"] is not None else t[np.argmin(np.convolve(f, np.ones(51) / 51, "same")[30:-30]) + 30]
    x0 = [t0g, guess["rp"], guess["a"], guess["inc"]] + (list(u) if ldfree else []) + [1.0] + [0.0] * nbase(nb)

    def model(x):
        uu = x[4:6] if ldfree else u
        c = x[6:] if ldfree else x[4:]
        return transit(t, x[0], x[1], x[2], x[3], uu, P) * baseline(t, c)
    lb = [t0g - 0.1, 0.01, 2, 80] + ([-1, -1] if ldfree else []) + [0.5] + [-np.inf] * nbase(nb)
    ub = [t0g + 0.1, 0.5, 200, 90] + ([2, 2] if ldfree else []) + [1.5] + [np.inf] * nbase(nb)
    good = np.isfinite(f)
    r = least_squares(lambda x: (model(x) - f)[good], x0, bounds=(lb, ub), x_scale="jac")
    for _ in range(2):  # 5-sigma clip and refit
        res = model(r.x) - f
        good &= np.abs(res) < 5 * np.nanstd(res[good])
        r = least_squares(lambda x: (model(x) - f)[good], r.x, bounds=(lb, ub), x_scale="jac")
    res = (model(r.x) - f)[good]
    return r.x, res, good


def fit_channel(t, f, P, t0, a, inc, u, nb, u1free, rp0):
    x0 = [rp0] + ([u[0]] if u1free else []) + [1.0] + [0.0] * nbase(nb)
    def model(x):
        uu = (x[1], u[1]) if u1free else u
        c = x[2:] if u1free else x[1:]
        return transit(t, t0, x[0], a, inc, uu, P) * baseline(t, c)
    good = np.isfinite(f)
    if good.sum() < 50:
        return None
    r = least_squares(lambda x: (model(x) - f)[good], x0, x_scale="jac")
    for _ in range(2):
        res = model(r.x) - f
        good &= np.abs(res) < 5 * np.nanstd(res[good])
        r = least_squares(lambda x: (model(x) - f)[good], r.x, x_scale="jac")
    res = (model(r.x) - f)[good]
    sig = np.std(res)
    J = r.jac
    cov = np.linalg.pinv(J.T @ J) * sig ** 2
    b = beta_factor(res)
    rp, erp = r.x[0], np.sqrt(cov[0, 0]) * b
    return dict(rp=rp, erp=erp, depth=rp ** 2, edepth=2 * rp * erp, beta=b, sig=sig, n=int(good.sum()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lc"); ap.add_argument("planet"); ap.add_argument("out")
    ap.add_argument("--baseline", type=int, default=1)
    ap.add_argument("--trim_min", type=float, default=15)
    ap.add_argument("--ld", default="fixed", choices=["fixed", "u1free"])
    ap.add_argument("--ldfile", default=None, help="csv: wave_lo,wave_hi,u1,u2 (+ white row wave_lo=-1)")
    ap.add_argument("--step", default="auto", choices=["auto", "off"])
    ap.add_argument("--inject", default=None, help="csv wave_lo,wave_hi,ddepth_ppm added to raw LCs")
    a = ap.parse_args()
    pl = PLANETS[a.planet]; P = pl["P"]
    d = read_lc(a.lc)
    t = np.asarray(d["time"], float)
    keep = t > t.min() + a.trim_min / 1440.0
    t = t[keep]; flux = d["flux"][:, keep]; white = d["white"][keep]
    if a.ldfile:
        ld = np.genfromtxt(a.ldfile, delimiter=",", names=True)
        uw = (float(ld["u1"][ld["wave_lo"] < 0][0]), float(ld["u2"][ld["wave_lo"] < 0][0]))
    else:
        ld = None; uw = (0.1, 0.2)
    ldfree_white = a.ld == "u1free" or ld is None
    global STEP_T
    xw, resw, goodw = fit_white(t, white, P, pl, uw, a.baseline, ldfree_white)
    tstep, zstep = find_step(t[goodw], resw)
    if a.step == "auto" and zstep > 5.0:
        STEP_T = tstep
        xw, resw, goodw = fit_white(t, white, P, pl, uw, a.baseline, ldfree_white)
    print(f"step search: max jump {zstep:.1f} sigma at t={tstep}; step term {'ON' if STEP_T else 'off'}")
    t0, rpw, aa, inc = xw[:4]
    if ldfree_white:
        uw = tuple(xw[4:6])
    wres = dict(t0=t0, rp=rpw, a=aa, inc=inc, u=list(uw), sig_ppm=float(np.std(resw) * 1e6),
                beta=beta_factor(resw), step_t=STEP_T if STEP_T else -1, step_z=zstep)
    inj = None
    if a.inject:
        inj = np.genfromtxt(a.inject, delimiter=",", names=True)
    rows = []
    for i in range(flux.shape[0]):
        wlo, whi = float(d["wlo"][i]), float(d["whi"][i])
        u = uw
        if ld is not None:
            m = np.isclose(ld["wave_lo"], wlo, atol=1e-3)
            if m.any():
                u = (float(ld["u1"][m][0]), float(ld["u2"][m][0]))
        f = flux[i].copy()
        if inj is not None:  # inject a depth change into the RAW light curve before fitting
            m = np.isclose(inj["wave_lo"], wlo, atol=1e-3)
            if m.any() and inj["ddepth_ppm"][m][0] != 0:
                dd = inj["ddepth_ppm"][m][0] * 1e-6
                rp_new = np.sqrt(rpw ** 2 + dd)
                f = f * transit(t, t0, rp_new, aa, inc, u, P) / transit(t, t0, rpw, aa, inc, u, P)
        r = fit_channel(t, f, P, t0, aa, inc, u, a.baseline, a.ld == "u1free", rpw)
        if r is None:
            continue
        rows.append([wlo, whi, r["depth"] * 1e6, r["edepth"] * 1e6, r["beta"], r["sig"] * 1e6, r["n"]])
    rows = np.array(rows)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    np.savetxt(a.out, rows, delimiter=",", fmt="%.6g",
               header="wave_lo,wave_hi,depth_ppm,err_ppm,beta,sig_ppm,n", comments="")
    with open(a.out.replace(".csv", "_white.json"), "w") as fh:
        json.dump({k: (float(v) if np.isscalar(v) else [float(x) for x in v]) for k, v in wres.items()}, fh, indent=1)
    print("white:", {k: (round(float(v), 5) if np.isscalar(v) else v) for k, v in wres.items()})
    print("channels:", len(rows), "median err ppm:", round(float(np.median(rows[:, 3])), 1))


if __name__ == "__main__":
    main()
