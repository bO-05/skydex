"""CO2 / CO injection-recovery (FROZEN.md 'Injection-recovery').

Background atmosphere = best fit of a retrieval json (benchmark visits only), with the injected
species removed (log VMR -12). For each log VMR v, the per-channel signal dD = model(v) - model(none).

Mode 'lc': write inject csvs per detector, refit the RAW light curves of the given visits with
           fit_lc.py --inject, combine, and compute the band index (pipeline pass-through test).
Mode 'mc': spectrum-level Monte Carlo: synthetic = background + dD + noise, noise per channel
           = observed error x empirical inflation (null std / formal index error); report the
           fraction of trials with z_emp >= 3 for each v.

Usage: python src/inject.py <bg_retrieval.json> <species CO2|CO> <mode lc|mc> <visit tags...>
"""
import contextlib, io, json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from band_index import BANDS, index

GRID = {"CO2": [-4, -3.5, -3, -2.5, -2], "CO": [-4, -3, -2]}
PY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".venv/bin/python")


def model_signal(bgjson, sp, v, wlo, whi):
    from forward import Model, K218
    bg = json.load(open(bgjson))["best"]
    species = json.load(open(bgjson))["species"]
    with contextlib.redirect_stdout(io.StringIO()):
        m = Model(species=species, npress=60)
    base = {s: bg[f"log_{s}"] for s in species}
    kw = dict(T=bg["T"], logpc=bg["logPc"], rp_ref=bg["fR"] * K218["Rp"])
    b0 = dict(base, **{sp: -12}); b1 = dict(base, **{sp: v})
    wl, d0 = m.spectrum(b0, **kw); _, d1 = m.spectrum(b1, **kw)
    return Model.bin(wl, d0, wlo, whi), Model.bin(wl, d1 - d0, wlo, whi)


def lc_mode(bgjson, sp, tags):
    for v in GRID[sp]:
        for det in ["nrs1", "nrs2"]:
            s = np.genfromtxt(f"spectra/{tags[0]}_{det}_eureka.csv", delimiter=",", names=True)
            _, dd = model_signal(bgjson, sp, v, s["wave_lo"], s["wave_hi"])
            f = f"inject/{sp}_{v}_{det}.csv"
            os.makedirs("inject", exist_ok=True)
            np.savetxt(f, np.c_[s["wave_lo"], s["wave_hi"], dd], delimiter=",", header="wave_lo,wave_hi,ddepth_ppm", comments="", fmt="%.6g")
            for t in tags:
                lc = subprocess.check_output(f"ls runs/jw02372-{t}/{det}/frozen/Stage4/*/*/*LCData.h5", shell=True, text=True).split()[0]
                subprocess.run([PY, "src/fit_lc.py", lc, "k218b", f"spectra/inj_{sp}{v}_{t}_{det}_eureka.csv",
                                "--ldfile", f"ld/k218_{det}.csv", "--inject", f], check=True, capture_output=True)
        name = f"inj{sp}{v}"
        for t in tags:
            for det in ["nrs1", "nrs2"]:
                os.replace(f"spectra/inj_{sp}{v}_{t}_{det}_eureka.csv", f"spectra/{name}{t}_{det}_eureka.csv")
        subprocess.run([PY, "src/combine.py", f"{name}_{'-'.join(tags)}", "eureka"] + [f"{name}{t}" for t in tags], check=True, capture_output=True)
        c = np.genfromtxt(f"spectra/combined_{name}_{'-'.join(tags)}_eureka.csv", delimiter=",", names=True)
        wc = 0.5 * (c["wave_lo"] + c["wave_hi"])
        val, err = index(wc, c["depth_ppm"], c["err_ppm"], *BANDS[sp])
        print(f"LC injection {sp} logVMR {v}: combined band index {val:+.0f} +- {err:.0f} ppm")


def mc_mode(bgjson, sp, tags, nulljson, ntrial=500, seed=1):
    rng = np.random.default_rng(seed)
    c = np.genfromtxt(f"spectra/combined_{'-'.join(tags)}_eureka.csv", delimiter=",", names=True)
    wc = 0.5 * (c["wave_lo"] + c["wave_hi"])
    _, ferr = index(wc, c["depth_ppm"], c["err_ppm"], *BANDS[sp])
    nstd = json.load(open(nulljson))[sp]["std"]
    infl = max(1.0, nstd / ferr)
    for v in GRID[sp]:
        b0, dd = model_signal(bgjson, sp, v, c["wave_lo"], c["wave_hi"])
        z = []
        for _ in range(ntrial):
            syn = b0 + dd + rng.normal(0, c["err_ppm"] * infl)
            val, _ = index(wc, syn, c["err_ppm"], *BANDS[sp])
            b00, _e = index(wc, b0, c["err_ppm"], *BANDS[sp])
            z.append((val - b00) / nstd)
        z = np.array(z)
        print(f"MC {sp} logVMR {v}: median z_emp {np.median(z):.2f}, frac>=3: {np.mean(z >= 3):.3f} (inflation {infl:.2f})")


if __name__ == "__main__":
    bgjson, sp, mode, tags = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
    if mode == "lc":
        lc_mode(bgjson, sp, tags)
    else:
        nulljson = tags.pop(0)
        mc_mode(bgjson, sp, tags, nulljson)
