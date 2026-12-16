"""Per-survey consistency of period-change detections: quadratic term fitted to each survey and band alone.
Usage: uv run --project ../pn-binaries python -I etv/scripts/e10_persurvey.py
"""
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[2]
m = pd.read_csv(ROOT / "etv/results/oc_models.csv", dtype={"source_id": "int64"})
e = pd.read_csv(ROOT / "etv/results/timing_epochs.csv", dtype={"source_id": "int64"})
rows = []
for r in m[m.detect_period_change == True].itertuples():  # noqa: E712
    d = e[(e.source_id == r.source_id) & e.kept].sort_values("t_mid")
    P = r.period_d
    out = dict(source_id=r.source_id, Name=r.Name, period_d=P, joint_min_yr2=r.quad_cyc_yr2 * P * 1440, joint_err=r.quad_err * P * 1440)
    for sv, x in d.groupby("survey"):
        if len(x) < 4:
            continue
        tau = (x.t_mid.to_numpy() - d.t_mid.mean()) / 365.25; y = x.oc_cycles.to_numpy() * P * 1440; w = 1 / (x.err_cycles.to_numpy() * P * 1440) ** 2
        A = np.c_[np.ones_like(tau), tau, tau**2]; cov = np.linalg.pinv((A * w[:, None]).T @ A); c = cov @ (A * w[:, None]).T @ y
        chi = np.sum(w * (y - A @ c) ** 2); sc = max(1.0, np.sqrt(chi / max(1, len(x) - 3)))
        out[f"{sv}_quad"] = c[2]; out[f"{sv}_err"] = np.sqrt(cov[2, 2]) * sc; out[f"{sv}_n"] = len(x)
    yr = 2019 + (d.t_mid - 1484.5) / 365.25
    out["years"] = f"{yr.min():.1f}-{yr.max():.1f}"
    rows.append(out)
o = pd.DataFrame(rows); o.to_csv(ROOT / "etv/results/persurvey.csv", index=False)
for r in o.to_dict("records"):
    parts = [f"{k[:-5]}: {r[k]:+.3f} +/- {r[k[:-5] + '_err']:.3f} (n={int(r[k[:-5] + '_n'])})" for k in r if k.endswith("_quad") and pd.notna(r[k])]
    print(f"{r['Name']} P={r['period_d']:.4f} d | joint {r['joint_min_yr2']:+.3f} +/- {r['joint_err']:.3f} min/yr^2 | " + "; ".join(parts))
