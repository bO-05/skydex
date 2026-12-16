"""Recompute the headline numbers of the SN 2015bi ASKAP follow-up from the tables in this folder.
Python standard library only; runs standalone from any directory:  python3 -I verify.py
Inputs (this folder): askap_measurements.csv, parent_vlass_sn2015bi.csv (the parent finding's VLASS values for
SN 2015bi, J. West-Roberts, bundled with attribution), racs_catalogue_limits.csv, remeasure_2026-12-15.csv,
two_component_fit.csv, blank_position_null.csv, positions.csv. If the full Skydex repository is present, the bundled
parent values are also cross-checked against the parent's own lightcurves.csv (optional).
Scope: arithmetic on the bundled tables and comparison with the values quoted in the write-up; exits with status 1
if any check fails. It does not redo the image measurements (askap_forced.py and two_component_fit.py need the CASDA
cutout) or the queries: the CSV files are summaries of the catalogue and archive queries, and
known_check_2026-12-15.json is the prior-report search log."""
import csv, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FAILS = []


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def check(label, value, quoted, tol):
    ok = abs(value - quoted) <= tol
    if not ok:
        FAILS.append(label)
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}: computed {value:.4g}, quoted {quoted}")


def alpha(s1, nu1, s2, nu2):
    return math.log(s1 / s2) / math.log(nu1 / nu2)


def sep(r1, d1, r2, d2):
    r1, d1, r2, d2 = map(math.radians, (r1, d1, r2, d2))
    c = math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(r1 - r2)
    return math.degrees(math.acos(min(1.0, c))) * 3600


A = rows("askap_measurements.csv")[0]
S, sig, nu = float(A["S_fixed_mJy"]), float(A["sigma_mJy"]), float(A["freq_mhz"])
print("1. ASKAP measurement (as recorded)")
check("flux density S (mJy)", S, 2.922, 0.0005)
check("statistical sigma (mJy)", sig, 0.220, 0.0005)
check("S/N", S / sig, 13.3, 0.05)

print("2. Parent's VLASS values (bundled)")
V = rows("parent_vlass_sn2015bi.csv")
for r in V:
    print(f"  {r['survey']} {r['date_obs']}: value {r['value_mJy']} +/- {r['err_mJy']} (limit={r['is_upper_limit']}), forced peak {r['forced_peak_mJy']} ({r['forced_snr']} sigma)")
parent_lc = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "code", "vlass-late-time-tde-and-supernova-rebrightenings", "lightcurves.csv"))
if os.path.isfile(parent_lc):
    with open(parent_lc, newline="") as f:
        P = [r for r in csv.DictReader(f) if r["object"] == "SN 2015bi" and r["survey"].startswith("VLASS")]
    same = sorted((r["date_obs"], float(r["value"]), float(r["err"])) for r in P) == sorted((r["date_obs"], float(r["value_mJy"]), float(r["err_mJy"])) for r in V)
    print(f"  cross-check against the parent's lightcurves.csv: {'identical' if same else 'DIFFERENT'}")
    if not same:
        FAILS.append("parent cross-check")
else:
    print("  (parent lightcurves.csv not found next to this folder; using the bundled copy only)")
det = [r for r in V if r["is_upper_limit"] == "false"]
vm = sum(float(r["value_mJy"]) for r in det) / len(det)
ve = math.sqrt(sum(float(r["err_mJy"]) ** 2 for r in det)) / len(det)
check("unweighted mean of the two VLASS detections (mJy)", vm, 1.41, 0.0005)

print("3. Two-point index (non-simultaneous; 21.8 and 8.8 months between epochs)")
a_par = alpha(S, nu, vm, 3000.0)
sa = math.hypot(sig / S, ve / vm) / math.log(3000.0 / nu)
check("alpha with the parent's 1.41 mJy", a_par, -0.93, 0.005)
check("its statistical error", sa, 0.13, 0.005)
# our own VLASS value: derived from the stamp photometry of epochs 3.1 and 4.1 (vlass_ours_at_position.csv), mean rounded to 0.01 mJy
O = {r["epoch"]: r for r in rows("vlass_ours_at_position.csv")}
late = [O["VLASS3.1"], O["VLASS4.1"]]
sv_raw = sum(float(r["flux_mJy_beam"]) for r in late) / 2
sv = round(sv_raw, 2)
esv = math.hypot(*[float(r["rms_mJy_beam"]) for r in late]) / 2
check("our VLASS 3 GHz mean of epochs 3.1 and 4.1, rounded (mJy)", sv, float(A["vlass_3ghz_ours_mJy"]), 1e-9)
check("its statistical error (mJy)", esv, 0.0992, 0.0005)
a_ours = alpha(S, nu, sv, 3000.0)
check("alpha with our own VLASS mean rounded to 1.38 mJy", a_ours, -0.95, 0.006)
check("its statistical error", math.hypot(sig / S, esv / sv) / math.log(3000.0 / nu), 0.13, 0.005)
check("alpha with the unrounded mean", alpha(S, nu, sv_raw, 3000.0), -0.959, 0.0005)
for f in (0.10, -0.10, 0.15, -0.15):
    print(f"  alpha shift for a {f:+.0%} flux-scale error in one band: {abs(math.log(1 + f)) / math.log(3000.0 / nu):.3f}")

