"""Split-half and independent-method checks for the candidates.

(a) Split each series at its median time; fit a sinusoid at the joint frequency in each half;
    report amplitude and phase of maximum light per half (they should agree).
(b) Phase-dispersion minimisation (Stellingwerf theta, 10 bins) scanned over the full frequency grid:
    an independent period finder that shares no code with the Lomb-Scargle path.

Usage: uv run python -I scripts/18_splithalf_pdm.py <candidates dir with *.json> data/gaia_epoch data/ztf
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import pnlib

def sinfit(t, m, e, f):
    w = 1 / e**2
    A = np.c_[np.ones_like(t), np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t)]
    cov = np.linalg.inv((A * w[:, None]).T @ A)
    c = cov @ (A * w[:, None]).T @ m
    chi = np.sum(w * (m - A @ c) ** 2) / max(1, len(t) - 3)
    amp = np.hypot(c[1], c[2]); ph = (np.arctan2(-c[2], -c[1]) / (2 * np.pi)) % 1
    aerr = np.sqrt(chi * (cov[1, 1] + cov[2, 2]) / 2)
    return amp, aerr, ph, aerr / amp / (2 * np.pi)

def pdm_best(t, m, nb=10, chunk=4000):
    freq = pnlib.freq_grid(t)[::2]
    var = np.var(m, ddof=1)
    best = (9.0, 0.0)
    thetas = np.empty(len(freq))
    for i in range(0, len(freq), chunk):
        f = freq[i:i + chunk]
        ph = (np.outer(f, t) % 1.0 * nb).astype(np.int16)          # (nf, n)
        s = np.zeros(len(f)); dof = 0
        for b in range(nb):
            k = ph == b
            n = k.sum(1)
            mm = np.where(k, m, 0.0)
            mean = mm.sum(1) / np.maximum(n, 1)
            ss = (np.where(k, (m - mean[:, None]) ** 2, 0.0)).sum(1)
            s += ss
        thetas[i:i + chunk] = s / (len(t) - nb) / var
    j = int(np.argmin(thetas))
    return freq[j], thetas[j], np.median(thetas)

for js in sorted(Path(sys.argv[1]).glob("*.json")):
    r = json.loads(js.read_text())
    sid, f = r["source_id"], r["freq"]
    print(f"=== {r['name']}  f={f:.6f}  P={1/f:.7f} d")
    sets = {"Gaia G": pnlib.load_gaia(Path(sys.argv[2]) / f"{sid}.csv", "g")}
    zf = Path(sys.argv[3]) / f"{sid}.csv"
    for b, v in (pnlib.load_ztf(zf).items() if zf.exists() else []):
        if len(v[0]) >= 50:
            sets[f"ZTF {b}"] = v
    for k, (t, m, e) in sets.items():
        tm = np.median(t)
        out = []
        for lab, sel in (("first", t <= tm), ("second", t > tm)):
            a, ae, ph, phe = sinfit(t[sel], m[sel], e[sel], f)
            out.append((a, ae, ph, phe))
            print(f"   {k:7s} {lab:6s} half: n={sel.sum():4d} semi-amp={a:.3f}+/-{ae:.3f} phase_max={ph:.3f}+/-{phe:.3f}")
        d = ((out[1][2] - out[0][2] + 0.5) % 1) - 0.5
        print(f"   {k:7s} phase difference between halves: {d:+.3f} +/- {np.hypot(out[0][3], out[1][3]):.3f}")
    t, m, e = sets["Gaia G"]
    fb, th, med = pdm_best(t, m)
    rel = fb / f
    print(f"   PDM (Gaia G): best f={fb:.5f} (ratio to LS f = {rel:.4f}), theta={th:.3f}, median theta={med:.3f}")
