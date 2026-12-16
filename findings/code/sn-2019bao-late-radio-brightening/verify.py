"""Recompute selected numbers of the SN 2019bao late-radio entry from the bundled tables (standard library only).
Run from the repository root:  python3 -I findings/code/sn-2019bao-late-radio-brightening/verify.py
Covers: per-epoch S/N and ages; the ASKAP baseline, the sustained 2026 level and rise, the May 2026 excursion; the field-source
flux-scale check; the apparent 0.94-3 GHz index; distance, separations, luminosities; illustrative (sensitivity) sizes;
the ASKAP image inventory counts; the dates of the published AMI-LA limits.
Fixed inputs that are assumptions are set in the PARAMETERS block."""
import csv, datetime as dt, json, math, os, statistics as st
from collections import Counter

# PARAMETERS (assumptions, stated in the entry)
Z, H0, OM = 0.011885, 70.0, 0.3            # redshift (SIMBAD, from ATel 12546); flat LCDM
T_REF = dt.date(2019, 2, 25)                 # ZTF discovery report date; ages are observer-frame years since this date
FLUX_SCALE_FRAC = 0.10                       # adopted VLASS Quick Look flux-scale systematic
SSA_EXAMPLES = [(3.0, 4.0), (2.0, 4.0), (1.0, 4.0)]   # sensitivity tests: assumed (peak GHz, peak mJy)
COAST_KMS = 1.0e4                            # one illustrative free-expansion speed
THICK, THIN = 2.5, -1.0                      # assumed single-zone optically thick / thin indices

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(HERE, f))))
LC, NUC, ALT = rd("radio_lightcurve.csv"), rd("vlass_nucleus.csv"), rd("vlass_alt_reductions.csv")
LIM, POS, INV, NEW = rd("early_limits_sfaradi2025.csv"), rd("positions.csv"), rd("askap_image_inventory.csv"), rd("askap_new_epochs_2026-12-15.csv")
T1 = rd("sfaradi2025_table1_sn2019bao.csv")[0]
T_EXP_SFARADI = dt.date(int(T1["explosion_year_UT"]), int(T1["explosion_month_UT"]), int(T1["explosion_day_UT"]))  # their Table 1
FIELD = json.load(open(os.path.join(HERE, "field_sources_15arcmin.json")))
S = lambda r: float(r["S_at_position_mJy_per_beam"]); E = lambda r: float(r["rms_mJy_per_beam"]); NU = lambda r: float(r["freq_MHz"])
age = lambda d: (dt.date.fromisoformat(d) - T_REF).days / 365.25
def decyear(d):
    d = dt.date.fromisoformat(d); y0 = dt.date(d.year, 1, 1); n = (dt.date(d.year + 1, 1, 1) - y0).days
    return d.year + ((d - y0).days + 0.5) / n
sel = lambda **kw: sorted([r for r in LC if all(r[k] == v for k, v in kw.items())], key=lambda r: r["date"])
def wmean(rows):
    w = [1 / E(r) ** 2 for r in rows]; return sum(wi * S(r) for wi, r in zip(w, rows)) / sum(w), 1 / math.sqrt(sum(w))
def diff(a, b):  # (value, error) pairs; independent errors assumed
    d, e = a[0] - b[0], math.hypot(a[1], b[1]); return d, e, d / e

print("== Values at the position (mJy/beam); S/N = value / image rms (formal, independent-noise assumption)")
for r in LC:
    print(f"  {r['date']}  {r['instrument']:<17} {r['freq_MHz']:>6} MHz  {S(r):7.3f} +- {E(r):.3f}  S/N {S(r)/E(r):6.2f}"
          f"  age {age(r['date']):5.2f} yr  x={decyear(r['date']):.3f}  [{r['role']}]")
cube = lambda r: r["epoch_or_product"].split()[-1]
for n in NEW:
    if not n["value_at_position_mJy_per_beam"]: print(f"  cube {n['cube']} ({n['date_obs_utc']}): not measurable"); continue
    r = [x for x in LC if cube(x) == n["cube"]][0]
    assert abs(S(r) - float(n["value_at_position_mJy_per_beam"])) < 1e-9 and abs(E(r) - float(n["rms_mJy_per_beam"])) < 1e-9