print("4. RACS catalogue depths and the nominal same-band contrast")
L = {r["survey"]: r for r in rows("racs_catalogue_limits.csv")}
for k, r in L.items():
    d5 = 5 * float(r["median_local_noise_mJy"])
    check(f"{k} nominal 5-sigma depth = 5 x median noise of {r['n_components_within_10arcmin']} components (mJy)", d5, float(r["limit_5sigma_mJy"]), 0.005)
mid = 5 * float(L["RACS-mid"]["median_local_noise_mJy"])
check("2024 flux / RACS-mid 2021 nominal depth", S / mid, 2.8, 0.05)
check("nominal contrast S - depth (mJy)", S - mid, 1.88, 0.005)
print(f"  same contrast at S - 1 sigma: {S - sig - mid:.2f} mJy (threshold held fixed)")

print("5. Conditional benchmarks and extrapolations (all assume a single power law and the Dec 2024 flux)")
for r, q in zip([r for r in V if r["is_upper_limit"] == "true"], (-2.624, -2.460)):
    check(f"steady-source benchmark (approximate crossing): alpha that keeps 2.92 mJy at 1.37 GHz at the parent's {r['survey']} 3-sigma value {r['value_mJy']} mJy", alpha(S, nu, float(r["value_mJy"]), 3000.0), q, 0.0005)
check("3 GHz flux predicted by exactly alpha = -2.62 (mJy)", S * (3000.0 / nu) ** -2.62, 0.373, 0.0005)
th = vm * (nu / 3000.0) ** -0.1
z = (S - th) / math.hypot(sig, ve * th / vm)
check("flat thermal (alpha = -0.1) prediction at 1.37 GHz (mJy)", th, 1.53, 0.005)
check("its 1-sigma statistical error (mJy)", ve * th / vm, 0.11, 0.005)
check("excess over it in sigma (steady 3 GHz, independent errors)", z, 5.7, 0.05)
a_o = alpha(S, nu, sv, 3000.0)
check("alpha used for the extrapolations (our rounded VLASS mean)", a_o, -0.955, 0.0005)
# joint propagation: S(nu) = S_A^(1-t) * S_V^t with t = ln(nu/nu_A)/ln(3000/nu_A); sv and esv derived above from vlass_ours_at_position.csv
for k, f, q, qe in (("RACS-high 1655.49 MHz", 1655.49, 2.43, 0.14), ("RACS-low2 887.49 MHz", 887.49, 4.42, 0.54), ("RACS-low3 943.49 MHz", 943.49, 4.16, 0.48)):
    t = math.log(f / nu) / math.log(3000.0 / nu)
    pred = S * (f / nu) ** a_o
    err = pred * math.hypot((1 - t) * sig / S, t * esv / sv)
    check(f"{k} flux if already at the Dec 2024 level with alpha -0.955 (mJy)", pred, q, 0.006)
    check(f"{k} 1-sigma statistical error (mJy)", err, qe, 0.006)

print("6. Proposed matched-epoch test (assumptions: 0.05 mJy rms per band, 5% calibration per band)")
cal = math.sqrt(2) * math.log(1.05) / math.log(3000.0 / nu)  # independent log-scale errors of ln(1.05) in each band
check("calibration term of the index error", cal, 0.088, 0.0005)
for lab, s137, s3, q_st, q_tot in (("synchrotron-like fluxes 2.9 / 1.4 mJy", 2.9, 1.4, 0.050, 0.101), ("thermal-like fluxes 1.5 / 1.4 mJy", 1.5, 1.4, 0.062, 0.108)):
    st = math.hypot(0.05 / s137, 0.05 / s3) / math.log(3000.0 / nu)
    tot = math.hypot(st, cal)
    check(f"{lab}: statistical index error", st, q_st, 0.0005)
    check(f"{lab}: total index error", tot, q_tot, 0.0005)
    print(f"    cuts alpha < -0.1 - 3 sigma = {-0.1 - 3 * tot:.2f} (rejects pure thermal); alpha > -0.5 + 3 sigma = {-0.5 + 3 * tot:.2f} (rejects pure thin synchrotron)")

print("7. Inferred luminosity (adopted D_L bracket; isotropic; all flux from the SN; no K correction)")
for dm, q in ((69.0, 1.66e28), (70.0, 1.71e28)):
    d = dm * 3.0857e24
    check(f"L_nu at {dm:.0f} Mpc (erg/s/Hz)", 4 * math.pi * d * d * S * 1e-26, q, 0.006e28)

