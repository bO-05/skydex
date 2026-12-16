"""Recompute the derived numbers quoted for VLASS J140953+2932 from the bundled tables.
Standard library only; runs in well under 5 s:
    python3 -I -B findings/code/vlass-j140953-2932-offnuclear-radio-transient/verify.py
Inputs are derived measurements (VLASS/ASKAP/LoTSS fits, ATLAS nightly means, NEOWISE exposures and field summary, registered centroid CSV); the
image-level fits themselves were made upstream (see reg_centroid_v2.py and the entry's Reproduce section).
Decimal years follow the original analysis: year + (day_of_year - 0.5) / 365.25 (an approximation; 2020-12-31 -> 2021.0007).
"""
import csv, json, math, os, datetime, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
def rd(name):
    with open(os.path.join(HERE, name), newline="") as fh:
        return list(csv.DictReader(fh))
CTX = json.load(open(os.path.join(HERE, "context.json")))
LOT = json.load(open(os.path.join(HERE, "lotss_forced.json")))
H = CTX["host"]; z = H["z"]

def year(d):
    t = datetime.date.fromisoformat(d)
    return t.year + (t.timetuple().tm_yday - 0.5) / 365.25
def days(d1, d2):
    return abs((datetime.date.fromisoformat(d1) - datetime.date.fromisoformat(d2)).days)
def offset_en(a, b):
    return ((a[0] - b[0]) * math.cos(math.radians(b[1])) * 3600, (a[1] - b[1]) * 3600)