print("  (new-epoch rows match askap_new_epochs_2026-12-15.csv)")
print(f"== VLASS at the UGC 5687 centre: max {max(float(r['S_at_UGC5687_centre_mJy_per_beam']) for r in NUC)} mJy/beam, "
      f"max S/N {max(float(r['S_at_UGC5687_centre_mJy_per_beam'])/float(r['rms_mJy_per_beam']) for r in NUC):.2f}")

base, inter = sel(role="baseline"), sel(role="interim"); late, may = sel(role="late"), sel(role="late-may")[0]
emu = sel(role="emu"); v4 = sel(role="vlass-detection")[0]; v3 = [r for r in LC if r["epoch_or_product"].startswith("VLASS3.1")][0]
B, I, L = wmean(base), wmean(inter), wmean(late)
print(f"== ASKAP VAST 887.5 MHz (formal errors, image noise only)")
print(f"   baseline ({', '.join(r['date'] for r in base)}): {B[0]:.3f} +- {B[1]:.3f} mJy/beam")
print(f"   interim ({inter[0]['date']} -> {inter[-1]['date']}, {len(inter)} epochs): {I[0]:.3f} +- {I[1]:.3f}")
print(f"   2026 sustained level ({', '.join(r['date'] for r in late)}; May excluded): {L[0]:.3f} +- {L[1]:.3f}")
d = diff(L, B); print(f"   SUSTAINED RISE (sustained level minus baseline): {d[0]:.3f} +- {d[1]:.3f} = {d[2]:.2f} sigma")
for drop in base:
    bb = wmean([r for r in base if r is not drop]); print(f"     dropping baseline {drop['date']}: {diff(L, bb)[2]:.2f} sigma")
for drop in late:
    ll = wmean([r for r in late if r is not drop]); print(f"     dropping late {drop['date']}: {diff(ll, B)[2]:.2f} sigma")
span = (dt.date.fromisoformat(late[-1]["date"]) - dt.date.fromisoformat(late[0]["date"])).days
gaps = [(dt.date.fromisoformat(b["date"]) - dt.date.fromisoformat(a["date"])).days for a, b in zip(sorted(late + [may], key=lambda r: r["date"]), sorted(late + [may], key=lambda r: r["date"])[1:])]
print(f"   the 2026 level rests on {len(late)} samples spanning {span} d; gaps between the four April-September 2026 VAST epochs: {gaps} d")
nb = wmean([r for r in late if r["date"] in ("2026-04-02", "2026-07-25")])
d = diff((S(may), E(may)), nb); print(f"   MAY EXCURSION: {may['date']} {S(may):.3f} minus mean(Apr, Jul) {nb[0]:.3f}: {d[0]:.3f} +- {d[1]:.3f} = {d[2]:.2f} sigma")
all4 = late + [may]; m4 = wmean(all4)
print(f"   constant fit to Apr-Sep 2026 incl. May: {m4[0]:.3f}; chi2 = {sum(((S(r)-m4[0])/E(r))**2 for r in all4):.1f} / {len(all4)-1} dof;"
      f" excluding May: chi2 = {sum(((S(r)-L[0])/E(r))**2 for r in late):.2f} / {len(late)-1} dof")
d = diff((S(may), E(may)), B); print(f"   (one comparison only) May minus baseline: {d[0]:.3f} +- {d[1]:.3f} = {d[2]:.2f} sigma")
d = diff((S(emu[0]), E(emu[0])), (S(emu[1]), E(emu[1])))
print(f"   EMU {emu[0]['date']} vs {emu[1]['date']}: {S(emu[0])} vs {S(emu[1])}, difference {d[2]:.2f} sigma; "
      f"EMU {emu[0]['date']} vs VAST same day: {diff((S(emu[0]),E(emu[0])), (S(inter[-1]),E(inter[-1])))[2]:.2f} sigma")

print("== Field-source flux-scale check (15 arcmin radius requested; full returned cutouts; reference = May epoch; sources >= 20 arcsec from the target; matched within 8 arcsec)")
eps = [k for k in FIELD if k != "note"]; ref = eps[0]   # reference epoch = first key (the May 2026 cutout)
def match(s, lst, tol=8.0):
    for t in lst:
        if math.hypot(s[0] - t[0], s[1] - t[1]) <= tol: return t
def common_sources(rmax):
    out = []
    for s in FIELD[ref]["src"]:
        rr = math.hypot(s[0], s[1])
        if rr < 20 or rr > rmax: continue
        row = {e: m[2] for e in eps for m in [match(s, FIELD[e]["src"])] if m}
        if len(row) == len(eps): out.append((rr, row))
    return out