print("8. Same-image re-measurement (remeasure_2026-12-15.csv)")
R = [r for r in rows("remeasure_2026-12-15.csv") if r["kind"].startswith("flux")]
vals = [float(r["remeasured_value"]) for r in R]
check("lowest of the flux/peak values (mJy)", min(vals), 2.900, 0.0005)
check("highest of the flux/peak values (mJy)", max(vals), 2.994, 0.0005)
check(f"largest departure from 2.922 in units of the original sigma ({len(vals)} values)", max(abs(v - S) for v in vals) / sig, 0.33, 0.005)

print("9. Two-component fit (two_component_fit.csv)")
T = {r["second_component"]: r for r in rows("two_component_fit.csv")}
t = T["VV 839 nucleus proxy (NED preferred; WISE position)"]
check("two-component: flux at the radio position (mJy)", float(t["S_at_vlass_position_mJy"]), 2.84, 0.005)
check("two-component: flux at the NED nucleus proxy (mJy)", float(t["S_second_mJy"]), 0.12, 0.005)
check("two-component: residual rms, nucleus-only model (mJy/beam)", float(t["residual_rms_second_only_mJy_beam"]), 0.44, 0.005)
for r in rows("two_component_fit.csv"):
    if r["S_second_mJy"]:
        print(f"  with {r['second_component']} ({r['sep_from_vlass_arcsec']} arcsec): {r['S_at_vlass_position_mJy']} +/- {r['err_mJy']} mJy at the radio position, "
              f"{r['S_second_mJy']} +/- {r['err_second_mJy']} mJy at the second position (corr {r['amplitude_correlation']}); residual rms two-comp {r['residual_rms_two_component_mJy_beam']} vs second-only {r['residual_rms_second_only_mJy_beam']} mJy/beam")
    else:
        print(f"  single beam at the radio position: {r['S_at_vlass_position_mJy']} mJy, residual rms {r['residual_rms_two_component_mJy_beam']} mJy/beam")

print("10. Blank-position null (blank_position_null.csv)")
B = {r["quantity"]: r["value"] for r in rows("blank_position_null.csv")}
check("blank fits reaching 5 x the blank scatter", float(B["n_blank_fits_with_abs_ge_5_scale"]), 0, 0)
check("number of blank positions", float(B["n_positions"]), 22374, 0)
check("blank-fit scatter (mJy)", float(B["mad_scale_blank_fit"]), 0.224, 0.0005)
check("largest blank fit in units of the scatter", float(B["max_abs_blank_fit_over_scale"]), 3.3, 0.05)
check("target in units of the blank scatter", float(B["target_fit_over_scale"]), 13.1, 0.05)
check("target / scatter recomputed from askap_measurements.csv", S / float(B["mad_scale_blank_fit"]), float(B["target_fit_over_scale"]), 0.005)
print(f"  {B['n_blank_fits_with_abs_ge_5_scale']} of {B['n_positions']} blank fits reach 5 x {B['mad_scale_blank_fit']} mJy (max {B['max_abs_blank_fit_over_scale']}); target {B['target_fit_over_scale']}")

print("11. Offsets (positions.csv)")
Pz = {r["label"]: (float(r["ra_deg"]), float(r["dec_deg"])) for r in rows("positions.csv")}
rp = Pz["VLASS radio position (ours)"]
for k, q in (("ASKAP forced-photometry target position", 0.29), ("SN 2015bi (parent finding)", 0.23), ("SN 2015bi (SIMBAD)", 0.45),
             ("SN 2015bi (NED)", 0.46), ("VV 839 nucleus proxy (NED preferred; WISE position)", 3.65),
             ("VV 839 nucleus proxy (our host query centre)", 4.10), ("SDSS J143215.49+261927.0 (SIMBAD)", 5.42)):
    check(f"VLASS radio position -> {k} (arcsec)", sep(*rp, *Pz[k]), q, 0.005)
check("parent SN position -> VV 839 nucleus proxy (NED preferred; WISE position) (arcsec)", sep(*Pz["SN 2015bi (parent finding)"], *Pz["VV 839 nucleus proxy (NED preferred; WISE position)"]), 3.88, 0.005)
check("parent SN position -> SDSS J143215.49+261927.0 (arcsec)", sep(*Pz["SN 2015bi (parent finding)"], *Pz["SDSS J143215.49+261927.0 (SIMBAD)"]), 5.20, 0.005)

print("12. Our own VLASS values at the position (vlass_ours_at_position.csv)")
for r in rows("vlass_ours_at_position.csv"):
    print(f"  {r['epoch']} {r['date']}: stamp {r['flux_mJy_beam']} +/- {r['rms_mJy_beam']} mJy/beam ({r['snr']} sigma); search-stage {r['search_stage_flux_mJy_beam']}; off-position fraction p_off = {r['p_off']}")

print("\nALL CHECKS PASS" if not FAILS else f"\nFAILED ({len(FAILS)}): {FAILS}")
sys.exit(1 if FAILS else 0)