def pchi2(x, k):  # upper-tail probability of chi-square with k dof (k even or odd), series form
    if k % 2 == 0:
        return math.exp(-x / 2) * sum((x / 2) ** i / math.factorial(i) for i in range(k // 2))
    return math.erfc(math.sqrt(x / 2)) + (math.exp(-x / 2) * sum((x / 2) ** (i - 0.5) / math.gamma(i + 0.5) for i in range(1, (k + 1) // 2)) if k > 1 else 0)
def dl_mpc(H0, Om, OL, N=4000):
    s = sum((0.5 if i in (0, N) else 1.0) / math.sqrt(Om * (1 + z * i / N) ** 3 + OL) for i in range(N + 1)) * z / N
    return (1 + z) * 299792.458 / H0 * s

print("== Positions (assumes the radio source belongs to the host; the J2000 Gaia-tied position, Gaia catalogue positions are J2016)")
P = CTX["positions_deg"]
e, n = offset_en(P["adopted_radio_gaia_tied"], P["host_nucleus_ps1"])
print(f"[offset] tied radio vs PS1 nucleus: E {e:+.3f} N {n:+.3f} = {math.hypot(e, n):.3f} arcsec at PA {math.degrees(math.atan2(e, n)) % 360:.1f} deg -> {math.hypot(e, n) * H['kpc_per_arcsec']:.2f} kpc if associated")
e0, n0 = offset_en(P["raw_vlass_pipeline"], P["host_nucleus_ps1"])
print(f"[offset] raw (untied) VLASS vs PS1 nucleus: E {e0:+.2f} N {n0:+.2f} = {math.hypot(e0, n0):.2f} arcsec (superseded)")
for lab in ("companion_qso_candidate_gaia_dr3_1453089278503345152_J2016", "sdss_dr16_child_J140953.78+293237.3_clean0", "allwise_blend_J140953.78+293235.1"):
    a, b = offset_en(P[lab], P["adopted_radio_gaia_tied"])
    print(f"[offset] {lab} relative to tied radio: E {a:+.2f} N {b:+.2f} = {math.hypot(a, b):.2f} arcsec")

qso = P["companion_qso_candidate_gaia_dr3_1453089278503345152_J2016"]
blend = P["allwise_blend_J140953.78+293235.1"]
nucleus = P["host_nucleus_ps1"]
for label, first, second in (("quasar candidate to nucleus", qso, nucleus), ("quasar candidate to AllWISE", qso, blend),
                             ("nucleus to AllWISE", nucleus, blend)):
    print(f"[offset] {label}: {math.hypot(*offset_en(first, second)):.2f} arcsec")
qe, qn = offset_en(qso, nucleus)
be, bn = offset_en(blend, nucleus)
print(f"[centroid] three-point approximation for extended galaxy, quasar candidate and radio position: "
      f"quasar candidate fraction {(be*n - bn*e)/(qe*n - qn*e):.2f}")

print("== VLASS (Quick Look; 3x3-box maximum in mJy/beam, unresolved source assumed; rms = 1.4826 x MAD in a 60-180\" annulus)")
V = {r["epoch"]: r for r in rd("vlass_epochs.csv")}
NB = rd("vlass_flux_scale_neighbours.csv")
eps = ["VLASS1.1", "VLASS2.1", "VLASS3.1", "VLASS4.1"]
for ep in eps:
    rat = [float(r[ep]) / st.median(float(r[x]) for x in eps) for r in NB]
    med = st.median(rat); mad = 1.4826 * st.median(abs(x - med) for x in rat)
    r = V[ep]
    print(f"[VLASS] {ep} {r['date']}: peak {float(r['S_peak3x3']):.3f} mJy/beam, rms {float(r['rms_ann']):.3f}, S/N {float(r['S_peak3x3']) / float(r['rms_ann']):.2f}; "
          f"flux-scale ratio (median and scaled MAD across 4 epoch-2-selected peaks) {med:.3f} +- {mad:.3f}")
S = {k: float(V[k]["S_peak3x3"]) for k in eps}; R = {k: float(V[k]["rms_ann"]) for k in eps}
print(f"[VLASS] 2017: max |pixel| within 3\" = {CTX['vlass_2017_max_abs_pixel_within_3arcsec_mJy'] / R['VLASS1.1']:.2f} sigma")
lim = 3 * R["VLASS1.1"]; sc1 = float(V["VLASS1.1"]["nb_ratio_median"]); sc2 = float(V["VLASS2.1"]["nb_ratio_median"])
print(f"[VLASS] 2020 peak / 2017 3 x rms sensitivity threshold: {S['VLASS2.1'] / (lim / sc1):.2f} (2017 scale-corrected only), {S['VLASS2.1'] / sc2 / (lim / sc1):.2f} (both corrected) - ratios to a nominal threshold, not a formal bound")
con = lambda a, b, ea, eb: (a - b) / math.hypot(ea, eb)
print(f"[VLASS] noise-only contrasts: 2017->2020 rise {con(S['VLASS2.1'], S['VLASS1.1'], R['VLASS2.1'], R['VLASS1.1']):.2f} sigma; "
      f"2020->2025 fade {con(S['VLASS2.1'], S['VLASS4.1'], R['VLASS2.1'], R['VLASS4.1']):.2f} sigma; 2023->2025 step {con(S['VLASS3.1'], S['VLASS4.1'], R['VLASS3.1'], R['VLASS4.1']):.2f} sigma")
T2 = {r["epoch"]: r for r in rd("vlass_two_source_fit.csv")}
g = lambda k, c: float(T2[k][c])
print(f"[VLASS two-source fit] transient {', '.join(T2[k]['S_transient'] for k in eps)} mJy; quasar candidate |S/N| max {max(abs(g(k, 'S_companion') / g(k, 'e_comp')) for k in eps):.2f}; "
      f"rise {con(g('VLASS2.1', 'S_transient'), g('VLASS1.1', 'S_transient'), g('VLASS2.1', 'e_tr'), g('VLASS1.1', 'e_tr')):.2f} sigma, fade {con(g('VLASS2.1', 'S_transient'), g('VLASS4.1', 'S_transient'), g('VLASS2.1', 'e_tr'), g('VLASS4.1', 'e_tr')):.2f} sigma")

print("== ASKAP (fixed-position beam fits at the tied position, unregistered; sigma from 300 random empty positions, 60 injections for unregistered centroid errors)")
A = rd("askap_forced_phot.csv"); a = {r["epoch"]: r for r in A}
sn_diff = [abs(float(r["S_fixed_mJy"]) / float(r["sigS_MC_mJy"]) - float(r["SN_fixed"])) for r in A if r["S_fixed_mJy"]]
if len(sn_diff) != 6 or not all(x < 1e-10 for x in sn_diff):
    raise ValueError("ASKAP S/N parity failed")
print(f"[ASKAP parity] max |S_fixed/sigma - SN_fixed column| = {max(sn_diff):.2e}")
for r in A:
    if r["S_fixed_mJy"]:
        print(f"[ASKAP] {r['date']} {float(r['MHz']):.2f} MHz beam {r['beam']}: {float(r['S_fixed_mJy']):.3f} +- {float(r['sigS_MC_mJy']):.3f} mJy (S/N {float(r['SN_fixed']):.2f})")
    else:
        print(f"[ASKAP] {r['epoch']}: {r['note']}")
q1, q2 = a["SB20531_2020-12-31_1367MHz"], a["SB68563_2024-11-27_1367MHz"]
print(f"[ASKAP] same-band 1.367 GHz change 2020-12 -> 2024-11: {con(float(q1['S_fixed_mJy']), float(q2['S_fixed_mJy']), float(q1['sigS_MC_mJy']), float(q2['sigS_MC_mJy'])):.2f} sigma")
def alpha(S1, e1, n1, S2, e2, n2):
    return math.log(S2 / S1) / math.log(n2 / n1), math.hypot(e1 / S1, e2 / S2) / abs(math.log(n2 / n1))
hi, lo = a["SB35223_2022-01-03_1655MHz"], a["SB38488_2022-03-23_887MHz"]
al, ea = alpha(float(lo["S_fixed_mJy"]), float(lo["sigS_MC_mJy"]), float(lo["MHz"]), float(hi["S_fixed_mJy"]), float(hi["sigS_MC_mJy"]), float(hi["MHz"]))
print(f"[apparent slope] ASKAP {float(lo['MHz']) / 1e3:.5f}-{float(hi['MHz']) / 1e3:.5f} GHz, {days(lo['date'], hi['date'])} d apart, beams {lo['beam']} vs {hi['beam']}: {al:+.2f} +- {ea:.2f} (noise-only, constancy assumed)")
for ka, kv in (("SB20531_2020-12-31_1367MHz", "VLASS2.1"), ("SB35223_2022-01-03_1655MHz", "VLASS3.1"), ("SB68563_2024-11-27_1367MHz", "VLASS4.1")):
    al, ea = alpha(float(a[ka]["S_fixed_mJy"]), float(a[ka]["sigS_MC_mJy"]), float(a[ka]["MHz"]) / 1e3, S[kv], R[kv], 3.0)
    print(f"[apparent slope] ASKAP {float(a[ka]['MHz']) / 1e3:.5f} GHz ({a[ka]['date']}) to VLASS 3 GHz ({V[kv]['date']}), {days(a[ka]['date'], V[kv]['date'])} d apart: {al:+.2f} +- {ea:.2f}")

print("== ASKAP registered positions (reg_centroid_v2.py: free-position fits with fixed header beam, beam orientation corrected, registered to compact FIRST sources)")
C = rd("askap_registered_centroids.csv")
def inv2(m):
    d = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    return [[m[1][1] / d, -m[0][1] / d], [-m[1][0] / d, m[0][0] / d]]
def wmean(rows, key, shared_floor=0.0):
    W = [[0.0, 0.0], [0.0, 0.0]]; s = [0.0, 0.0]
    for r in rows:
        m = [[float(r["C_EE_arcsec2"]) - shared_floor ** 2, float(r["C_EN_arcsec2"])], [float(r["C_EN_arcsec2"]), float(r["C_NN_arcsec2"]) - shared_floor ** 2]]
        mi = inv2(m); d = (float(r[f"dE_{key}_arcsec"]), float(r[f"dN_{key}_arcsec"]))
        W = [[W[i][j] + mi[i][j] for j in range(2)] for i in range(2)]
        s = [s[i] + mi[i][0] * d[0] + mi[i][1] * d[1] for i in range(2)]
    Wi = inv2(W); mm = [Wi[i][0] * s[0] + Wi[i][1] * s[1] for i in range(2)]
    Cm = [[Wi[i][j] + (shared_floor ** 2 if i == j else 0) for j in range(2)] for i in range(2)]
    Ci = inv2(Cm); d2 = math.sqrt(sum(mm[i] * Ci[i][j] * mm[j] for i in range(2) for j in range(2)))
    return math.hypot(*mm), d2
for r in C:
    print(f"[ASKAP reg] {r['epoch']}: S/N {r['snr']}, {r['n_ref']} refs, shift ({float(r['reg_shift_E_arcsec']):+.2f},{float(r['reg_shift_N_arcsec']):+.2f})\", "
          f"offset from VLASS {math.hypot(float(r['dE_vlass_arcsec']), float(r['dN_vlass_arcsec'])):.2f}\"")
for lab, rows in (("6 images incl. field-edge SB57004", C), ("5 images excl. SB57004", [r for r in C if not r["epoch"].startswith("SB57004")])):
    for key, nm in (("vlass", "VLASS (Gaia-tied)"), ("nucleus", "PS1 nucleus"), ("companion", "quasar candidate")):
        sep_, d2 = wmean(rows, key); sep2, d2s = wmean(rows, key, 0.3)
        print(f"[ASKAP reg] {lab}: mean offset from {nm} {sep_:.2f}\", 2-D distance {d2:.2f} (chi2_2 tail p {math.exp(-d2 ** 2 / 2):.2g}); "
              f"0.3\" floor shared: {sep2:.2f}\", {d2s:.2f} (p {math.exp(-d2s ** 2 / 2):.2g})")

print("== LoTSS 144 MHz (DR3 mosaic, forced point-source fits, sigma from 151 random windows)")
F = LOT["fits"]
for k in ("pt@transient", "transient+nucleus", "transient+nucleus+QSO"):
    v = F[k]["transient"]; print(f"[LoTSS] {k}: transient {v[0]:+.3f} +- {v[1]:.3f} mJy" + (f" (corr {F[k]['corr'][0][1]})" if "corr" in F[k] else ""))
v = F["transient+nucleus"]["transient"]
print(f"[LoTSS] fitted flux + 3 sigma from the transient+nucleus fit: {v[0] + 3 * v[1]:.3f} mJy")

print("== SSA model (one Chevalier 1998 component, smooth exponential drift; fitted to 8 detections, ASKAP blends treated as detections)")
pts_all = [(year(r["date"]), 3.0, float(r["S_peak3x3"]), float(r["rms_ann"]), r["epoch"]) for r in V.values() if float(r["SN"]) > 5]
pts_all += [(year(r["date"]), float(r["MHz"]) / 1e3, float(r["S_fixed_mJy"]), float(r["sigS_MC_mJy"]), r["epoch"]) for r in A if r["S_fixed_mJy"] and float(r["SN_fixed"]) > 5]
pts_all = [(t, nu, Sx, math.hypot(ex, 0.05 * Sx), lab) for t, nu, Sx, ex, lab in pts_all]
def ssa(nu, Fp, nup, p=3.0):
    x = nu / nup
    return 1.582 * Fp * x ** 2.5 * (1 - math.exp(-x ** (-(p + 4) / 2)))
mC = lambda q, t, nu: ssa(nu, q[0] * 10 ** (-(t - 2022) / q[2]), q[1] * 10 ** (-(t - 2022) / q[3]))
mA = lambda q, t, nu: q[0] * (nu / 1.4) ** -0.7 + q[1] * 10 ** (-(t - 2023) / q[2]) * (nu / 3.0) ** q[3]
mB = lambda q, t, nu: q[0] * 10 ** (-(t - 2023) / q[1]) * (nu / 3.0) ** (q[2] + q[3] * (t - 2023))
def chi2(m, q, pts):
    return sum(((m(q, t, nu) - Sx) / ex) ** 2 for t, nu, Sx, ex, _ in pts)
def solve(M, b):
    n = len(b); M = [row[:] + [b[i]] for i, row in enumerate(M)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(M[r][c])); M[c], M[piv] = M[piv], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]; M[r] = [M[r][k] - f * M[c][k] for k in range(n + 1)]
    return [M[i][n] / M[i][i] for i in range(n)]
def lm_fit(m, q, lo, hi, pts, iters=2000):
    lam = 1e-3; c0 = chi2(m, q, pts); npar = len(q)
    for _ in range(iters):
        r0 = [(m(q, t, nu) - Sx) / ex for t, nu, Sx, ex, _ in pts]; J = []
        for k in range(npar):
            h = 1e-6 * max(abs(q[k]), 1e-3); qq = q[:]; qq[k] += h
            J.append([((m(qq, t, nu) - Sx) / ex - r0[i]) / h for i, (t, nu, Sx, ex, _) in enumerate(pts)])
        JTJ = [[sum(J[i][p] * J[j][p] for p in range(len(pts))) for j in range(npar)] for i in range(npar)]
        JTr = [sum(J[i][p] * r0[p] for p in range(len(pts))) for i in range(npar)]
        Mx = [[JTJ[i][j] + (lam * JTJ[i][i] if i == j else 0.0) for j in range(npar)] for i in range(npar)]
        try:
            step = solve(Mx, [-x for x in JTr])
        except ZeroDivisionError:
            lam *= 4; continue
        qn = [min(max(q[k] + step[k], lo[k]), hi[k]) for k in range(npar)]
        cn = chi2(m, qn, pts)
        if cn < c0:
            done = abs(c0 - cn) < 1e-12; q, c0, lam = qn, cn, max(lam / 3, 1e-12)
            if done: break
        else:
            lam *= 4
            if lam > 1e14: break
    return q, c0
SM = CTX["ssa_model"]; B = SM["bounds"]
loC = [B["F_p"][0], B["nu_p"][0], B["t_F_decade_yr"][0], B["t_nu_decade_yr"][0]]; hiC = [B["F_p"][1], B["nu_p"][1], B["t_F_decade_yr"][1], B["t_nu_decade_yr"][1]]
q, c = lm_fit(mC, list(map(float, SM["start"])), loC, hiC, pts_all)
print(f"[SSA] chi2 {c:.2f} / {len(pts_all) - 4} dof (nominal p = {pchi2(c, len(pts_all) - 4):.3f}); nu_p(2022) {q[1]:.2f} GHz (tau = 1 frequency), F_p(2022) {q[0]:.2f} mJy = S(nu_p); "
      f"F_p decade time {q[2]:.1f} yr (at the 200-yr bound), nu_p decade time {q[3]:.1f} yr")
xs = [1 + i * 1e-5 for i in range(30000)]; fx = [x ** 2.5 * (1 - math.exp(-x ** -3.5)) for x in xs]
imax = max(range(len(xs)), key=lambda i: fx[i]); XMAX, FMAX = xs[imax], 1.582 * fx[imax]
print(f"[SSA] spectral maximum of the eq.-1 shape: {XMAX:.4f} nu_p, {FMAX:.4f} F_p")
for t_ in (2020.7, 2022.0, 2024.0, 2025.8):
    nup = q[1] * 10 ** (-(t_ - 2022) / q[3]); Fp = q[0] * 10 ** (-(t_ - 2022) / q[2])
    print(f"[SSA]   {t_}: nu_p {nup:.2f} GHz, F_p {Fp:.2f} mJy; spectral maximum {XMAX * nup:.2f} GHz at {FMAX * Fp:.2f} mJy")
print(f"[SSA] backward extrapolation to 2017.75 at 3 GHz: {mC(q, 2017.75, 3.0):.2f} mJy vs the 2017 measurement {S['VLASS1.1']:.2f} +- {R['VLASS1.1']:.2f} -> the smooth model applies only after onset")
for lab, m, key in (("A", mA, "A"), ("B", mB, "B")):
    M = CTX["alternative_models"][key]
    qf, cf = lm_fit(m, list(map(float, M["start"])), M["bounds"][0], M["bounds"][1], pts_all)
    print(f"[model {lab}: {M['desc']}] refit chi2 {cf:.2f} / 4; at recorded parameters {chi2(m, M['recorded_params'], pts_all):.2f}")
qa = CTX["alternative_models"]["A"]["recorded_params"]
print(f"[model A] its steady component is {qa[0] * (3 / 1.4) ** -0.7:.2f} mJy at 3 GHz vs the 2017 3 x rms sensitivity threshold {lim:.2f} mJy (excludes this model component if compact and steady at this position; extended emission can be resolved out)")
drop = [p for p in pts_all if p[4] != "SB35223_2022-01-03_1655MHz"]
for lab, m, st0, lo_, hi_ in (("C", mC, SM["start"], loC, hiC), ("A", mA, CTX["alternative_models"]["A"]["start"], *CTX["alternative_models"]["A"]["bounds"]),
                              ("B", mB, CTX["alternative_models"]["B"]["start"], *CTX["alternative_models"]["B"]["bounds"])):
    qd, cd = lm_fit(m, list(map(float, st0)), lo_, hi_, drop)
    print(f"[blend sensitivity] without SB35223 (1.66 GHz, possibly blended with the quasar candidate): model {lab} chi2 {cd:.2f} / {len(drop) - 4}")
DL344 = dl_mpc(**{"H0": CTX["cosmologies"]["for_SSA_344_Mpc"]["H0"], "Om": CTX["cosmologies"]["for_SSA_344_Mpc"]["Omega_m"], "OL": CTX["cosmologies"]["for_SSA_344_Mpc"]["Omega_L"]})
DL333 = dl_mpc(**{"H0": CTX["cosmologies"]["for_333_Mpc"]["H0"], "Om": CTX["cosmologies"]["for_333_Mpc"]["Omega_m"], "OL": CTX["cosmologies"]["for_333_Mpc"]["Omega_L"]})
print(f"[distance] D_L {DL344:.1f} Mpc (H0 67.7, Om 0.31) and {DL333:.1f} Mpc (H0 70, Om 0.3)")
Rf = lambda Fp, nup: 4.0e14 * Fp ** (9 / 19) * DL344 ** (18 / 19) * (nup / 5.0) ** -1
R22 = Rf(q[0], q[1]); R22max = Rf(FMAX * q[0], XMAX * q[1])
print(f"[SSA radius] 2022.0: {R22:.3e} cm with eq.-1 (nu_p, F_p); {R22max:.3e} cm with the spectral maximum")
for t0 in SM["illustrative_onsets"]:
    dt = (2022.0 - t0) * 3.156e7
    print(f"[SSA speed, illustrative] onset {t0}: R/dt = {R22 / dt / 3e10:.2f}c observer frame, {R22 / (dt / (1 + z)) / 3e10:.2f}c source frame (age corrected only)")
t1 = 2020.713; R1 = Rf(q[0] * 10 ** (-(t1 - 2022) / q[2]), q[1] * 10 ** (-(t1 - 2022) / q[3]))
dRdt = (Rf(q[0] * 10 ** (-0.01 / q[2]), q[1] * 10 ** (-0.01 / q[3])) - Rf(q[0] * 10 ** (0.01 / q[2]), q[1] * 10 ** (0.01 / q[3]))) / (0.02 * 3.156e7) / 3e10
print(f"[SSA] instantaneous dR/dt of the smooth fit at 2022.0: {dRdt:.2f}c (observer time). The radius uses observed F_p and nu_p directly; "
      f"using emitted frequency and the emitted-frequency luminosity convention would multiply R by (1+z)^(-28/19) = {(1 + z) ** (-28 / 19):.3f}")
print(f"[SSA consistency] model R at the first detection ({t1}) = {R1:.2e} cm; reaching it from an onset at 2020.5 needs {R1 / ((t1 - 2020.5) * 3.156e7) / 3e10:.2f}c, "
      f"so onsets that late are inconsistent with simple expansion and are not quoted")
T_TEST = 2027.0
nup_t, Fp_t = q[1] * 10 ** (-(T_TEST - 2022) / q[3]), q[0] * 10 ** (-(T_TEST - 2022) / q[2])
print(f"[extrapolation {T_TEST}] nu_p {nup_t:.2f} GHz; spectral maximum {XMAX * nup_t:.2f} GHz at {FMAX * Fp_t:.2f} mJy; S = "
      + ", ".join(f"{nu} GHz: {mC(q, T_TEST, nu):.2f}" for nu in (0.4, 0.65, 1.5, 3.0, 6.0, 10.0)) + f" mJy; slope(3-10 GHz) {math.log(mC(q, T_TEST, 10.0) / mC(q, T_TEST, 3.0)) / math.log(10 / 3):+.2f}")

print("== Luminosity (assuming association with the galaxy, L_nu = 4 pi D_L^2 S / (1+z) at D_L = 333 Mpc; refers to the emitted frequency (1+z) nu_obs; inputs are pipeline/catalogue fluxes)")
Dcm = H["D_L_Mpc_used_for_luminosity_and_absolute_mag"] * 3.0857e24
scale = 4 * math.pi * Dcm ** 2 * 1e-26 / (1 + z) / 1e29
vl = CTX["vlass_pipeline_difference_fluxes_mJy"]["VLASS2.1"]
rh = CTX["racs_catalogue_values"]["RACS-high_2022-01-03_1655MHz"]
print(f"[luminosity] VLASS 2020 difference flux {vl} mJy (superseded, no separate error), 3 GHz (emitted {3*(1+z):.2f} GHz): {scale*vl:.2f}e29 erg/s/Hz")
print(f"[luminosity] RACS-high catalogue peak {rh['peak_mJy']} +- {rh['peak_err_mJy']} mJy at 1.655 GHz (emitted {1.655*(1+z):.2f} GHz): "
      f"({scale*rh['peak_mJy']:.2f} +- {scale*rh['peak_err_mJy']:.2f})e29 erg/s/Hz before blending uncertainty")

print("== ATLAS (server difference-image forced photometry, nightly weighted means after cuts)")
G = rd("atlas_nightly.csv")
snr = [(float(r["flux_uJy"]) / float(r["err_uJy"]), r) for r in G]
print(f"[ATLAS] {len(G)} night-band means from {sum(int(r['n_exp']) for r in G)} exposures; |S/N| >= 5: "
      + "; ".join(f"MJD {r['night_mjd']} {r['band']} {s:+.2f} sigma" for s, r in snr if abs(s) >= 5))
ex = CTX["atlas"]["night_60375_o_exposures_uJy"][:2]
w = [1 / e_ ** 2 for _, e_ in ex]; m_ = sum(wi * f for wi, (f, _) in zip(w, ex)) / sum(w)
print(f"[ATLAS] MJD 60375 o without the 149 uJy exposure: {m_:.1f} +- {1 / math.sqrt(sum(w)):.1f} uJy ({m_ * math.sqrt(sum(w)):.2f} sigma)")
mu = 5 * math.log10(H["D_L_Mpc_used_for_luminosity_and_absolute_mag"] * 1e5)
for Fb in "co":
    lims = sorted(-2.5 * math.log10(5 * float(r["err_uJy"]) * 1e-6 / 3631) for r in G if r["band"] == Fb)
    print(f"[ATLAS] {Fb}: {len(lims)} nights, median nominal 5-sigma depth {st.median(lims):.2f} AB (minus mu {mu:.2f}: {st.median(lims) - mu:.2f})")
    yrs = {}
    for r in G:
        if r["band"] != Fb: continue
        y = (datetime.date(1858, 11, 17) + datetime.timedelta(days=int(r["night_mjd"]))).year; wv = float(r["err_uJy"]) ** -2
        yrs.setdefault(y, [0.0, 0.0]); yrs[y][0] += wv * float(r["flux_uJy"]); yrs[y][1] += wv
    omitted = [r for r in G if r["band"] == Fb and int(r["night_mjd"]) < (datetime.date(2016,1,1)-datetime.date(1858,11,17)).days]
    print(f"[ATLAS] {Fb}: excluded 2015 exposures {sum(int(r['n_exp']) for r in omitted)} on {len(omitted)} nights")
    ym = {y: (v[0] / v[1], v[1] ** -0.5) for y, v in yrs.items() if 2016 <= y <= 2026}
    wsum = sum(1 / e_ ** 2 for _, e_ in ym.values()); mean = sum(m / e_ ** 2 for m, e_ in ym.values()) / wsum
    chi = sum(((m - mean) / e_) ** 2 for m, e_ in ym.values())
    def comb(ys):
        ww = sum(ym[y][1] ** -2 for y in ys); return sum(ym[y][0] * ym[y][1] ** -2 for y in ys) / ww, ww ** -0.5
    a1, e1 = comb((2020, 2021)); a0, e0_ = comb((2018, 2019))
    print(f"[ATLAS] {Fb}: calendar-year means 2016-2026 vs constant chi2 {chi:.2f} / {len(ym) - 1}; (2020-21) - (2018-19) = {a1 - a0:+.2f} +- {math.hypot(e1, e0_):.2f} uJy")
nights = sorted(set(int(r["night_mjd"]) for r in G))
gaps = [(a_, b_) for a_, b_ in zip(nights, nights[1:]) if b_ - a_ > 60 and b_ > 58027 and a_ < 59109]
print(f"[ATLAS] gaps > 60 d between observed nights that intersect the onset window 2017-10-01 to 2020-09-17 (MJD 58027-59109): "
      + "; ".join(f"MJD {a_}-{b_} ({b_ - a_} d; {'wholly inside' if a_ >= 58027 and b_ <= 59109 else 'overlaps'}, {min(b_, 59109) - max(a_, 58027)} d inside)" for a_, b_ in gaps))

print("== NEOWISE (blend of host + quasar candidate + radio position; 6\" PSF)")
NE = rd("neowise_target_exposures.csv")
def good(r):
    return (int(r["qual_frame"]) > 0 and float(r["qi_fact"]) >= 0.9 and float(r["saa_sep"]) > 5 and r["moon_masked"].strip() == "00"
            and r["cc_flags"].strip() == "0000" and int(r["nb"]) == 1 and int(r["na"]) == 0 and r["w1mpro"].strip())
gN = sorted([r for r in NE if good(r)], key=lambda r: float(r["mjd"]))
print(f"[NEOWISE] {len(NE)} exposures, {len(gN)} after cuts; W2 magnitudes without an error (censored): "
      + ", ".join(f"MJD {float(r['mjd']):.2f} (snr {r['w2snr']})" for r in gN if r["w2mpro"].strip() and not r["w2sigmpro"].strip()))
seasons, cur = [], [gN[0]]
for x_, y_ in zip(gN, gN[1:]):
    if float(y_["mjd"]) - float(x_["mjd"]) > 100: seasons.append(cur); cur = []
    cur.append(y_)
seasons.append(cur)
F0 = {"w1": 309.54, "w2": 171.787}; NU = {"w1": 2.998e14 / 3.368, "w2": 2.998e14 / 4.618}
for drop_c in (False, True):
    for b in ("w1", "w2"):
        Sx = []
        for s_ in seasons:
            f = [10 ** (-0.4 * float(r[b + "mpro"])) for r in s_ if r[b + "mpro"].strip() and (r[b + "sigmpro"].strip() or not drop_c)]
            mu_ = st.mean(f); Sx.append((st.mean(float(r["mjd"]) for r in s_), -2.5 * math.log10(mu_), 1.0857 * st.stdev(f) / math.sqrt(len(f)) / mu_))
        if drop_c and b == "w2":
            avg = sum(m / e**2 for _, m, e in Sx) / sum(1 / e**2 for _, m, e in Sx)
            chi = sum(((m - avg) / e)**2 for _, m, e in Sx)
            dof = len(Sx) - 1
            print(f"[NEOWISE] W2 inverse-variance constant fit to {len(Sx)} corrected seasonal magnitudes: chi2 {chi:.2f}/{dof}, nominal p {pchi2(chi, dof):.3f}")
        pre = [x for x in Sx if x[0] < 58027]; wts = [1 / x[2] ** 2 for x in pre]
        base = sum(wi * x[1] for wi, x in zip(wts, pre)) / sum(wts); eb = sum(wts) ** -0.5; fb = F0[b] * 10 ** (-0.4 * base)
        L = [(max(F0[b] * 10 ** (-0.4 * mg) - fb, 0) + 3 * math.hypot(F0[b] * 10 ** (-0.4 * mg) * e_ / 1.0857, fb * eb / 1.0857)) * 1e-23 * 4 * math.pi * Dcm ** 2 * NU[b]
             for mj, mg, e_ in Sx if mj >= 58027]
        par = ""
        if not drop_c:
            pub = rd(f"neowise_{b}_limits.csv")
            dates = [(datetime.date(1858, 11, 17) + datetime.timedelta(days=int(mj))).isoformat()
                     for mj, _, _ in Sx if mj >= 58027]
            if [r["date"] for r in pub] != dates:
                raise ValueError(f"{b} original season dates/count mismatch")
            differences = [abs(x / float(r["nuLnu_3sig"]) - 1) for x, r in zip(L, pub)]
            if not all(delta < 1e-10 for delta in differences):
                raise ValueError(f"{b} original seasonal limits mismatch")
            par = f"; parity vs neowise_{b}_limits.csv: {len(pub)} dates, max relative difference {max(differences):.1e}"
        print(f"[NEOWISE] {b.upper()} {'censored rows dropped' if drop_c else 'original analysis'}: {len(Sx)} seasons, baseline {base:.3f}; max 3-sigma limit on blended excess {max(L):.3e} erg/s{par}")
def cen(w0, w1_):
    xs = [r for r in gN if w0 <= float(r["mjd"]) < w1_]
    ra = [float(r["ra"]) for r in xs]; de = [float(r["dec"]) for r in xs]
    return st.mean(ra), st.mean(de), st.stdev(ra) / math.sqrt(len(ra)), st.stdev(de) / math.sqrt(len(de))
a0_, d0_, ea0, ed0 = cen(0, 58027); a1_, d1_, ea1, ed1 = cen(58285, 59400); cd_ = math.cos(math.radians(d0_))
print(f"[NEOWISE] blend centroid shift MJD [58285,59400) minus [0,58027): E {(a1_ - a0_) * cd_ * 3600:+.2f} +- {math.hypot(ea0, ea1) * cd_ * 3600:.2f}\", "
      f"N {(d1_ - d0_) * 3600:+.2f} +- {math.hypot(ed0, ed1) * 3600:.2f}\" (the radio position lies 0.80\" E and 2.42\" N of the AllWISE blend position)")
def toff(b, w0, w1_):
    def wm(a_, b_):
        f = [10 ** (-0.4 * float(r[b + "mpro"])) for r in gN if a_ <= float(r["mjd"]) < b_ and r[b + "mpro"].strip() and r[b + "sigmpro"].strip()]
        return st.mean(f), st.stdev(f) / math.sqrt(len(f))
    m0, e0 = wm(0, 58027); m1, e1 = wm(w0, w1_)
    return -2.5 * math.log10(m1 / m0), 1.0857 * math.hypot(e1 / m1, e0 / m0)
for b in ("w1", "w2"):
    print(f"[NEOWISE target, recomputed] {b.upper()} window minus pre-MJD-58027 (magnitudes without an error dropped): "
          + "; ".join(f"[{w0},{w1_}) {d:+.4f} +- {e:.4f} ({abs(d) / e:.2f} sigma nominal)" for w0, w1_ in ((58285, 59400), (58284, 59400), (58100, 59400)) for d, e in [toff(b, w0, w1_)]))
    late, late_err = toff(b, 59549, math.inf)
    print(f"[NEOWISE] {b.upper()} MJD >=59549 minus pre-58027: {late:+.3f} +- {late_err:.3f} mag")
FC = rd("neowise_field_control_v2.csv"); tgt = FC[0]; fld = FC[1:]
for b in ("w1", "w2"):
    ds = [float(r[f"d_{b}_bright_minus_pre"]) for r in fld if r[f"d_{b}_bright_minus_pre"]]
    td = float(tgt[f"d_{b}_bright_minus_pre"])
    if any(abs(x-y) > 0.00005 for x, y in zip(toff(b, 58285, 59400), (td, float(tgt[f"e_d_{b}"])))):
        raise ValueError(f"{b} target differs from field table beyond rounding")
    print(f"[NEOWISE field control, precomputed table; exact IDs, error-less magnitudes dropped on both sides] {b.upper()}: target [58285,59400) - pre {td:+.4f} +- {float(tgt[f'e_d_{b}']):.4f} mag; "
          f"{len(ds)} field sources, median {st.median(ds):+.4f}, stdev {st.stdev(ds):.3f}; target minus field median {td - st.median(ds):+.3f}; offset <= target: {sum(d <= td for d in ds)} of {len(ds)}")

print("== Host spectrum (SDSS 2006-02-28 nuclear fibre; MPA-JHU)")
h = rd("sdss_host_lines.csv")[0]
fl = lambda k: float(h[k])
print(f"[host] log [NII]/Ha {math.log10(fl('nii_6584_flux') / fl('h_alpha_flux')):+.3f} +- {math.hypot(fl('nii_6584_flux_err') / fl('nii_6584_flux'), fl('h_alpha_flux_err') / fl('h_alpha_flux')) / math.log(10):.3f}, "
      f"log [OIII]/Hb {math.log10(fl('oiii_5007_flux') / fl('h_beta_flux')):+.3f} +- {math.hypot(fl('oiii_5007_flux_err') / fl('oiii_5007_flux'), fl('h_beta_flux_err') / fl('h_beta_flux')) / math.log(10):.3f}; "
      f"BPT class {h['bptclass']}; median M* {10 ** fl('lgm_tot_p50'):.2e} Msun, SFR {10 ** fl('sfr_tot_p50'):.2f} Msun/yr")