for label, rmax in (("full cutouts incl. corners", 1e9), ("strict 15 arcmin circle", 900.0)):
    cs = common_sources(rmax)
    print(f"   {label}: {len(cs)} sources in all {len(eps)} epochs (max distance {max(r for r, _ in cs)/60:.1f} arcmin)")
    for e in sorted(eps, key=lambda k: k.split("_")[1]):
        rat = [row[e] / st.median([row[x] for x in eps]) for _, row in cs]; mr = st.median(rat)
        print(f"     {e}: median ratio {mr:.3f} (MAD {st.median([abs(x - mr) for x in rat]):.3f})")
bright = max(FIELD[ref]["src"], key=lambda s: s[2])
print(f"   brightest field source in the May cutout: {bright[2]} mJy/beam at {math.hypot(bright[0], bright[1])/60:.2f} arcmin;"
      f" the May excess ({S(may) - nb[0]:.3f}) is {100*(S(may) - nb[0])/bright[2]:.2f}% of its peak")

d = diff((S(v4), E(v4)), (S(v3), E(v3)))
print(f"== VLASS {v4['date']} minus {v3['date']} at the pixel: {d[0]:.3f} +- {d[1]:.3f} mJy/beam = {d[2]:.2f} sigma")
def alpha(S1, e1, n1, S2, e2, n2):
    Lg = math.log(n2 / n1); return math.log(S2 / S1) / Lg, math.hypot(e1 / S1, e2 / S2) / Lg
lg = [r for r in ALT if r["epoch"] == "VLASS4.1" and r["reduction"].startswith("epoch-flux estimate")][0]
Sl, el = float(lg["value_mJy_per_beam"]), float(lg["err_mJy_per_beam"]); e1 = emu[0]
gap = (dt.date.fromisoformat(e1["date"]) - dt.date.fromisoformat(v4["date"])).days
a1 = alpha(S(e1), E(e1), NU(e1), Sl, el, NU(v4)); a2 = alpha(S(e1), E(e1), NU(e1), S(v4), E(v4), NU(v4))
print(f"== Apparent two-point index EMU {NU(e1)} MHz ({e1['date']}) -> VLASS {NU(v4):.0f} MHz ({v4['date']}), {gap} d apart, unequal beams:")
print(f"   {a1[0]:+.3f} +- {a1[1]:.3f} (epoch-flux {Sl} +- {el}) / {a2[0]:+.3f} +- {a2[1]:.3f} (pixel {S(v4)});"
      f" {FLUX_SCALE_FRAC:.0%} flux-scale term +-{FLUX_SCALE_FRAC/math.log(NU(v4)/NU(e1)):.3f}")

c_kms, N = 299792.458, 2000; h = Z / N
Ez = lambda x: 1 / math.sqrt(OM * (1 + x) ** 3 + (1 - OM))
Dc = c_kms / H0 * h / 3 * sum((1 if i in (0, N) else 4 if i % 2 else 2) * Ez(i * h) for i in range(N + 1))
DL, DA = Dc * (1 + Z), Dc / (1 + Z); kpc_as = DA * 1e3 * math.pi / 180 / 3600
def sep(a1, d1, a2, d2):
    a1, d1, a2, d2 = map(math.radians, (a1, d1, a2, d2))
    return math.degrees(math.acos(max(-1.0, min(1.0, math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(a1 - a2))))) * 3600
sn = [r for r in POS if r["label"] == "SN 2019bao"][0]; snp = (float(sn["ra_deg"]), float(sn["dec_deg"]))
print(f"== D_L = {DL:.2f} Mpc, {kpc_as:.4f} kpc/arcsec (flat LCDM H0={H0}, Om={OM}, z={Z})")
for r in POS:
    if r is sn: continue
    s = sep(*snp, float(r["ra_deg"]), float(r["dec_deg"])); print(f"   {r['label']}: {s:.2f} arcsec ({s*kpc_as:.2f} kpc projected)")
fit4 = [r for r in ALT if r["epoch"] == "VLASS4.1" and r["reduction"] == "image 2-D Gaussian fit"][0]
srch = [r for r in POS if r["label"].startswith("search position")][0]
s_srch = sep(*snp, float(srch["ra_deg"]), float(srch["dec_deg"]))
print(f"   nominal upper bound, VLASS4.1 fit to SN: {float(fit4['offset_arcsec'])} + {s_srch:.4f} = {float(fit4['offset_arcsec'])+s_srch:.2f} arcsec")

