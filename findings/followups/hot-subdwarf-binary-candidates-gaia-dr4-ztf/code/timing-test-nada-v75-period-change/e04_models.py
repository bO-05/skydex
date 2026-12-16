"""O-C models and the frozen detection rule (etv/PREREGISTRATION_ETV.md).

Usage: uv run python -I etv/scripts/e04_models.py [timing prefix] [out csv] [plot dir or -]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402

prefix = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "etv/results/timing")
dst = sys.argv[2] if len(sys.argv) > 2 else str(ROOT / "etv/results/oc_models.csv")
pdir = sys.argv[3] if len(sys.argv) > 3 else str(ROOT / "etv/results/plots")
ep = pd.read_csv(prefix + "_epochs.csv", dtype={"source_id": "int64"})
per = pd.read_csv(prefix + "_periods.csv", dtype={"source_id": "int64"}).set_index("source_id")
sample = pd.read_csv(ROOT / "etv/sample.csv", dtype={"source_id": "int64"}).set_index("source_id")
if pdir != "-":
    Path(pdir).mkdir(parents=True, exist_ok=True)


def wfit(A, y, w):
    cov = np.linalg.pinv((A * w[:, None]).T @ A)
    c = cov @ (A * w[:, None]).T @ y
    return c, cov, float(np.sum(w * (y - A @ c) ** 2))


def design(d, order):
    D = pd.get_dummies(d.survey).to_numpy(float)
    tau = (d.t_mid.to_numpy() - d.t_mid.mean()) / 365.25      # years
    cols = [D, tau[:, None]]
    if order >= 2:
        cols.append((tau**2)[:, None])
    return np.hstack(cols), tau


def quad(d):
    """Return c (cycles/yr^2), sigma_c, chi0, chi1, dof1, F p-value, error scale."""
    y, w = d.oc_cycles.to_numpy(), 1 / d.err_cycles.to_numpy() ** 2
    A0, _ = design(d, 1); A1, _ = design(d, 2)
    _, _, chi0 = wfit(A0, y, w)
    c1, cov1, chi1 = wfit(A1, y, w)
    dof1 = len(d) - np.linalg.matrix_rank(A1)
    if dof1 < 1:
        return None
    scale = max(1.0, np.sqrt(chi1 / dof1))
    F = (chi0 - chi1) / (chi1 / dof1) if chi1 > 0 else np.inf
    p = float(stats.f.sf(F, 1, dof1))
    return float(c1[-1]), float(np.sqrt(cov1[-1, -1]) * scale), chi0, chi1, dof1, p, scale


rng = np.random.default_rng(20261214)
rows = []
for sid, d in ep[ep.kept].groupby("source_id"):
    d = d.sort_values("t_mid").reset_index(drop=True)
    name = d.Name.iloc[0]
    span = (d.t_mid.max() - d.t_mid.min()) / 365.25
    row = dict(source_id=sid, Name=name, group=sample.group.get(sid, "?"), period_d=per.period_final[sid], n_epochs=len(d), span_yr=round(span, 2),
               surveys=",".join(f"{k}:{v}" for k, v in d.survey.value_counts().items()))
    if len(d) < 6 or span < 5:
        row["analysed"] = False; rows.append(row); continue
    q = quad(d)
    if q is None:
        row["analysed"] = False; rows.append(row); continue
    c, sc, chi0, chi1, dof1, p, scale = q
    P = per.period_final[sid]
    row.update(analysed=True, quad_cyc_yr2=c, quad_err=sc, quad_sigma=abs(c) / sc, chi2_lin=chi0, chi2_quad=chi1, dof_quad=dof1, err_scale=scale, F_p=p,
               Pdot=2 * c * P**2 / 365.25**2, Pdot_err=2 * sc * P**2 / 365.25**2,           # dimensionless (d/d): c in cycles/yr^2 -> /day^2
               oc_rms_min=float(np.sqrt(np.mean((d.oc_cycles - np.average(d.oc_cycles, weights=1 / d.err_cycles**2)) ** 2)) * P * 1440),
               med_err_min=float(np.median(d.err_cycles) * P * 1440))
    # shuffle test: permute (oc, err) among epochs within each survey
    obs = chi0 - chi1
    nge = 0
    for _ in range(2000):
        dd = d.copy()
        for sv, idx in d.groupby("survey").groups.items():
            perm = rng.permutation(list(idx))
            dd.loc[list(idx), ["oc_cycles", "err_cycles"]] = d.loc[perm, ["oc_cycles", "err_cycles"]].to_numpy()
        qq = quad(dd)
        if qq is not None and (qq[2] - qq[3]) >= obs:
            nge += 1
    row["shuffle_p"] = (nge + 1) / 2001
    # longest-baseline survey alone
    base = d.groupby("survey").t_mid.agg(lambda x: x.max() - x.min())
    sv = base.idxmax(); ds = d[d.survey == sv]
    row["longest_survey"] = sv; row["longest_n"] = len(ds)
    if len(ds) >= 5:
        qs = quad(ds)
        if qs is not None:
            row["quad_longest"] = qs[0]; row["quad_longest_err"] = qs[1]
    # even / odd rank split
    for lab, sub in (("even", d.iloc[::2]), ("odd", d.iloc[1::2])):
        qs = quad(sub) if len(sub) >= 5 else None
        row[f"quad_{lab}"] = qs[0] if qs is not None else np.nan
    same_sign = lambda a, b: np.isfinite(a) and np.isfinite(b) and np.sign(a) == np.sign(b)  # noqa: E731
    row["detect_period_change"] = bool(p < 1e-3 and abs(c) / sc >= 4 and row["shuffle_p"] < 0.01
                                       and (("quad_longest" not in row) or same_sign(row["quad_longest"], c)))
    row["split_same_sign"] = bool(same_sign(row["quad_even"], c) and same_sign(row["quad_odd"], c))
    # cyclic (exploratory)
    if len(d) >= 12:
        y, w = d.oc_cycles.to_numpy(), 1 / d.err_cycles.to_numpy() ** 2
        A1, tau = design(d, 2)
        best = (np.inf, None)
        for Pc in np.arange(1.0, 12.01, 0.05):
            A2 = np.hstack([A1, np.cos(2 * np.pi * tau / Pc)[:, None], np.sin(2 * np.pi * tau / Pc)[:, None]])
            cc, _, chi2 = wfit(A2, y, w)
            if chi2 < best[0]:
                best = (chi2, Pc, float(np.hypot(cc[-1], cc[-2])))
        dof2 = len(d) - np.linalg.matrix_rank(A1) - 3
        if dof2 >= 1:
            F = ((chi1 - best[0]) / 3) / (best[0] / dof2)
            row.update(cyc_period_yr=best[1], cyc_semi_amp_min=best[2] * P * 1440, cyc_chi2=best[0], cyc_F_p=float(stats.f.sf(F, 3, dof2)))
    rows.append(row)
    if pdir != "-":
        fig, ax = plt.subplots(figsize=(7, 3.2))
        A1, tau = design(d, 2); y, w = d.oc_cycles.to_numpy(), 1 / d.err_cycles.to_numpy() ** 2
        c1, _, _ = wfit(A1, y, w)
        ns = d.survey.nunique()
        off = pd.get_dummies(d.survey).to_numpy(float) @ c1[:ns]
        yr = 2019.0 + (d.t_mid - 1484.5) / 365.25
        for sv, col in (("gaia_g", "#1d4ed8"), ("tess", "#b91c1c"), ("ztf_g", "#15803d"), ("ztf_r", "#b45309")):
            k = (d.survey == sv).to_numpy()
            if k.any():
                ax.errorbar(yr[k], (y[k] - off[k]) * P * 1440, d.err_cycles[k] * scale * P * 1440, fmt="o", ms=4, color=col, label=sv)
        tt = np.linspace(tau.min(), tau.max(), 200)
        ax.plot(2019.0 + (tt * 365.25 + d.t_mid.mean() - 1484.5) / 365.25, (c1[ns] * tt + c1[ns + 1] * tt**2) * P * 1440, "k-", lw=0.8)
        ax.axhline(0, color="gray", lw=0.5)
        ax.set_xlabel("year"); ax.set_ylabel("O-C (min), survey offsets removed")
        ax.set_title(f"{name}  P={P:.6f} d  quad={c / sc:+.1f} sigma  F p={p:.1e}  shuffle p={row['shuffle_p']:.3f}", fontsize=8)
        ax.legend(fontsize=6)
        fig.tight_layout(); fig.savefig(Path(pdir) / f"{name.replace(' ', '_').replace('/', '_')}.png", dpi=90); plt.close(fig)

out = pd.DataFrame(rows)
out.to_csv(dst, index=False)
an = out[out.analysed == True]  # noqa: E712
print("systems with kept epochs:", len(out), "| analysed:", len(an), "| period-change detections:", int(an.detect_period_change.sum()))
pd.set_option("display.width", 250)
cols = ["Name", "group", "period_d", "n_epochs", "span_yr", "med_err_min", "oc_rms_min", "quad_sigma", "F_p", "shuffle_p", "Pdot", "detect_period_change", "split_same_sign"]
print(an.sort_values("F_p")[cols].head(25).to_string(index=False))
