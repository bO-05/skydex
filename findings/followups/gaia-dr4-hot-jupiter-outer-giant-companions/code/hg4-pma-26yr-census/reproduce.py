#!/usr/bin/env python3
"""Reproduce the 26.25-yr Hipparcos-2 -> Gaia DR4 proper-motion-anomaly (HG4 PMa)
census of Hipparcos-observed hot-Jupiter hosts and its 10:1 matched field-star control.

Pure standard library (Python >= 3.8). Run from the repository root:
    python3 findings/followups/gaia-dr4-hot-jupiter-outer-giant-companions/code/hg4-pma-26yr-census/reproduce.py

Inputs (same directory):
  hj_hosts_astrometry.csv     53 Hipparcos HJ hosts: Hipparcos-2 (1991.25) and Hipparcos-1 positions,
                              Gaia DR4 (2017.5) astrometry (nss_acceleration_astro values where
                              gaia_source proper motion is null), NEA host properties, DR4 NSS flags
  field_calibration_pool_part{1,2,3,4}.csv
                              6,630 all-sky Hipparcos-2 x Gaia DR4 field stars (calibration + control pool)
  dr4_epoch_al_<star>.csv     Gaia DR4 DataLink EPOCH_ASTROMETRY along-scan CCD measurements for
                              TOI-4603, HD 149143, MASCARA-1
Outputs (same directory): hg4_results.csv, control_members.csv, summary.json
"""
import csv, json, math, os
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
RAD2MAS = 180.0 / math.pi * 3600.0 * 1000.0
MAS2RAD = 1.0 / RAD2MAS