Mpc = 3.0857e24; Lnu = lambda S_: 4 * math.pi * (DL * Mpc) ** 2 * S_ * 1e-26 / (1 + Z)
print(f"== L_nu IF the emission is at the SN distance (unresolved-source approximation: mJy/beam taken as mJy):")
print(f"   {NU(v4)*(1+Z)/1e3:.3f} GHz emitted ({v4['date']}): {Lnu(Sl):.2e} (epoch-flux) to {Lnu(S(v4)):.2e} (pixel) erg/s/Hz")
print(f"   (the 3 GHz range is the spread between the two estimators)")
print(f"   {NU(late[0])*(1+Z):.1f} MHz emitted, full 2026 late level {L[0]:.3f} +- {L[1]:.3f}: ({Lnu(L[0])/1e27:.2f} +- {Lnu(L[1])/1e27:.2f}) x 1e27 erg/s/Hz;"
      f" the change alone {L[0]-B[0]:.3f} +- {math.hypot(L[1], B[1]):.3f}: ({Lnu(L[0]-B[0])/1e27:.2f} +- {Lnu(math.hypot(L[1], B[1]))/1e27:.2f}) x 1e27 (image noise only)")

t_obs = age(v4["date"]); t_s = t_obs * 365.25 * 86400; t_src = t_obs / (1 + Z)
R = lambda Fp, nup: 4.0e14 * Fp ** (9 / 19) * DL ** (18 / 19) * (nup / 5.0) ** -1   # Chevalier 1998, eps_e = eps_B, f = 0.5
print(f"== Sensitivity tests, single zone (+{THICK}/{THIN}); speed = R / observer time {t_obs:.2f} yr (~{t_src:.2f} yr in the SN frame)")
nu2, nu1 = NU(v4) / 1e3, NU(e1) / 1e3
for nup, Fp in SSA_EXAMPLES:
    F3 = Fp * (nu2 / nup) ** THIN if nu2 >= nup else Fp * (nu2 / nup) ** THICK
    print(f"   assumed peak {nup} GHz, {Fp} mJy (predicts {F3:.2f} mJy at 3 GHz): R = {R(Fp, nup):.2e} cm, {R(Fp, nup)/t_s/1e5:.0f} km/s")
nup = (S(v4) * nu2 ** (-THIN) / S(e1) * nu1 ** THICK) ** (1 / (THICK - THIN)); Fp = S(v4) * (nu2 / nup) ** (-THIN)
print(f"   joining EMU and VLASS pixel values as if simultaneous: peak {nup:.2f} GHz, {Fp:.2f} mJy,"
      f" R = {R(Fp, nup):.2e} cm, {R(Fp, nup)/t_s/1e5:.0f} km/s")
Rf = COAST_KMS * 1e5 * t_s; nu = 1.0
for _ in range(200):
    F = S(v4) * (nu2 / nu) ** (-THIN); nu = 5.0 * 4.0e14 * F ** (9 / 19) * DL ** (18 / 19) / Rf
F = S(v4) * (nu2 / nu) ** (-THIN)
print(f"   one example, coasting at {COAST_KMS:.0e} km/s with 3 GHz optically thin: R = {Rf:.2e} cm -> peak {nu:.2f} GHz,"
      f" {F:.2f} mJy; {F*(nu1/nu)**THICK:.2f} mJy predicted at {NU(e1)} MHz vs {S(e1)} measured")

print("== ASKAP images listed at the position (CASDA ObsCore):", dict(Counter(r["family"] for r in INV)))
for k, v in sorted(Counter((r["family"], r["status"].split(" (")[0]) for r in INV).items()): print(f"   {k[0]:<12} {v:>2}  {k[1]}")
print(f"== AMI-LA 15.5 GHz 3-sigma upper limits (Sfaradi et al. 2025, Table 2); calendar dates assume their Table 1 explosion date {T_EXP_SFARADI}:")
for r in sorted(LIM, key=lambda r: int(r["days_since_explosion"])):
    print(f"   day {r['days_since_explosion']:>3} ({T_EXP_SFARADI + dt.timedelta(days=int(r['days_since_explosion']))}): < {r['flux_3sigma_upper_limit_mJy']} mJy")
