"""Robustness check (added after the run; not part of the frozen rule): re-time one system on its full
orbital period with a 4-harmonic template, per survey, and fit the quadratic term per survey and jointly.

Usage: uv run python -I etv/scripts/e06_orbital_recheck.py <Name> <orbital frequency cycles/day> [nharm]
"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "etv/scripts")); sys.path.insert(0, str(ROOT / "scripts"))
import numpy as np, pandas as pd
from scipy import stats
import e03_timing as T

name, f, K = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 4
s = pd.read_csv(ROOT / "etv/sample.csv", dtype={"source_id": "int64"})
r = s[s.Name == name].iloc[0]
series = T.load_series(int(r.source_id), 1 / f)

def tmpl(t, y, e):
    w = np.ones_like(t) if e is None else 1 / e**2
    cols = [np.ones_like(t)]
    for k in range(1, K + 1):
        cols += [np.cos(2 * np.pi * k * f * t), np.sin(2 * np.pi * k * f * t)]
    A = np.c_[tuple(cols)]
    c, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], y * np.sqrt(w), rcond=None)
    return c[1:]

def tv(c, t, d):
    out = np.zeros_like(t)
    for k in range(1, K + 1):
        ph = 2 * np.pi * k * (f * t + d)
        out += c[2 * k - 2] * np.cos(ph) + c[2 * k - 1] * np.sin(ph)
    return out

G = np.arange(-0.12, 0.12001, 0.00025)
rows = []
for sb, ser in series.items():
    c = tmpl(ser[0], ser[1], ser[2])
    for lab, tc, yc, ec in T.chunks(sb, ser):
        w = 1 / ec**2; chi = []
        for d in G:
            Tm = tv(c, tc, d); A = np.c_[np.ones_like(tc), Tm]
            cc, *_ = np.linalg.lstsq(A * np.sqrt(w)[:, None], yc * np.sqrt(w), rcond=None)
            chi.append(np.sum(w * (yc - A @ cc) ** 2))
        chi = np.array(chi); i = int(np.argmin(chi))
        if i in (0, len(G) - 1):
            continue
        red = chi[i] / max(1, len(tc) - 3); ins = G[chi <= chi[i] + red]
        rows.append(dict(survey=sb, epoch=lab, year=2019 + (np.mean(tc) - 1484.5) / 365.25, n=len(tc), oc_min=-G[i] / f * 1440, err_min=max((ins.max() - ins.min()) / 2, 0.000125) / f * 1440))
d = pd.DataFrame(rows).sort_values("year")
d = d[d.err_min < 0.03 / f * 1440]
pd.set_option("display.width", 200)
print(d.round(2).to_string(index=False))

def quad(dd):
    D = pd.get_dummies(dd.survey).to_numpy(float); tau = (dd.year - dd.year.mean()).to_numpy()
    y, w = dd.oc_min.to_numpy(), 1 / dd.err_min.to_numpy() ** 2
    out = {}
    for order in (1, 2):
        A = np.hstack([D, tau[:, None]] + ([(tau**2)[:, None]] if order == 2 else []))
        cov = np.linalg.pinv((A * w[:, None]).T @ A); c = cov @ (A * w[:, None]).T @ y
        out[order] = (c, cov, float(np.sum(w * (y - A @ c) ** 2)), len(dd) - np.linalg.matrix_rank(A))
    c, cov, chi1, dof = out[2]; chi0 = out[1][2]
    sc = max(1.0, np.sqrt(chi1 / max(dof, 1)))
    F = (chi0 - chi1) / (chi1 / max(dof, 1))
    return c[-1], np.sqrt(cov[-1, -1]) * sc, stats.f.sf(F, 1, max(dof, 1)), sc
import json
fits = {}
d.to_csv(ROOT / f"etv/results/recheck_{name.replace(' ', '_')}_epochs.csv", index=False)
for lab, dd in [("all surveys", d)] + [(sv, d[d.survey == sv]) for sv in d.survey.unique() if (d.survey == sv).sum() >= 4]:
    c, e, p, sc = quad(dd)
    P = 1 / f
    pdot = 2 * (c / 1440 / 365.25**2) * P          # O-C = Pdot t^2 / (2 P)  ->  Pdot = 2 c P, c in d/d^2
    fits[lab] = dict(n=int(len(dd)), quad_min_yr2=float(c), quad_err=float(e), F_p=float(p), err_scale=float(sc), pdot_orbital=float(pdot), pdot_err=float(2 * (e / 1440 / 365.25**2) * P))
    print(f"{lab:12s} n={len(dd):2d} quad = {c:+.3f} +/- {e:.3f} min/yr^2 ({c / e:+.1f} sigma, F p={p:.1e}, err scale {sc:.1f})  ->  Pdot(orbital) = {pdot:+.2e}")
(ROOT / f"etv/results/recheck_{name.replace(' ', '_')}.json").write_text(json.dumps(dict(name=name, orbital_period_d=1 / f, nharm=K, fits=fits), indent=1))