def fnum(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None


def read_csv(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def norm(a):
    return math.sqrt(dot(a, a))


def raw_pma(a1, d1, e_ra_h, e_de_h, ra_g, de_g, e_ra_g, e_de_g,
            pmra_g, e_pmra_g, pmde_g, e_pmde_g, plx, rv, dt):
    """Propagate the DR4 J2017.5 state back to J1991.25 on the unit sphere (exact 3D,
    including radial-velocity perspective) and compare with the Hipparcos position.
    a1, d1 in radians (Hipparcos epoch)."""
    a2, d2 = math.radians(ra_g), math.radians(de_g)
    u2 = [math.cos(d2) * math.cos(a2), math.cos(d2) * math.sin(a2), math.sin(d2)]
    p2 = [-math.sin(a2), math.cos(a2), 0.0]
    q2 = [-math.sin(d2) * math.cos(a2), -math.sin(d2) * math.sin(a2), math.cos(d2)]
    vt = [(pmra_g * MAS2RAD) * p2[k] + (pmde_g * MAS2RAD) * q2[k] for k in range(3)]
    vr_d = (rv or 0.0) * (plx or 0.0) * 1.022712165e-9
    u1p = [u2[k] + (-dt) * (vt[k] + vr_d * u2[k]) for k in range(3)]
    n = norm(u1p)
    u1p = [x / n for x in u1p]
    u1o = [math.cos(d1) * math.cos(a1), math.cos(d1) * math.sin(a1), math.sin(d1)]
    p1 = [-math.sin(a1), math.cos(a1), 0.0]
    q1 = [-math.sin(d1) * math.cos(a1), -math.sin(d1) * math.sin(a1), math.cos(d1)]
    du = [u1o[k] - u1p[k] for k in range(3)]
    dm_ra = dot(du, p1) * RAD2MAS / dt
    dm_de = dot(du, q1) * RAD2MAS / dt
    s_ra = math.hypot(e_pmra_g, math.hypot(e_ra_h, e_ra_g) / dt)
    s_de = math.hypot(e_pmde_g, math.hypot(e_de_h, e_de_g) / dt)
    return dm_ra, dm_de, s_ra, s_de


def solve(A, y):
    """Least squares via normal equations (small systems)."""
    n = len(A[0])
    M = [[sum(A[r][i] * A[r][j] for r in range(len(A))) for j in range(n)] for i in range(n)]
    b = [sum(A[r][i] * y[r] for r in range(len(A))) for i in range(n)]
    # Gauss-Jordan with partial pivoting
    aug = [M[i] + [b[i]] for i in range(n)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(aug[r][c]))
        aug[c], aug[piv] = aug[piv], aug[c]
        pv = aug[c][c]
        aug[c] = [x / pv for x in aug[c]]
        for r in range(n):
            if r != c and aug[r][c] != 0.0:
                f = aug[r][c]
                aug[r] = [aug[r][k] - f * aug[c][k] for k in range(n + 1)]
    beta = [aug[i][n] for i in range(n)]
    # inverse covariance (unscaled)
    inv = []
    for col in range(n):
        e = [1.0 if i == col else 0.0 for i in range(n)]
        aug = [M[i] + [e[i]] for i in range(n)]
        for c in range(n):
            piv = max(range(c, n), key=lambda r: abs(aug[r][c]))
            aug[c], aug[piv] = aug[piv], aug[c]
            pv = aug[c][c]
            aug[c] = [x / pv for x in aug[c]]
            for r in range(n):
                if r != c and aug[r][c] != 0.0:
                    f = aug[r][c]
                    aug[r] = [aug[r][k] - f * aug[c][k] for k in range(n + 1)]
        inv.append([aug[i][n] for i in range(n)])
    cov = [[inv[j][i] for j in range(n)] for i in range(n)]
    return beta, cov


def median(v):
    s = sorted(v)
    m = len(s)
    return s[m // 2] if m % 2 else 0.5 * (s[m // 2 - 1] + s[m // 2])


def mad_sigma(v):
    # robust scatter about zero, matching numpy.median(numpy.abs(v)) used in the original analysis
    return 1.4826 * median([abs(x) for x in v])


def fisher_greater(a, b, c, d):
    n1, n2, k, N = a + b, c + d, a + c, a + b + c + d
    return sum(comb(n1, x) * comb(n2, k - x) for x in range(a, min(n1, k) + 1)) / comb(N, k)


# ---------------------------------------------------------------- calibration pool
pool = []
for part in (1, 2, 3, 4):
    pool.extend(read_csv(f"field_calibration_pool_part{part}.csv"))

cal = []
for r in pool:
    try:
        dt = float(r["ref_epoch"]) - 1991.25
        dm_ra, dm_de, s_ra, s_de = raw_pma(
            float(r["ra_rad"]), float(r["de_rad"]), float(r["e_ra_rad"]), float(r["e_de_rad"]),
            float(r["ra"]), float(r["dec"]), float(r["ra_error"]), float(r["dec_error"]),
            float(r["pmra"]), float(r["pmra_error"]), float(r["pmdec"]), float(r["pmdec_error"]),
            float(r["parallax"]), fnum(r["radial_velocity"]) or 0.0, dt)
        cal.append({"hip": r["hip"], "ra": float(r["ra"]), "dec": float(r["dec"]),
                    "G": float(r["phot_g_mean_mag"]), "bp_rp": fnum(r["bp_rp"]) if fnum(r["bp_rp"]) is not None else 0.8,
                    "plx": float(r["parallax"]), "f2": float(r["f2"]),
                    "dm_ra": dm_ra, "dm_de": dm_de, "s_ra": s_ra, "s_de": s_de})
    except (TypeError, ValueError):
        continue


def rot_rows(ra_deg, dec_deg):
    a, d = math.radians(ra_deg), math.radians(dec_deg)
    return ([-math.cos(a) * math.sin(d), -math.sin(a) * math.sin(d), math.cos(d)],
            [math.sin(a), -math.cos(a), 0.0])


A, y = [], []
for c in cal:
    if c["plx"] < 8.0 and abs(c["f2"]) < 2.0 and math.hypot(c["dm_ra"], c["dm_de"]) < 0.3:
        rr, rd = rot_rows(c["ra"], c["dec"])
        A.append([x / c["s_ra"] for x in rr]); y.append(c["dm_ra"] / c["s_ra"])
        A.append([x / c["s_de"] for x in rd]); y.append(c["dm_de"] / c["s_de"])
w, _ = solve(A, y)

for c in cal:
    rr, rd = rot_rows(c["ra"], c["dec"])
    c["res_ra"] = c["dm_ra"] - dot(rr, w)
    c["res_de"] = c["dm_de"] - dot(rd, w)

clean = [c for c in cal if c["plx"] < 8.0 and abs(c["f2"]) < 2.0]
best = None
for ik in range(61):
    k = 1.0 + 0.6 * ik / 60
    for isf in range(61):
        sf = 0.03 * isf / 60
        err = 0.0
        for g0, g1 in [(5.0, 6.5), (6.5, 8.0), (8.0, 9.5), (9.5, 11.5)]:
            mb = [c for c in clean if g0 <= c["G"] < g1]
            if len(mb) < 20:
                continue
            r1 = mad_sigma([c["res_ra"] / math.hypot(k * c["s_ra"], sf) for c in mb])
            r2 = mad_sigma([c["res_de"] / math.hypot(k * c["s_de"], sf) for c in mb])
            err += (r1 - 1.0) ** 2 + (r2 - 1.0) ** 2
        if best is None or err < best[0]:
            best = (err, k, sf)
_, k_opt, sf_opt = best

for c in cal:
    se_ra = math.hypot(k_opt * c["s_ra"], sf_opt)
    se_de = math.hypot(k_opt * c["s_de"], sf_opt)
    c["snr"] = math.hypot(c["res_ra"] / se_ra, c["res_de"] / se_de)


def evaluate(ra_g, de_g, dm_ra, dm_de, s_ra, s_de):
    rr, rd = rot_rows(ra_g, de_g)
    r_ra = dm_ra - dot(rr, w)
    r_de = dm_de - dot(rd, w)
    se_ra = math.hypot(k_opt * s_ra, sf_opt)
    se_de = math.hypot(k_opt * s_de, sf_opt)
    snr = math.hypot(r_ra / se_ra, r_de / se_de)
    dmu = math.hypot(r_ra, r_de)
    dmu_err = math.hypot(r_ra * se_ra, r_de * se_de) / dmu if dmu > 0 else math.hypot(se_ra, se_de)
    return r_ra, r_de, dmu, dmu_err, snr


# ---------------------------------------------------------------- HJ hosts
results = []
for s in read_csv("hj_hosts_astrometry.csv"):
    dt = float(s["g_ref_epoch"]) - 1991.25
    plx = float(s["g_parallax"])
    rv = fnum(s["radial_velocity"]) or 0.0
    dm_ra, dm_de, s_ra, s_de = raw_pma(
        float(s["hip2_ra_rad"]), float(s["hip2_de_rad"]), float(s["hip2_e_ra_mas"]), float(s["hip2_e_de_mas"]),
        float(s["g_ra"]), float(s["g_dec"]), float(s["g_ra_error"]), float(s["g_dec_error"]),
        float(s["g_pmra"]), float(s["g_pmra_error"]), float(s["g_pmdec"]), float(s["g_pmdec_error"]),
        plx, rv, dt)
    r_ra, r_de, dmu, dmu_err, snr = evaluate(float(s["g_ra"]), float(s["g_dec"]), dm_ra, dm_de, s_ra, s_de)
    dv = 4740.47 * dmu / plx
    dv_err = 4740.47 * dmu_err / plx
    # Hipparcos-1 (1997 solution) cross-check
    snr1 = cos12 = None
    if fnum(s["hip1_ra_deg"]) is not None:
        dm1_ra, dm1_de, s1_ra, s1_de = raw_pma(
            math.radians(float(s["hip1_ra_deg"])), math.radians(float(s["hip1_de_deg"])),
            float(s["hip1_e_ra_deg"]), float(s["hip1_e_de_deg"]),
            float(s["g_ra"]), float(s["g_dec"]), 0.0, 0.0,
            float(s["g_pmra"]), float(s["g_pmra_error"]), float(s["g_pmdec"]), float(s["g_pmdec_error"]),
            plx, rv, dt)
        h1_ra, h1_de, _, _, snr1 = evaluate(float(s["g_ra"]), float(s["g_dec"]), dm1_ra, dm1_de, s1_ra, s1_de)
        n1, n2 = math.hypot(h1_ra, h1_de), math.hypot(r_ra, r_de)
        cos12 = (h1_ra * r_ra + h1_de * r_de) / (n1 * n2) if n1 > 0 and n2 > 0 else None
    snum = int(float(s["sy_snum"])) if s["sy_snum"] else 1
    G = float(s["G"])
    hip_sn = int(float(s["hip2_sn"]))
    clean_single = snum == 1 and G >= 5.0 and hip_sn == 5
    results.append({
        "hostname": s["hostname"], "hip": s["hip"], "dr4_source_id": s["dr4_source_id"],
        "ra_deg": round(float(s["g_ra"]), 6), "dec_deg": round(float(s["g_dec"]), 6),
        "G": round(G, 3), "bp_rp": s["bp_rp"], "parallax_mas": round(plx, 4), "d_pc": round(1000.0 / plx, 2),
        "sy_snum": snum, "hip2_sn": hip_sn, "dr4_nss": s["nss_tables"], "clean_single_star_sample": int(clean_single),
        "dmu_ra_mas_yr": round(r_ra, 4), "dmu_dec_mas_yr": round(r_de, 4),
        "dmu_mas_yr": round(dmu, 4), "dmu_err_mas_yr": round(dmu_err, 4), "snr_hg4": round(snr, 3),
        "dv_tan_m_s": round(dv, 2), "dv_tan_err_m_s": round(dv_err, 2),
        "snr_hg4_hip1": round(snr1, 3) if snr1 is not None else "",
        "cos_hip1_hip2": round(cos12, 3) if cos12 is not None else "",
        "known_outer_nea": s["known_outer_nea"],
    })
results.sort(key=lambda x: -x["snr_hg4"])

# ---------------------------------------------------------------- 10:1 matched control
clean_hj = [r for r in results if r["clean_single_star_sample"]]
used, members = set(), []
for h in clean_hj:
    bprp_h = fnum(h["bp_rp"]) if fnum(h["bp_rp"]) is not None else 0.8
    scored = []
    for i, c in enumerate(cal):
        if i in used or c["hip"] == h["hip"]:
            continue
        d2 = ((c["G"] - h["G"]) / 0.5) ** 2 + ((math.log10(c["plx"]) - math.log10(h["parallax_mas"])) / 0.15) ** 2 \
            + ((c["bp_rp"] - bprp_h) / 0.25) ** 2
        scored.append((d2, i))
    scored.sort(key=lambda x: x[0])
    for d2, i in scored[:10]:
        used.add(i)
        members.append({"hj_host": h["hostname"], "control_hip": cal[i]["hip"], "G": cal[i]["G"],
                        "parallax_mas": cal[i]["plx"], "bp_rp": cal[i]["bp_rp"],
                        "match_distance": round(math.sqrt(d2), 4), "snr_hg4": round(cal[i]["snr"], 3)})

ctrl_snr = [m["snr_hg4"] for m in members]
hj_snr = [r["snr_hg4"] for r in clean_hj]
stats = {}
for thr in (3.5, 4.0):
    a = sum(1 for x in hj_snr if x >= thr)
    c = sum(1 for x in ctrl_snr if x >= thr)
    stats[f"snr_ge_{thr}"] = {
        "hj": a, "hj_n": len(hj_snr), "hj_frac": round(a / len(hj_snr), 4),
        "control": c, "control_n": len(ctrl_snr), "control_frac": round(c / len(ctrl_snr), 4),
        "ratio": round((a / len(hj_snr)) / (c / len(ctrl_snr)), 3) if c else None,
        "fisher_one_sided_p": float(f"{fisher_greater(a, len(hj_snr) - a, c, len(ctrl_snr) - c):.4g}"),
    }

# non-NSS subset of the clean sample and its own matched controls
nn_hosts = {r["hostname"] for r in clean_hj if r["dr4_nss"] == "non-NSS"}
nn_hj = [r["snr_hg4"] for r in clean_hj if r["hostname"] in nn_hosts]
nn_ctrl = [m["snr_hg4"] for m in members if m["hj_host"] in nn_hosts]
nn_stats = {"hj_n": len(nn_hj), "control_n": len(nn_ctrl)}
for thr in (3.5, 4.0):
    a = sum(1 for x in nn_hj if x >= thr)
    c = sum(1 for x in nn_ctrl if x >= thr)
    nn_stats[f"snr_ge_{thr}"] = {"hj": a, "control": c,
                                 "fisher_one_sided_p": float(f"{fisher_greater(a, len(nn_hj) - a, c, len(nn_ctrl) - c):.4g}")}

# ---------------------------------------------------------------- DR4 epoch astrometry
NS_PER_YR = 365.25 * 86400.0 * 1e9


def wls(X, yv, ev):
    n = len(X[0])
    Xw = [[X[r][j] / ev[r] for j in range(n)] for r in range(len(X))]
    yw = [yv[r] / ev[r] for r in range(len(yv))]
    beta, cov = solve(Xw, yw)
    chi2 = sum(((yv[r] - sum(X[r][j] * beta[j] for j in range(n))) / ev[r]) ** 2 for r in range(len(yv)))
    return beta, chi2, cov


epoch = {}
for name, dist_key in [("TOI-4603", "TOI-4603"), ("HD_149143", "HD 149143"), ("MASCARA-1", "MASCARA-1")]:
    rows = read_csv(f"dr4_epoch_al_{name}.csv")
    groups = {}
    order = []
    n_used = n_mp = n_bl = 0
    for r in rows:
        if r["used_by_agis_al"] not in ("1", "True", "true"):
            continue
        yv, ev, tv = fnum(r["centroid_pos_al_mas"]), fnum(r["centroid_pos_error_al_mas"]), fnum(r["obs_time_tcb_ns"])
        if yv is None or ev is None or ev <= 0 or tv is None:
            continue
        n_used += 1
        n_mp += int(r["multipeak"]) > 0
        n_bl += int(r["blended"]) > 0
        tid = r["transit_id"]
        if tid not in groups:
            groups[tid] = []
            order.append(tid)
        groups[tid].append((tv, yv, ev, float(r["scan_pos_angle_deg"]), float(r["parallax_factor_al"]), int(r["fov"])))
    T, Y, E, PSI, PF, FOV = [], [], [], [], [], []
    for tid in order:
        obs = groups[tid]
        ws = [1.0 / o[2] ** 2 for o in obs]
        wsum = sum(ws)
        T.append(sum(o[0] * wi for o, wi in zip(obs, ws)) / wsum)
        Y.append(sum(o[1] * wi for o, wi in zip(obs, ws)) / wsum)
        E.append(math.sqrt(1.0 / wsum))
        PSI.append(obs[0][3]); PF.append(sum(o[4] * wi for o, wi in zip(obs, ws)) / wsum); FOV.append(obs[0][5])
    tmed = median(T)
    ty = [(t - tmed) / NS_PER_YR for t in T]
    sp = [math.sin(math.radians(p)) for p in PSI]
    cp = [math.cos(math.radians(p)) for p in PSI]
    X5 = [[sp[i], cp[i], PF[i], ty[i] * sp[i], ty[i] * cp[i]] for i in range(len(T))]
    X7 = [X5[i] + [0.5 * ty[i] ** 2 * sp[i], 0.5 * ty[i] ** 2 * cp[i]] for i in range(len(T))]
    _, chi5, _ = wls(X5, Y, E)
    b7, chi7, cov7 = wls(X7, Y, E)
    ntr = len(T)
    red7 = chi7 / max(1, ntr - 7)
    g_ra, g_de = b7[5], b7[6]
    eg_ra = math.sqrt(cov7[5][5] * max(1.0, red7))
    eg_de = math.sqrt(cov7[6][6] * max(1.0, red7))
    g = math.hypot(g_ra, g_de)
    g_err = math.hypot(g_ra * eg_ra, g_de * eg_de) / g if g > 0 else math.hypot(eg_ra, eg_de)
    d_pc = next(r["d_pc"] for r in results if r["hostname"] == dist_key)
    fov_fits = []
    for fv in (0, 1):
        idx = [i for i in range(ntr) if FOV[i] == fv]
        bf, _, _ = wls([X7[i] for i in idx], [Y[i] for i in idx], [E[i] for i in idx])
        fov_fits.append((bf[5], bf[6], len(idx)))
    (a0, d0, n0), (a1, d1_, n1) = fov_fits
    cos_fov = (a0 * a1 + d0 * d1_) / (math.hypot(a0, d0) * math.hypot(a1, d1_))
    epoch[dist_key] = {
        "n_ccd_used": n_used, "n_multipeak": n_mp, "n_blended": n_bl, "n_transits": ntr,
        "t_span_yr": round(max(ty) - min(ty), 3),
        "chi2_5p": round(chi5, 2), "red_chi2_5p": round(chi5 / max(1, ntr - 5), 3),
        "chi2_7p": round(chi7, 2), "red_chi2_7p": round(red7, 3), "delta_chi2": round(chi5 - chi7, 3),
        "g_ra_mas_yr2": round(g_ra, 5), "g_ra_err": round(eg_ra, 5),
        "g_dec_mas_yr2": round(g_de, 5), "g_dec_err": round(eg_de, 5),
        "g_snr": round(g / g_err, 3), "cos_fov1_fov2": round(cos_fov, 3),
        "g_3sigma_ul_mas_yr2": round(g + 3 * g_err, 5),
        "g_3sigma_ul_m_s_yr": round((g + 3 * g_err) * 4.74047 * d_pc, 2),
    }

# ---------------------------------------------------------------- output
with open(os.path.join(HERE, "hg4_results.csv"), "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=list(results[0].keys())); wr.writeheader(); wr.writerows(results)
with open(os.path.join(HERE, "control_members.csv"), "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=list(members[0].keys())); wr.writeheader(); wr.writerows(members)

summary = {
    "calibration": {"n_pool": len(cal), "n_clean_distant": len(clean),
                    "frame_rotation_mas_yr": [round(x, 5) for x in w],
                    "k_err": round(k_opt, 3), "sigma_floor_mas_yr": round(sf_opt, 4)},
    "n_hj_hosts_total": len(results),
    "n_clean_single_star": len(clean_hj),
    "matched_control": stats,
    "non_nss_subset": nn_stats,
    "clean_sample_snr_ge_3p5": [{"host": r["hostname"], "snr": r["snr_hg4"], "dr4_nss": r["dr4_nss"]}
                                for r in clean_hj if r["snr_hg4"] >= 3.5],
    "epoch_astrometry": epoch,
}
with open(os.path.join(HERE, "summary.json"), "w") as f:
    json.dump(summary, f, indent=2)

print(json.dumps(summary, indent=2))
print()
print(f"{'host':<12}{'clean':>6}{'nss':>26}{'SNR':>7}{'dv':>8}{'SNR_H1':>8}{'cos12':>7}")
for r in results:
    print(f"{r['hostname']:<12}{r['clean_single_star_sample']:>6}{r['dr4_nss']:>26}{r['snr_hg4']:>7.2f}{r['dv_tan_m_s']:>8.1f}{str(r['snr_hg4_hip1']):>8}{str(r['cos_hip1_hip2']):>7}")
