#!/usr/bin/env python3
"""
Generate the publication-grade 4-panel summary figure for TRAPPIST-1 Gaia DR4
joint astrometry + TTV + RV outer-planet limits:
  findings/assets/trappist-1-gaia-dr4-joint-outer-planet-limits/figure.webp (<= 150 KB)
"""
from __future__ import annotations

import json
import pathlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.patches import Ellipse
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent.parent
OUT_WEBP = REPO_ROOT / "findings" / "assets" / "trappist-1-gaia-dr4-joint-outer-planet-limits" / "figure.webp"
OUT_PNG_TMP = HERE / "_tmp_figure.png"

M_STAR = 0.0898
M_JUP_TO_MEARTH = 317.8284
DAYS_PER_YR = 365.25


def fit_wls(X, y, sig):
    w = 1.0 / (sig ** 2)
    cov = np.linalg.inv((X.T * w) @ X)
    b = cov @ ((X.T * w) @ y)
    return b, y - X @ b


def main():
    summary = json.load(open(HERE / "results_summary.json"))
    t1_tr = pd.read_csv(HERE / "trappist1_gaia_dr4_transits.csv")
    lim_df = pd.read_csv(HERE / "mass_limits_grid.csv")
    per_df = pd.read_csv(HERE / "periodogram_grid.csv")
    ctrl_stats = pd.DataFrame(summary["controls_summary"]["per_star"])

    # Compute 5p and 6p residuals for Panel A
    t_yr = t1_tr["t_yr_2017_5"].values
    epoch_yr = 2017.5 + t_yr
    psi = np.deg2rad(t1_tr["psi_deg"].values)
    sp, cp = np.sin(psi), np.cos(psi)
    pf = t1_tr["parallax_factor_al"].values
    cf = t1_tr["colour_factor_al"].values
    fov = t1_tr["fov"].values
    y_raw = t1_tr["pos_al_mas"].values
    e_raw = t1_tr["err_al_mas"].values
    sjit = summary["transit_level_fit"]["mle_sigma_jit_mas"]
    sig_eff = np.sqrt(e_raw ** 2 + sjit ** 2)

    pa = summary["perspective_acceleration"]
    y_persp = y_raw - 0.5 * (t_yr ** 2) * (pa["a_persp_ra_mas_yr2"] * sp + pa["a_persp_dec_mas_yr2"] * cp)
    X5 = np.column_stack([sp, cp, pf, t_yr * sp, t_yr * cp])
    X6 = np.column_stack([sp, cp, pf, t_yr * sp, t_yr * cp, cf])
    _, r5 = fit_wls(X5, y_persp, sig_eff)
    _, r6 = fit_wls(X6, y_persp, sig_eff)

    # Typography & clean editorial styling
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.5,
        "axes.linewidth": 0.9,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 7.8,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
    })

    fig, axes = plt.subplots(2, 2, figsize=(12.2, 9.2), dpi=180)
    fig.subplots_adjust(left=0.07, right=0.935, top=0.912, bottom=0.065, wspace=0.29, hspace=0.44)

    fig.suptitle(
        "TRAPPIST-1 (Gaia DR4 2635476908753563008): Joint Astrometric, TTV & RV Outer-Planet Characterization",
        fontsize=12.5, fontweight="bold", y=0.972, color="#0f172a"
    )
    fig.text(
        0.5, 0.941,
        "80 Gaia DR4 AGIS transits (710 AL CCDs, 2014.8–2019.9) + 15 CAPSCam epochs (2011–2016) + 444 Agol+2021 TTVs + L'Heureux+2026 NIRPS RVs + 25 region-421 ultra-red M-dwarf controls",
        ha="center", fontsize=8.3, color="#475569"
    )

    # =========================================================================
    # PANEL A: Gaia DR4 AL residuals before/after ultra-red chromaticity
    # =========================================================================
    ax = axes[0, 0]
    med_eff = float(np.median(sig_eff))
    ax.axhspan(-med_eff, med_eff, color="#e2e8f0", alpha=0.55, zorder=1, label=f"±1σ eff. ({med_eff:.3f} mas)")
    ax.axhline(0.0, color="#64748b", lw=0.9, ls="--", zorder=2)

    # Show subtle shift from 5p -> 6p (chromaticity correction)
    for x0, y5, y6 in zip(epoch_yr, r5, r6):
        ax.plot([x0, x0], [y5, y6], color="#cbd5e1", lw=0.8, zorder=2)
    ax.scatter(epoch_yr, r5, s=13, facecolors="none", edgecolors="#94a3b8", lw=0.7, alpha=0.75,
               zorder=3, label="5-param (no colour)")

    m0 = fov == 0
    m1 = fov == 1
    ax.errorbar(epoch_yr[m0], r6[m0], yerr=sig_eff[m0], fmt="o", ms=4.2, color="#0284c7",
                ecolor="#7dd3fc", elinewidth=0.9, capsize=0, zorder=4, label=f"6p FoV 0 (N={m0.sum()})")
    ax.errorbar(epoch_yr[m1], r6[m1], yerr=sig_eff[m1], fmt="s", ms=4.0, color="#ea580c",
                ecolor="#fdba74", elinewidth=0.9, capsize=0, zorder=4, label=f"6p FoV 1 (N={m1.sum()})")

    ax.set_title("A. Gaia DR4 Along-Scan Residuals & Ultra-Red Chromaticity", loc="left", color="#0f172a")
    ax.set_xlabel("Epoch (Julian Year)")
    ax.set_ylabel("AL Residual (mas)")
    ax.set_xlim(2014.55, 2020.15)
    ax.set_ylim(-0.55, 0.58)
    ax.grid(True, ls=":", lw=0.5, color="#cbd5e1")
    ax.legend(loc="upper right", ncol=2, frameon=True, facecolor="white", framealpha=0.9, edgecolor="#cbd5e1")
    ax.text(
        0.025, 0.04,
        f"6p RMS = {summary['transit_level_fit']['rms_6p_mas']:.3f} mas  |  " + r"$\sigma_{\rm jit}$" + f" = {sjit:.3f} mas\n"
        + r"$\mathtt{colour\_factor\_al}$: $\Delta\chi^2$" + f" = {summary['transit_level_fit']['dchi2_colour_formal']:.1f} (formal) / {summary['transit_level_fit']['dchi2_colour_jit']:.1f} (jit)\n"
        f"RUWE = {summary['gaia_dr4_catalog']['ruwe']:.3f}  |  BP−RP = {summary['gaia_dr4_catalog']['bp_rp']:.2f}",
        transform=ax.transAxes, fontsize=7.5, color="#1e293b",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8fafc", edgecolor="#cbd5e1", lw=0.8)
    )

    # =========================================================================
    # PANEL B: Blind Circular Periodogram vs 25 Ultra-Red Controls
    # =========================================================================
    ax = axes[0, 1]
    P_per = per_df["period_d"].values
    ax.axvspan(330, 405, color="#fef3c7", alpha=0.80, zorder=1)
    ax.text(365.25, 0.55, "1 yr\nplx", ha="center", va="bottom", fontsize=7.0, color="#b45309", fontweight="bold")

    ax.fill_between(P_per, per_df["ctrl_median_dchi2"].values, per_df["ctrl_p95_dchi2"].values,
                    color="#cbd5e1", alpha=0.45, zorder=2, label="25 controls: 50th–95th pct (per-P)")
    ax.plot(P_per, per_df["trappist1_dchi2"].values, color="#1d4ed8", lw=1.3, zorder=4, label="TRAPPIST-1 (6p + jitter)")

    # Global max thresholds across all 450 periods for 25 controls
    bp = summary["blind_periodogram"]
    ax.axhline(bp["ctrl_median_max_dchi2"], color="#475569", lw=1.0, ls="--", zorder=3,
               label=f"Controls global max median ({bp['ctrl_median_max_dchi2']:.1f})")
    ax.axhline(bp["ctrl_p95_max_dchi2"], color="#dc2626", lw=1.1, ls=":", zorder=3,
               label=f"Controls global 95% FAP ({bp['ctrl_p95_max_dchi2']:.1f})")

    # Mark TRAPPIST-1 peak
    ax.scatter([bp["trappist1_peak_period_d"]], [bp["trappist1_max_dchi2"]], color="#1d4ed8",
               s=36, zorder=5, edgecolor="white", lw=0.8)
    ax.annotate(
        f"Peak: Δχ² = {bp['trappist1_max_dchi2']:.2f}\n(P = {bp['trappist1_peak_period_d']:.1f} d)\n21/25 (84%) controls higher",
        xy=(bp["trappist1_peak_period_d"], bp["trappist1_max_dchi2"]),
        xytext=(125, 13.8), fontsize=7.6, color="#1e3a8a",
        arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=0.9),
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#eff6ff", edgecolor="#93c5fd", lw=0.8)
    )

    ax.set_xscale("log")
    ax.set_xlim(20, 5000)
    ax.set_ylim(0, 24.8)
    ax.set_title("B. Blind Circular Orbit Search vs. 25 Ultra-Red Controls", loc="left", color="#0f172a")
    ax.set_xlabel("Trial Orbital Period (days)")
    ax.set_ylabel(r"Circular Orbit $\Delta\chi^2$ (4 dof, jitter-cal.)")
    ax.grid(True, which="both", ls=":", lw=0.45, color="#cbd5e1")
    ax.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.92, edgecolor="#cbd5e1")

    # =========================================================================
    # PANEL C: HERO — Joint Outer-Planet Mass Upper Limits (M_Jup & M_Earth)
    # =========================================================================
    ax = axes[1, 0]
    P_yr = lim_df["period_yr"].values
    boss = lim_df["boss2017_capscam_mjup"].values
    nirps = lim_df["nirps2026_rv90_mjup"].values
    j3d_cop = lim_df["joint3d_cop_95_mjup"].values
    j3d_iso = lim_df["joint3d_iso_95_mjup"].values
    ttv_roe = lim_df["ttv_roemer_cop_95_mjup"].values
    joint_all = lim_df["joint_all_cop_mjup"].values

    # Shaded excluded regions
    m_boss = np.isfinite(boss)
    ax.fill_between(P_yr[m_boss], boss[m_boss], 25.0, color="#fecdd3", alpha=0.30, zorder=1)
    ax.fill_between(P_yr, joint_all, np.where(m_boss, boss, 25.0), color="#dbeafe", alpha=0.45, zorder=1)

    # Planetary mass reference lines
    for mass_mj, lbl in [(1.0, "Jupiter"), (0.2994, "Saturn"), (0.05395, "Neptune")]:
        ax.axhline(mass_mj, color="#94a3b8", lw=0.7, ls="-.", zorder=1)
        ax.text(25.0, mass_mj * 1.07, lbl, ha="right", va="bottom", fontsize=7.0, color="#64748b")

    # Curves
    ax.plot(P_yr[m_boss], boss[m_boss], color="#be123c", lw=1.6, ls="--", zorder=3, label="Boss+2017 CAPSCam (5σ)")
    ax.plot(P_yr, ttv_roe, color="#7c3aed", lw=1.1, ls=":", alpha=0.85, zorder=3, label="Agol+2021 TTV Roemer (95%)")
    m_rv = np.isfinite(nirps)
    ax.plot(P_yr[m_rv], nirps[m_rv], color="#d97706", lw=1.7, ls="-", zorder=4, label="L'Heureux+2026 NIRPS RV (90%)")
    ax.plot(P_yr, j3d_cop, color="#1d4ed8", lw=2.0, ls="-", zorder=5, label="DR4+CAPSCam+TTV 95% (coplanar)")
    ax.plot(P_yr, j3d_iso, color="#0891b2", lw=1.3, ls="-.", zorder=4, label="DR4+CAPSCam+TTV 95% (isotropic)")

    # Plot the 7 known inner planets b-h (x = P_yr, y = M_Jup)
    inner = summary["inner_7_planets_reflex"]["planets"]
    px_in = [p["P_d"] / DAYS_PER_YR for p in inner]
    py_in = [p["M_earth"] / M_JUP_TO_MEARTH for p in inner]
    ax.scatter(px_in, py_in, s=26, color="#0f766e", edgecolor="white", lw=0.6, zorder=6)
    ax.text(0.0042, 0.0085, "TRAPPIST-1 b–h\n(7 known planets)", fontsize=7.2, color="#0f766e",
            fontweight="bold", ha="left", va="bottom")

    # Highlight deepest astrometric limit
    hl = summary["headline_limits"]
    p_deep_yr = hl["deepest_3d_cop_period_d"] / DAYS_PER_YR
    m_deep = hl["deepest_3d_cop_95_mjup"]
    ax.scatter([p_deep_yr], [m_deep], s=46, color="#1d4ed8", edgecolor="white", lw=0.9, zorder=7)
    ax.annotate(
        f"Deepest 3D astrom.:\n{m_deep:.3f} " + r"$M_{\rm Jup}$" + f" ({hl['deepest_3d_cop_95_mearth']:.0f} " + r"$M_\oplus$" + ")\n@ 2.7 yr (19× vs Boss+17)",
        xy=(p_deep_yr, m_deep), xytext=(0.045, 0.019),
        fontsize=7.2, color="#1e3a8a", fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=1.0, connectionstyle="arc3,rad=0.14"),
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#eff6ff", edgecolor="#93c5fd", lw=0.8)
    )

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(0.003, 28.0)
    ax.set_ylim(0.0007, 18.0)
    ax.set_title("C. Joint Outer-Planet Mass Upper Limits (95% CL)", loc="left", color="#0f172a", pad=26)
    ax.set_xlabel("Orbital Period (yr)")
    ax.set_ylabel(r"Planet Mass ($M_{\rm Jup}$)")
    ax.grid(True, which="major", ls=":", lw=0.5, color="#cbd5e1")
    ax.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.95, edgecolor="#cbd5e1", fontsize=6.9)

    # Right y-axis in Earth masses
    ax_r = ax.twinx()
    ax_r.set_yscale("log")
    ax_r.set_ylim(0.0007 * M_JUP_TO_MEARTH, 18.0 * M_JUP_TO_MEARTH)
    ax_r.set_ylabel(r"Planet Mass ($M_\oplus$)", fontsize=9.0, color="#334155")
    ax_r.tick_params(axis="y", labelsize=8.0, colors="#334155")

    # Top x-axis in semi-major axis AU: a = (M_* P_yr^2)^(1/3)
    ax_t = ax.twiny()
    ax_t.set_xscale("log")
    ax_t.set_xlim(0.003, 28.0)
    a_ticks = [0.01, 0.03, 0.1, 0.3, 1.0, 3.0]
    p_ticks_for_a = [np.sqrt((a ** 3) / M_STAR) for a in a_ticks]
    ax_t.set_xticks(p_ticks_for_a)
    ax_t.set_xticklabels([f"{a:g}" for a in a_ticks], fontsize=7.6, color="#334155")
    ax_t.xaxis.set_minor_locator(mticker.NullLocator())
    ax_t.set_xlabel(r"Semi-Major Axis $a$ (AU, $M_\star = 0.0898\,M_\odot$)", fontsize=8.2, color="#334155", labelpad=3)

    # =========================================================================
    # PANEL D: Resolution of the Mild ~2σ Acceleration (Controls + FoV Split)
    # =========================================================================
    ax = axes[1, 1]
    ax.axhline(0.0, color="#94a3b8", lw=0.8, ls="--", zorder=1)
    ax.axvline(0.0, color="#94a3b8", lw=0.8, ls="--", zorder=1)

    # 25 ultra-red controls scatter in (a_ra, a_dec)
    ax.scatter(ctrl_stats["a_ra"], ctrl_stats["a_dec"], s=28, color="#94a3b8", alpha=0.65,
               edgecolor="#475569", lw=0.5, zorder=3, label="25 region-421 controls (RUWE < 1.2)")

    # Perspective acceleration vector (already subtracted from data, shown for scale!)
    ax.scatter([pa["a_persp_ra_mas_yr2"]], [pa["a_persp_dec_mas_yr2"]], marker="D", s=34,
               color="#16a34a", zorder=4, label="3D perspective acc. (subtracted)")

    # FoV 0 & FoV 1 splits
    sp0 = summary["splits_and_loyo"]["splits"]["fov0_preceding"]
    sp1 = summary["splits_and_loyo"]["splits"]["fov1_following"]
    ax.errorbar([sp0["a_ra"]], [sp0["a_dec"]], xerr=[sp0["a_ra_err"]], yerr=[sp0["a_dec_err"]],
                fmt="o", ms=6.0, color="#0284c7", ecolor="#0284c7", elinewidth=1.3, capsize=3,
                zorder=5, label=f"TRAPPIST-1 FoV 0 (N={sp0['n']})")
    ax.errorbar([sp1["a_ra"]], [sp1["a_dec"]], xerr=[sp1["a_ra_err"]], yerr=[sp1["a_dec_err"]],
                fmt="s", ms=5.8, color="#ea580c", ecolor="#ea580c", elinewidth=1.3, capsize=3,
                zorder=5, label=f"TRAPPIST-1 FoV 1 (N={sp1['n']})")

    # Full Gaia DR4 acceleration + 1-sigma/2-sigma ellipse
    tf = summary["transit_level_fit"]
    ax.errorbar([tf["acc_a_ra_mas_yr2"]], [tf["acc_a_dec_mas_yr2"]],
                xerr=[tf["acc_a_ra_err_mas_yr2"]], yerr=[tf["acc_a_dec_err_mas_yr2"]],
                fmt="*", ms=12.5, color="#1e1b4b", ecolor="#1e1b4b", elinewidth=1.6, capsize=3.5,
                zorder=6, label="TRAPPIST-1 Full DR4 (N=80)")

    ax.set_xlim(-0.18, 0.21)
    ax.set_ylim(-0.16, 0.16)
    ax.set_title("D. 2D Acceleration Audit: Controls & FoV Disagreement", loc="left", color="#0f172a")
    ax.set_xlabel(r"RA* Acceleration  $a_{\alpha*}$  (mas yr$^{-2}$)")
    ax.set_ylabel(r"Dec Acceleration  $a_{\delta}$  (mas yr$^{-2}$)")
    ax.grid(True, ls=":", lw=0.5, color="#cbd5e1")
    ax.legend(loc="lower left", frameon=True, facecolor="white", framealpha=0.94, edgecolor="#cbd5e1", fontsize=7.2)

    ax.text(
        0.025, 0.96,
        f"Full DR4: a = ({tf['acc_a_ra_mas_yr2']:+.3f}±{tf['acc_a_ra_err_mas_yr2']:.3f}, {tf['acc_a_dec_mas_yr2']:+.3f}±{tf['acc_a_dec_err_mas_yr2']:.3f}) " + r"mas yr$^{-2}$" + "\n"
        + r"$\Delta\chi^2_{\rm acc}$" + f" = {tf['dchi2_acc_jit']:.2f} (2-dof p = {tf['p_acc_2dof']:.3f}; 3/25 = 12% controls higher)\n"
        + r"FoV 0 vs FoV 1 flip sign in $a_\delta$ (+0.070 vs −0.044) → Not astrophysical",
        transform=ax.transAxes, va="top", fontsize=7.2, color="#1e293b",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8fafc", edgecolor="#cbd5e1", lw=0.8)
    )

    OUT_WEBP.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PNG_TMP, dpi=180, facecolor="white")
    plt.close(fig)

    # Convert to crisp WebP <= 150 KB (resize to 1200 px wide, adjust quality if needed)
    im = Image.open(OUT_PNG_TMP).convert("RGB")
    target_w = 1200
    target_h = int(round(im.height * (target_w / im.width)))
    im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    for q in [86, 82, 78, 74, 70, 65]:
        im.save(OUT_WEBP, "WEBP", quality=q, method=6)
        sz = OUT_WEBP.stat().st_size
        if sz <= 148 * 1024:
            print(f"Saved {OUT_WEBP} ({target_w}x{target_h}, q={q}, {sz/1024:.1f} KB)")
            break
    OUT_PNG_TMP.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
