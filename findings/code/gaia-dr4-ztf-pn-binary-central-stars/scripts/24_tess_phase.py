"""Phase of TESS flux maximum against the Gaia ephemeris, per sector (uses the light curves saved by 21_tess.py).
Usage: uv run python -I scripts/24_tess_phase.py data/tess results/corrections results/corrections/tess_phase_check.json
"""
import glob, json, sys
from pathlib import Path
import numpy as np
tdir, cdir, out = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
res = {}
for key, js in (("NGC_6326", "NGC6326.json"), ("Hen_2-161", "Hen2-161.json")):
    r = json.loads((cdir / js).read_text()); f = r["freq"]; T0 = r["T0_max_light_bjd"] - 2457000.0; fe = r["freq_err"]
    rows = []
    for fn in sorted(glob.glob(f"{tdir}/{key}_s*.txt")):
        t, x = np.loadtxt(fn, unpack=True)
        A = np.c_[np.ones_like(t), np.cos(2*np.pi*f*(t - T0)), np.sin(2*np.pi*f*(t - T0))]
        c, *_ = np.linalg.lstsq(A, x, rcond=None)
        amp = float(np.hypot(c[1], c[2])); ph = float(np.arctan2(c[2], c[1]) / (2*np.pi))
        sig = float(np.std(x - A @ c))
        rows.append(dict(sector=int(fn[-7:-4]), n=int(len(t)), amp_ppt=round(1e3 * amp, 2), phase_offset=round(((ph + 0.5) % 1) - 0.5, 4),
                         phase_err=round(sig / amp * np.sqrt(2 / len(t)) / (2*np.pi), 4), ephemeris_drift_1sigma=round(fe * abs(float(np.median(t)) - T0), 4)))
    res[r["name"]] = rows
Path(out).write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))
