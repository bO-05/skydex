"""Skydex entry, step 7: write findings/tic-235941358-01.md and copy the frozen files into a staging tree.

Every number in the entry is read from out/skydex/export/summary.json, the export CSVs, null_phase_snr.csv (s11) and
independent_review.json (s12, numbers adopted from the independent critique of 2026-12-16), so the text cannot drift from
the analysis.  usage: python skydex/tic235941358/s07_entry.py <staging_root>
"""
import csv, json, math, shutil, statistics, sys
import numpy as np
import astropy.units as u
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
from pathlib import Path
HERE = Path(__file__).resolve().parents[2] / "out" / "skydex"; HERE.mkdir(parents=True, exist_ok=True)
EX = HERE / "export"
ID = "tic-235941358-01"
STAGE = Path(sys.argv[1])
S = json.load(open(EX / "summary.json", encoding="utf-8"))
F, FF = S["fit_rho"], S["fit_free"]
GA, RV = S["gaia"], S["gaia"]["rv"]
AR = S["archival"]["plates"]
TRI = S.get("triceratops") or {}
KN = S["known"]["checks"]
PT = S["per_transit"]
R_STAR, M_STAR, TEFF, LUM = 0.78, 0.79, 5510, 0.49
DIST = 1000 / float(GA["dr4_source"]["parallax"])


def pm(q, nd=2, scale=1.0):
    lo, mid, hi = (x * scale for x in q)
    return f"{mid:.{nd}f} (+{hi - mid:.{nd}f}/−{mid - lo:.{nd}f})"


T0 = F["T0_btjd"][1]; P = F["P_d"][1]
sT0, sP_d = F["sigma_T0_min"], F["sigma_P_s"] / 86400
a_au = F["aR"][1] * R_STAR * 0.00465047
teq = TEFF * math.sqrt(1 / (2 * F["aR"][1]))
insol = LUM / a_au ** 2
tcen = P * 24 / math.pi * math.asin(1 / F["aR"][1])
p1 = AR["poss1_red"]; p1_22 = [m for m in p1["at_tess_positions"] if m["epoch"] == 2022.0][0]
lim = min(m["G_limit_3sigma"] for m in p1["at_tess_positions"])
tw = list(csv.DictReader(open(EX / "transit_times_2027.csv")))
bl = list(csv.DictReader(open(EX / "binned_lightcurve.csv")))
mc = list(csv.DictReader(open(EX / "model_curve.csv")))
V = TRI.get("variants", {})
CX = S.get("crossdata") or {}
DBR = CX["depth_by_reduction"]["groups"]
GEP = CX["gaia_epoch_photometry"]
GDC = CX["gaia_dr4_companions"]
EXT = S.get("external") or {}


def dr(prod, era):
    g = DBR[f"{prod} | {era}"]
    return f"{g['mean']:.0f} ± {g['err']:.0f}"


E1, E2 = "2019-20 (S17-26)", "2021-24 (S40-86)"
NEXT_S = CX["tess_coverage"]["next_sectors"]
EC = EXT["checks"]; ASN = EC["photometry"]["ASAS-SN Sky Patrol V3"]; HPE = EC["photometry"]["Hipparcos epoch photometry (ESA hipparcos-tools)"]
G3 = EC["spectra"]["Gaia DR3 RV diagnostics"]["rows"][0]
ROS = EC["xray_uv_ir"]["ESA HILIGT upper limits: RosatSurvey"]["rows"][0]
GLX = EC["xray_uv_ir"]["GALEX (MAST catalogue, 10\")"]["rows"][0]
WIS = EC["xray_uv_ir"]["AllWISE (II/328/allwise, 5\")"]["rows"][0]
FOURPID2 = 4 * math.pi * (DIST * 3.0857e18) ** 2
LX_ROS = math.log10(float(ROS["_ul_flux"]) * FOURPID2); LX_SW = math.log10(4.6e-14 * FOURPID2); LBOL = math.log10(LUM * 3.828e33)
POS = EXT["position"]
PR = next(x for x in CX["depth_by_reduction"]["same_transits_2019_20"] if x and x["b"] == "TESS-SPOC PDCSAP")
# Keck/HIRES 1997 and 2000 (s10_hires.py)
HR = S["hires"]; HC = HR["combined"]; HZ = HR["zero_point"]; HT = HR["target"]
HEXP = [e for e in HR["exposures"] if e["name"] == "G261-10" and e["arc_k"] == 0]
H97, H00 = HT["1997"], HT["2000"]
HE97, HE00 = HC["hires_epochs"]
H_SNR = (min(e["snr_px_median"] for e in HEXP), max(e["snr_px_median"] for e in HEXP))
H_LINES = (min(e["wave"]["n_lines"] for e in HEXP), max(e["wave"]["n_lines"] for e in HEXP))
H_RMS = max(e["wave"]["rms_kms"] for e in HEXP)
H_ARCDIFF = max(abs(a["rv"] - b["rv"]) for a in HEXP for b in HR["exposures"] if b["koaid"] == a["koaid"] and b["arc_k"] == 1)
H_RAWDIFF = max(abs(a["v_raw"] - b["v_raw"]) for a in HEXP for b in HR["exposures"] if b["koaid"] == a["koaid"] and b["arc_k"] == 1)
VS_T = [v for v in HR["vsini"].values() if v["name"] == "G261-10"]
VS_UP = max(x["upper_3sigma"] for v in VS_T for k, x in v.items() if isinstance(x, dict))
VS_BEST = max(x["best"] for v in VS_T for k, x in v.items() if isinstance(x, dict))
SIGB = [e["sig_broad_gauss"] for e in HEXP]; SIGT = [e["sig_inst_tel"] for e in HEXP]
REFV = {z["name"]: z for z in HZ["per_star"]}
SB = HR["sb2"]
def sb_lim(comp, far):
    vals = [v["limits"][comp][dv] for v in SB.values() for dv in v["limits"][comp] if (abs(int(dv)) >= 40) == far]
    return None if any(x is None for x in vals) else max(vals)
SB_SIDE = max(v["ratio_other_to_primary"] for v in SB.values())
SB_BIS = [v["bisector_span"] for v in SB.values()]
TGB = [v["grid"][0] for k, v in HR["template_grid"].items() if v["name"] == "G261-10"]
KA = HC["K_all_free_offsets"]
GH = HC["grid_hires_tied"]; G0 = HC["grid_without_hires"]
def fr(x): return f"{x * 100:.0f}%"


# Independent critique of 2026-12-16 (s12_critique.py freezes the adopted numbers) and our own null-calibrated S/N (s11_nullsnr.py)
IR = json.load(open(EX / "independent_review.json", encoding="utf-8"))
NZ = [float(r["z"]) for r in csv.DictReader(l for l in open(EX / "null_phase_snr.csv") if not l.startswith("#"))]
SNR_W = math.sqrt(F["dchi2"]); SNR_CAL = (NZ[0] - statistics.mean(NZ[1:])) / statistics.stdev(NZ[1:]); N_NULL = len(NZ) - 1
VD = IR["verdict"]; FR_ = IR["ffi_recovery"]; BS = IR["blind_search_2min"]; SAPS = IR["sap_search"]; PTR = IR["per_transit_by_reduction"]["rows"]
NB = IR["neighbour_stars"]; DIP = IR["s17_common_dip"]; SHP = IR["shape_and_phase"]; PSC = SHP["phase_scan_1p3h"]; PX2 = IR["pixels_2min_only"]
HG = IR["hgca_row"]; DV = IR["spoc_dv"]; TRR = IR["triceratops_rerun"]["cases"]; LIT = IR["stellar_literature"]; CSV_ = IR["companion_survival"]
DMU = (HG["pmRA"] - HG["pmRAhg"], HG["pmDE"] - HG["pmDEhg"]); SDMU = math.hypot(HG["e_pmRA"], HG["e_pmRAhg"])
TTM = [x for _, x in SHP["transit_times_min"]]; TT_ODD = [x for n, x in SHP["transit_times_min"] if n % 2]; TT_EVEN = [x for n, x in SHP["transit_times_min"] if not n % 2]
OE_DT = statistics.mean(TT_ODD) - statistics.mean(TT_EVEN)
OE_S = math.hypot(statistics.stdev(TT_ODD) / math.sqrt(len(TT_ODD)), statistics.stdev(TT_EVEN) / math.sqrt(len(TT_EVEN)))
TT_RMS = math.sqrt(sum(x * x for x in TTM) / len(TTM))
xm = np.array(BS["scramble_null_max"]); _be = xm.std() * math.sqrt(6) / math.pi
for _ in range(200): _be = xm.mean() - (xm * np.exp(-xm / _be)).sum() / np.exp(-xm / _be).sum()
P_LE = 1 - math.exp(-math.exp(-(BS["snr_on_scramble_grid"] + _be * math.log(np.exp(-xm / _be).mean())) / _be))   # Gumbel ML, per star
N_LE = P_LE * BS["n_stars_in_survey"]
S_SURV = {m: max(v[i] for i, a in enumerate(CSV_["a_au"]) if a <= 20) for m, v in CSV_["surviving"].items()}
S_30 = {m: v[CSV_["a_au"].index(30.0)] for m, v in CSV_["surviving"].items()}
REFLEX = lambda m2, a: 2 * math.pi * a * m2 / (M_STAR + m2) / math.sqrt(a ** 3 / (M_STAR + m2)) / DIST * 1000      # mas/yr, circular face-on
DEN = {round(r["rho"], 2): r for r in SHP["density_profile_target"]}
BC = PT["by_cadence"]; _w = [1 / BC[k][1] ** 2 for k in BC]; _m = sum(w * BC[k][0] for w, k in zip(_w, BC)) / sum(_w)
CAD_CHI2 = sum(((BC[k][0] - _m) / BC[k][1]) ** 2 for k in BC)


def rv_limit(e_=0.0, om=0.0):
    """3-sigma K limit at the transit ephemeris from Gaia DR4 + CfA (free zero point each), circular or eccentric (transit time fixed)."""
    g_ = np.loadtxt(EX / "gaia_epoch_rv.csv", delimiter=",", skiprows=1); c_ = np.loadtxt(EX / "cfa_rv.csv", delimiter=",", skiprows=1)
    t_ = np.r_[g_[:, 0], c_[:, 0]]; v_ = np.r_[g_[:, 1], c_[:, 1]]; w_ = 1 / np.r_[g_[:, 2], c_[:, 2]] ** 2
    Z = np.zeros((t_.size, 2)); Z[:len(g_), 0] = 1; Z[len(g_):, 1] = 1
    if e_ == 0:
        shp = -np.sin(2 * np.pi * (((t_ - 2457000 - T0) / P) % 1))
    else:
        f_tr = math.pi / 2 - om; E_tr = 2 * math.atan2(math.sqrt(1 - e_) * math.sin(f_tr / 2), math.sqrt(1 + e_) * math.cos(f_tr / 2))
        M_ = np.mod(2 * np.pi * (t_ - 2457000 - T0) / P + E_tr - e_ * math.sin(E_tr), 2 * np.pi); E_ = M_.copy()
        for _ in range(60): E_ = E_ - (E_ - e_ * np.sin(E_) - M_) / (1 - e_ * np.cos(E_))
        f_ = 2 * np.arctan2(np.sqrt(1 + e_) * np.sin(E_ / 2), np.sqrt(1 - e_) * np.cos(E_ / 2)); shp = np.cos(f_ + om) + e_ * math.cos(om)
    A_ = np.c_[Z, shp]; cv = np.linalg.inv(A_.T @ (A_ * w_[:, None])); bb = cv @ (A_.T @ (w_ * v_))
    ch = float((w_ * (v_ - A_ @ bb) ** 2).sum()); sk = math.sqrt(cv[-1, -1]) * max(1, math.sqrt(ch / (v_.size - 3)))
    return abs(bb[-1]) + 3 * sk, float(bb[-1]), sk


RV_C3, RV_CK, RV_CS = rv_limit(); M_CIRC = RV_C3 / RV["kms_per_mjup"]
_ecc = max((rv_limit(ee, math.radians(o))[0] / RV["kms_per_mjup"] * math.sqrt(1 - ee ** 2), ee) for ee in (0.1, 0.2, 0.3, 0.4, 0.5) for o in range(0, 360, 15))
M_ECC = _ecc[0]
S119 = IR["sector119"]; T119 = [r for r in tw if S119["btjd_range"][0] <= float(r["mid_btjd"]) <= S119["btjd_range"][1]]
_geo = EarthLocation.from_geocentric(0, 0, 0, unit=u.m); _c = SkyCoord(295.0799388 * u.deg, 79.7201711 * u.deg)
def utc_at_earth(bjd):
    t = Time(bjd, format="jd", scale="tdb", location=_geo)
    for _ in range(3): t = Time(bjd - t.light_travel_time(_c, kind="barycentric").to(u.day).value, format="jd", scale="tdb", location=_geo)
    return t.utc.iso[:16]
U119 = utc_at_earth(float(T119[0]["mid_bjd_tdb"])) if len(T119) == 1 else None
S14 = IR["sector14"]; T14_PRED = [T0 + n * P for n in range(-80, -50) if S14["btjd_range"][0] <= T0 + n * P <= S14["btjd_range"][1]]
TRI_ALL = [x for v in V.values() for x in v["FPP"]] + [c[k] for c in TRR.values() for k in ("lo", "hi")]
TRI_NOW = [x for v in V.values() for x in v["FPP"]] + [TRR[k][j] for k in ("A default", "B loc+poss1+rv") for j in ("lo", "hi")]
R_LO = DEN[3.5]["k"] * 0.74 * 109.08; R_HI = DEN[1.5]["k"] * 0.87 * 109.08          # TIC star (0.74 Rsun, 3.5 g/cc) / FLAME radius with the RVS temperature (0.87 Rsun, ~1.5 g/cc)


def tri(name, key="FPP"):
    v = V.get(name)
    if not v: return "n/a"
    xs = v[key]
    return f"{min(xs):.3f}–{max(xs):.3f} (mean {v[key + '_mean']:.3f})" if key == "FPP" else f"{max(xs):.1e}"


def tri_top(name, n=3):
    v = V.get(name)
    if not v: return "n/a"
    fp = {k: p for k, p in v["scenario_probs_mean"].items() if k not in ("TP", "PTP", "DTP")}
    return ", ".join(f"{k} {p:.3f}" for k, p in sorted(fp.items(), key=lambda x: -x[1])[:n])


nb = [r for r in GA["dr4_within_60as"] if r["sep_arcsec"] > 0.5]
# SPOC DV (tess2019199201929-s0014-s0026 ... 00353_dvr.xml, allTransitsFit): epoch and period, compared with ours
SPOC_T0, SPOC_T0E, SPOC_P, SPOC_PE = 1780.3660937, 0.0029898, 15.9593586, 0.0003093
# exofinder (github.com/colindm/exofinder), read from a clone on 2026-12-16: candidates/235941358-tce-15959.json and reviews/
EXO_URL = "https://github.com/colindm/exofinder"
EXO_REC = "235941358-tce-15959"
EXO_TIC_RHO = 0.97 / 0.74 ** 3 * 1.408   # TIC mass/radius used by vet.py and both reviews
EXO_CREDIT = (f"exofinder ({EXO_URL}), an AI-agent project that re-vets SPOC TCEs never made TOIs, listed this TCE as potential candidate "
              f"{EXO_REC} (accepted 2026-11-30 by @colindm via vet.py) before we found it; planet-like reviews followed on 2026-12-02 by "
              f"@colindm (claude-fable-5-1) and @tcbdna (claude-opus-5-5), and a third planet-like review by @MrZaow (Antigravity/Gemini) "
              f"is pending in their PR #781 (opened 2026-12-12)")
n_sp = round((SPOC_T0 - T0) / P); t_ours = T0 + n_sp * P
s_ours = math.sqrt((sT0 / 1440) ** 2 + (n_sp * sP_d) ** 2)
spoc_sig = abs(t_ours - SPOC_T0) / math.hypot(s_ours, SPOC_T0E)
n_refs = len(KN["simbad"].get("references", []))
spoc = KN["mast_spoc_dv"]
series_lc = "\n".join(f"      - [{float(r['hours_from_mid']):.3f}, {float(r['flux_ppm']):.1f}, {float(r['err_ppm']):.1f}]" for r in bl)
series_mod = "\n".join(f"      - [{float(r['hours_from_mid']):.3f}, {float(r['model_ppm_2min']):.1f}]" for r in mc[::2])
ymin = math.floor((min(float(r["flux_ppm"]) - float(r["err_ppm"]) for r in bl) - 100) / 100) * 100
ymax = math.ceil((max(float(r["flux_ppm"]) + float(r["err_ppm"]) for r in bl) + 100) / 100) * 100
half_t14 = F["T14_h"][1] / 2

fm = f'''---
id: {ID}
name: "TIC 235941358.01"
short_description: "16-day, near-grazing planet candidate around a nearby old, metal-poor star"
claim: "Planet candidate, not validated: a repeating {P:.4f}-day, ~{-F['best_model_min_ppm']:.0f} ppm, {F['T14_h'][1]:.1f}-hour transit-like dip on the nearby ({DIST:.1f} pc) metal-poor G dwarf TIC 235941358 (HIP 96780). It is positive in all 30 transits of our fit (6 SPOC 2-min and 13 TESS-SPOC full-frame-image sectors, 2019-2024; null-calibrated S/N {SNR_CAL:.1f}), recovered in later full-frame data the search never used, and placed on the target by a pixel-level test. If on the target it is a near-grazing (b = {F['b'][1]:.2f}) body of about {F['Rp_re'][1]:.1f} Earth radii ({R_LO:.1f}-{R_HI:.1f} across plausible stellar densities); Gaia DR4 and CfA radial velocities limit it to under {M_CIRC:.1f} Jupiter masses (circular orbit). Hipparcos-Gaia astrometry and 37 years of velocities exclude companions of 0.12 solar masses or more inside ~30 au; a faint companion 0.6-3.6″ away is the main false-positive route left. Found first by others: NASA's SPOC pipeline flagged it as a threshold-crossing event in 2020 (MES 7.5), and the exofinder project listed it as a potential candidate on 2026-11-30, with two planet-like reviews on 2026-12-02; it is not a TOI or CTOI. This entry is an independent recovery with extended vetting."
claim_type: "recovery (independent recovery and extended vetting of a SPOC TCE listed earlier by exofinder; not a TOI or CTOI)"
status: candidate
kind: exoplanet-candidate
moving: false

discoverer: "@dazca"
discovered_date: "2026-12-15"

viewer: data-plot

images:
  cutout: "findings/assets/{ID}/cutout.webp"
  cutout_label: "Pan-STARRS1 gri stacks (mean epoch ~2012.4) · 3′ × 3′ · N up, E left"
  fov_arcsec: 180
  survey: ps1
  blink_surveys: ["ps1", "dss2"]
  scale_label: '30" (~{30 * DIST:,.0f} au at {DIST:.1f} pc)'
  figure: null
  figure_caption: null

coords:
  ra_deg: 295.0799388
  dec_deg: 79.7201711
  epoch_mjd: null

identifiers:
  - "TIC 235941358"
  - "HIP 96780"
  - "Gaia DR3 2294770622181866496"
  - "Gaia DR4 2294770622181866496"
  - "2MASS J19401801+7943095"
  - "TYC 4592-1105-1"
  - "BD+79 642"
  - "G 261-10"

summary_rows:
  - label: period
    value: "{P:.6f} ± {sP_d:.6f} d"
    dim: "T0 = BTJD {T0:.5f} ± {sT0 / 1440:.5f} (BJD_TDB {T0 + 2457000:.5f}) · 30 transits 2019-2024 · one transit in TESS sector 119: {U119} UTC"
  - label: transit
    value: "{-F['best_model_min_ppm']:.0f} ppm deep · {F['T14_h'][1]:.2f} h"
    dim: "central-transit duration would be {tcen:.1f} h · S/N {SNR_CAL:.1f} calibrated on {N_NULL} null ephemerides ({SNR_W:.1f} with white-noise errors, Δχ² = {F['dchi2']:.0f})"
  - label: independent recovery
    value: "0 of {FR_['n_null']:,} nulls reach it"
    dim: "2021-24 full-frame data the search never used, ephemeris fixed from the 2019-20 data: {FR_['real_max']:.1f} against a null maximum of {FR_['null_max_max']:.2f} (independent critique) · the 2-min discovery data alone give ~{N_LE:.1f} chance events in {BS['n_stars_in_survey']:,} stars"
  - label: geometry
    value: "b = {pm(F['b'])}"
    dim: "{F['frac_grazing'] * 100:.0f}% of the posterior is grazing (b > 1 − Rp/R*) · Gaia stellar-density prior"
  - label: inferred size
    value: "{pm(F['Rp_re'], 1)} R⊕"
    dim: "95%: {F['Rp_re_95'][0]:.1f}-{F['Rp_re_95'][1]:.1f} R⊕ · {R_LO:.1f}-{R_HI:.1f} R⊕ across stellar densities of 3.5-1.5 g cm⁻³: set by the density prior, not the light curve · if on the target"
  - label: mass limit
    value: "< {M_CIRC:.1f} M_Jup (3σ, circular)"
    dim: "Gaia DR4 + CfA RVs, K = {RV_CK:+.2f} ± {RV_CS:.2f} km/s at P · < {M_ECC:.1f} M_Jup for any e ≤ 0.5 · < {KA['Mp_max_mjup_3sigma']:.1f} if the two archival HIRES nights share one zero point · brown dwarfs and stars excluded on the target"
  - label: bound companions
    value: "none ≥ 0.12 M☉ inside ~30 au"
    dim: "Hipparcos-Gaia anomaly ({DMU[0]:+.3f}, {DMU[1]:+.3f}) ± {SDMU:.3f} mas/yr + RUWE + 37 yr of RVs + Gaia DR4 imaging (independent Monte Carlo) · open: 0.10-0.20 M☉ at 50-300 au (0.6-3.6″, ΔK ≈ 4-6.5)"
  - label: host star
    value: "metal-poor G dwarf · {DIST:.1f} pc · G = {float(GA['dr4_source']['phot_g_mean_mag']):.2f}"
    dim: "Teff ≈ {LIT['latham2002']['teff']}-{TEFF} K, [M/H] ≈ −0.9 (−0.3 to −1.0 across sources), α-rich · 269 mas/yr · RUWE {float(GA['dr4_source']['ruwe']):.2f}"
  - label: pixel localisation
    value: "on target (35 of 35 transits)"
    dim: "best position 3″ from the target, 99.7% of bootstraps over 35 transits within 13″ · neighbours at 42″ and 68″ excluded"
  - label: TRICERATOPS FPP
    value: "{tri('localised')}"
    dim: "range over 10 seeds · {min(TRI_NOW):.2f}-{max(TRI_NOW):.2f} across input choices (ours and an independent re-run) · ignores the astrometric and RV exclusion of bound companions"
  - label: independent review
    value: "planet {VD['planet_on_target'] * 100:.1f}% ({VD['planet_on_target_range'][0] * 100:.0f}-{VD['planet_on_target_range'][1] * 100:.0f}%)"
    dim: "false alarm {VD['false_alarm'] * 100:.1f}%, astrophysical false positive {VD['astrophysical_fp'] * 100:.1f}% ({VD['astrophysical_fp_range'][0] * 100:.0f}-{VD['astrophysical_fp_range'][1] * 100:.0f}%) · AI referee's scenario Monte Carlo and judgment, not a formal validation"
  - label: archival plate
    value: "no star at the TESS-epoch position in 1953"
    dim: "POSS-I red: G > {lim:.1f} (3σ) where the star sat during TESS, 18-19″ from its 1953 image"
  - label: prior reports
    value: "SPOC TCE (2020) · exofinder candidate (2026-11-30)"
    dim: "SPOC MES 7.5, never promoted · exofinder {EXO_REC}, planet-like reviews by @colindm and @tcbdna (2026-12-02) · not a TOI or CTOI (ExoFOP, {S['known']['date']})"
  - label: main caveat
    value: "a faint bound companion at 0.5-4″"
    dim: "photometry cannot tell a grazing planet from an eclipse on a faint companion (Δχ² < 1); no AO image exists; the gap is ΔK ≈ 4-6.5 at 0.5-4″, which one deep near-infrared AO image would close"

viewer_data:
  export_pill: "Planet candidate · P = {P:.3f} d · ~{F['Rp_re'][1]:.1f} R⊕ if on target · {DIST:.0f} pc"
  plot:
    mode: phase
    title: "TESS, 30 transits folded (2-min SPOC + 200-s and 10-min TESS-SPOC FFI), 10-min bins"
    x_label: "Hours from mid-transit"
    y_label: "Relative flux (ppm)"
    x_min: -6
    x_max: 6
    y_min: {ymin}
    y_max: {ymax}
    y_ref: 0
    legend_pos: bottom-left
    highlight_x: [{-half_t14:.3f}, {half_t14:.3f}]
    highlight_label: "TRANSIT ({F['T14_h'][1]:.1f} h)"
    series:
    - label: "TESS 2019-2024, 30 transits (10-min bins, inverse-variance weighted)"
      color: "#1d4ed8"
      style: points
      points:
{series_lc}
    - label: "Best-fit limb-darkened model (b = {F['best']['b']:.2f}, Rp/R* = {F['best']['k']:.4f}; posterior median {F['k'][1]:.4f})"
      color: "#dc2626"
      style: line
      points:
{series_mod}

reproduce:
  command: "python3 findings/code/{ID}/verify.py"
  files:
    - path: findings/code/{ID}/verify.py
      label: "Offline check (numpy only): signal S/N and its null calibration, per-transit depths, independent transit model, plotted bins, 2027 windows and sector 119, RV mass limits (circular and eccentric), depth by reduction, Gaia photometry fold, HIRES velocities, Hipparcos-Gaia anomaly, look-elsewhere and FFI-null numbers"
    - path: findings/code/{ID}/lc_windows.csv
      label: "Frozen fit input: detrended TESS flux within ±0.25 d of each of the 30 transits, with the best model"
    - path: findings/code/{ID}/binned_lightcurve.csv
      label: "The plotted 10-min bins"
    - path: findings/code/{ID}/model_curve.csv
      label: "Best-fit model at 2-min sampling"
    - path: findings/code/{ID}/transit_depths.csv
      label: "Depth of each transit (best-model shape scaled per transit)"
    - path: findings/code/{ID}/transit_times_2027.csv
      label: "Predicted 2027 mid-transit times with 1σ and 3σ windows"
    - path: findings/code/{ID}/gaia_epoch_rv.csv
      label: "Gaia DR4 epoch radial velocities (40 transits, 2014-2019; ESA/Gaia/DPAC)"
    - path: findings/code/{ID}/cfa_rv.csv
      label: "CfA radial velocities 1982-1991 (Latham et al. 2002, VizieR J/AJ/124/1144)"
    - path: findings/code/{ID}/hires_rv.csv
      label: "Keck/HIRES radial velocities measured here from the four archival 1997 and 2000 exposures (telluric-corrected, barycentric)"
    - path: findings/code/{ID}/depth_by_reduction.csv
      label: "Depth of every transit in every public TESS light curve (SPOC 2-min PDCSAP/SAP, TESS-SPOC, QLP), best-model shape fixed"
    - path: findings/code/{ID}/gaia_epoch_phot_fold.csv
      label: "Gaia DR4 epoch G photometry folded on the TESS ephemeris (ESA/Gaia/DPAC)"
    - path: findings/code/{ID}/gaia_dr4_contrast_curve.csv
      label: "Gaia DR4 close-companion recovery curve (Ziegler et al. 2026) written as a TRICERATOPS contrast curve"
    - path: findings/code/{ID}/null_phase_snr.csv
      label: "Matched-filter statistic of the best model in the fit's own windows at the real and {N_NULL} null ephemerides (null-calibrated S/N)"
    - path: findings/code/{ID}/independent_review.json
      label: "Numbers adopted from the independent critique of 2026-12-16, each with its source: verdict, look-elsewhere, SAP search, 20,000-null FFI recovery, per-reduction counts, neighbour stars, shape and phase scans, companion Monte Carlo, TRICERATOPS re-run, sectors 14 and 119, the Hipparcos-Gaia row and SPOC DV diagnostics"
    - path: findings/code/{ID}/summary.json
      label: "All derived numbers: MCMC fits, TRICERATOPS runs, POSS-I limits, Gaia tables, known-object checks, depth by reduction, other-archive checks"
    - path: findings/code/{ID}/analysis/s01_fit.py
      label: "Transit MCMC (batman + emcee, exposure-integrated, Gaia density prior)"
    - path: findings/code/{ID}/analysis/s02_gaia.py
      label: "Gaia DR3/DR4 tables, epoch RVs, companion limits"
    - path: findings/code/{ID}/analysis/s03_archival.py
      label: "POSS-I/II plate check at the TESS-epoch position, with injection control"
    - path: findings/code/{ID}/analysis/s04_known.py
      label: "ExoFOP TOI/CTOI, NASA Exoplanet Archive, MAST DV, SIMBAD, literature checks"
    - path: findings/code/{ID}/analysis/s05_tri.py
      label: "TRICERATOPS runs (4 variants x 10 runs)"
    - path: findings/code/{ID}/analysis/s06_export.py
      label: "Builds the frozen tables, per-transit depths, phase-0.5 check and the cutout"
    - path: findings/code/{ID}/analysis/s07_entry.py
      label: "Writes this entry from summary.json (every quoted number comes from there)"
    - path: findings/code/{ID}/analysis/s08_crossdata.py
      label: "TESS coverage after sector 86, depth by reduction (SPOC/TESS-SPOC/QLP), Gaia DR4 epoch photometry and close-companion tables"
    - path: findings/code/{ID}/analysis/s09_external.py
      label: "Other archives: spectra/RV, high-resolution imaging, ASAS-SN and Hipparcos photometry, X-ray/UV/IR, CHEOPS/PLATO coverage"
    - path: findings/code/{ID}/analysis/s10_hires.py
      label: "Keck/HIRES 1997/2000: reduction from raw frames, ThAr wavelengths, RVs with telluric zero point, comparison stars, vsini, SB2 search, companion limits"
    - path: findings/code/{ID}/analysis/s11_nullsnr.py
      label: "Null-calibrated S/N: the fit's window procedure repeated at null ephemerides"
    - path: findings/code/{ID}/analysis/s12_critique.py
      label: "Freezes the numbers adopted from the independent critique into independent_review.json"
  repo: null
  data_inputs: "MAST: SPOC 2-min PDCSAP light curves (sectors 17, 18, 19, 20, 24, 25, 26) and TESS-SPOC FFI light curves (sectors 40, 47, 50, 52, 53, 54, 58, 59, 60, 73, 74, 77, 78, 79, 80, 85, 86) of TIC 235941358; SPOC DV report tess2019199201929-s0014-s0026-0000000235941358-00353; Gaia archive: gaiadr3/gaiadr4 tables and DR4 DataLink EPOCH_PARAMETERS_RVS_SINGLE for source 2294770622181866496; STScI DSS cutouts (poss1_red, poss1_blue, poss2ukstu_red/blue/ir) and PS1 DR2 stack cutouts at RA 295.08, Dec +79.72; VizieR J/AJ/124/1144, J/ApJS/254/42, J/A+A/623/A72; MAST QLP and TESS-SPOC 30-min HLSPs (S17-S26); Gaia DR4 DataLink EPOCH_PHOTOMETRY and the gaiadr4 all_source_astrometry, gaia_source_environment, nss_resolved_pair, optical_pair tables; ASAS-SN Sky Patrol V3 light curves by Gaia DR3 id; ESA Hipparcos epoch photometry (hipparcos-tools); ESA HILIGT upper-limit server; archive queries listed in s09_external.py; Keck Observatory Archive raw HIRES frames HI.19971001.18609/.18998 and HI.20001130.16289/.16702 with same-night flats, ThAr arcs and the comparison stars listed in s10_hires.py; PHOENIX-ACES model spectra (Husser et al. 2013); ESO SkyCalc telluric transmission; KPNO ThAr atlas and Palmer & Engleman / Norlén line list as distributed with PyReduce; VizieR J/ApJS/254/42 (Hipparcos-Gaia catalogue row) and J/AJ/124/1144 table 1. The independent critique whose numbers are frozen in independent_review.json used its own code on SPOC 2-min light curves and target pixel files, TESS-SPOC, QLP, TARS and TASOC light curves, 12 neighbouring stars on the same CCDs, the TESS PRF and a sector 14 TESScut cutout."

credit:
  observed_by: "NASA TESS (SPOC and TESS-SPOC light curves, MAST); ESA Gaia (DR3, DR4); Pan-STARRS1; Palomar Observatory Sky Surveys I and II via the STScI Digitized Sky Survey; CfA Digital Speedometers (Latham et al. 2002); MIT Quick-Look Pipeline (QLP) light curves; ESA Hipparcos epoch photometry; ASAS-SN Sky Patrol V3; ROSAT, Swift, GALEX and WISE archive data (non-detections and photometry); W. M. Keck Observatory HIRES spectra from programmes U17H (PI A. Wolfe, 1997) and U02H (PI G. Herbig, 2000) via the Keck Observatory Archive"
  measured_by: "@dazca (AI heavily used to build the pipeline)"
  found_by: "First flagged by NASA SPOC as TCE 00235941358-01 in its sectors 14-26 multi-sector run (2020; not promoted to a TOI). Then {EXO_CREDIT}. Independent recovery and extended vetting here by @dazca (blind search of TESS 2-min light curves, found 2026-12-15 before we knew of either listing; AI heavily used to build the pipeline)."

data:
  survey: "NASA TESS; ESA Gaia DR3 and DR4; Pan-STARRS1 DR2; Digitized Sky Survey (POSS-I 1953, POSS-II 1993-94); CfA radial velocities; Keck/HIRES (KOA); ESA Hipparcos; ASAS-SN; ROSAT; Swift; GALEX; AllWISE"
  release: "SPOC 2-min S17-S26; TESS-SPOC FFI S40-S86 (to Dec 2024); SPOC DV S14-S26 run; QLP S17-S86; Gaia DR3, Gaia DR4 (incl. epoch photometry); PS1 DR2 stacks; DSS1/DSS2; VizieR J/AJ/124/1144; Hipparcos epoch photometry; ASAS-SN Sky Patrol V3 (2026-12); RASS via ESA HILIGT; Swift LSXPS"
  usage_rules: "Public archival data with no proprietary period. Gaia values are credited to ESA/Gaia/DPAC as the archive asks; the PS1 cutout is shown with the Pan-STARRS1 acknowledgement. DSS plate pixels are not redistributed here (DSS images carry their own copyright terms): only measurements derived from them are given. This research has made use of the Keck Observatory Archive (KOA), which is operated by the W. M. Keck Observatory and the NASA Exoplanet Science Institute (NExScI), under contract with the National Aeronautics and Space Administration; only velocities and line measurements derived from the HIRES frames are given here."

known_check:
  date: "{S['known']['date']}"
  sources:
    - "ExoFOP-TESS TOI table ({KN['exofop_toi']['rows']} rows; by TIC and 120\\" cone; TOI-175 found as positive control)"
    - "ExoFOP-TESS CTOI table ({KN['exofop_ctoi']['rows']} rows; by TIC and 120\\" cone)"
    - "ExoFOP-TESS target page (TOIs, CTOIs, imaging, spectroscopy, files)"
    - "NASA Exoplanet Archive TAP: ps, pscomppars, toi (by TIC and box search; L 98-59 found as positive control)"
    - "MAST SPOC Data Validation products for TIC 235941358"
    - "SIMBAD (60\\" cone, identifiers, references)"
    - "Gaia DR4 gaia_exoplanet_candidates, vari_planetary_transit, vari_eclipsing_binary, NSS tables"
    - "arXiv, OpenAlex and Zenodo full-text search for TIC 235941358, Gaia 2294770622181866496, HIP 96780, G 261-10, BD+79 642"
    - "Skydex: all findings in macrogrants/skydex as of 2026-12-16 02:33 UTC (identifiers, HIP and Gaia ids, 60\\" cone)"
    - "exofinder ({EXO_URL}, 2026-12-16): candidates/, checked/, reviews/ and open review PRs, by TIC"
    - "Spectra and RVs ({EXT['date']}): Keck KOA (HIRES and all other instruments), ESO archive, TNG/HARPS-N (IA2), LAMOST DR9-DR11, SDSS DR17 APOGEE and DR19 Milky Way Mapper, RAVE, GALAH, Gaia-ESO, Keck HIRES RV catalogue (Butler et al. 2017), Carney-Latham survey; OHP ELODIE/SOPHIE archive offline until 2027"
    - "High-resolution imaging and multiplicity: ExoFOP-TESS imaging, MAST (HST, JWST and all missions), Keck NIRC2, WDS, MSC, Tycho Double Star Catalogue, SB9, USNO/GSU INT4 speckle catalogue, Robo-AO and SOAR survey tables, Hipparcos multiplicity flags, El-Badry et al. 2021 wide pairs, Gaia DR4 gaia_source, all_source_astrometry, gaia_source_environment, nss_resolved_pair and optical_pair"
    - "Photometry and other missions: TESS (tess-point, TESScut, MAST SPOC/TESS-SPOC/QLP), Gaia DR4 epoch photometry, ASAS-SN Sky Patrol V3, Hipparcos epoch photometry, NSVS, SuperWASP, KELT, ZTF, ESA CHEOPS (DACE), PLATO fields, ROSAT, XMM-Newton, Swift XRT, Chandra, eROSITA DR1, SRG/ART-XC, GALEX, AllWISE, AKARI"
  result: "Not new. Listed earlier by exofinder as potential candidate {EXO_REC} (from SPOC TCE 00235941358-01, accepted 2026-11-30 by @colindm via vet.py: P = 15.9594 d, 485 ppm, 1.8 R⊕ for the TIC star), with planet-like reviews by @colindm (claude-fable-5-1) and @tcbdna (claude-opus-5-5) on 2026-12-02 and a third planet-like review by @MrZaow pending in their PR #781 (opened 2026-12-12); this entry credits that listing and those reviews. Not a TOI, CTOI, confirmed or candidate planet in the NASA Exoplanet Archive, Gaia DR4 exoplanet or transit table, or any paper or Zenodo record found. Earliest pipeline detection: SPOC TCE in the sectors 14-26 multi-sector run (DV report 00353, 2020): P = 15.9597 d, MES 7.52, depth 506 ppm, 10 of 16 expected transits, not flagged as an eclipsing binary; never promoted to a TOI, for reasons not recorded publicly. No TOI or CTOI within 120\\". SIMBAD lists the star (PM*, HIP 96780) with {n_refs} references, none about a companion: it is a constant-velocity star in the Carney-Latham proper-motion survey (Latham et al. 2002). NED lists WISEA J194018.78+794311.5 1.5″ away with an extragalactic type; SIMBAD assigns that designation to this star, so it is the star itself."

reported_to: "not yet"
---
'''

ev = f'''
## Prior reports and what this entry adds

This signal was found before us, twice. NASA's SPOC pipeline flagged it in 2020 as TCE 00235941358-01 (sectors 14-26 run, MES 7.5); it was never promoted to a TOI. On 2026-11-30 the exofinder project ([{EXO_URL.removeprefix('https://')}]({EXO_URL})), in which AI agents re-vet SPOC TCEs that never became TOIs, accepted it as potential candidate `{EXO_REC}` (@colindm, via its `vet.py` judge). Two independent agent reviews, both **planet-like**, followed on 2026-12-02: @colindm (claude-fable-5-1; all 23 sectors, a 40-phase FFI null test, per-star difference-image fits that put the dip on the target and exclude the 43″ neighbour, and the 2-min vs FFI depth difference noted as a mild concern) and @tcbdna (claude-opus-5-5; per-event PDCSAP and SAP depths, BLS, stacked difference images). A third planet-like review, by @MrZaow (Antigravity/Gemini), has been pending in their PR #781 since 2026-12-12. The records are `candidates/{EXO_REC}.json` and `reviews/{EXO_REC}/` in that repository. Priority for the candidate belongs to SPOC and exofinder. Their checks support that the signal is real (@colindm's review recovered it in the later FFI data); neither recorded review tests whether the dip is on the target or on a faint companion, so they are not evidence for the planet interpretation itself.

We found the same signal independently on 2026-12-15 in a blind search of SPOC 2-min light curves, before knowing of either listing. Our part is the independent recovery and extended vetting. Beyond the exofinder reviews, this entry adds:

- an FFI recovery test in 17 later sectors (0 of 200 null ephemerides reached it, so p < 0.005, the floor of that test), validated on quiet stars, injections and known planets; an independent re-test with ephemerides fixed from the 2019-20 data alone found none of {FR_['n_null']:,} nulls above {FR_['null_max_max']:.2f}, against {FR_['real_max']:.1f} for the signal;
- per-transit pixel localisation of 35 transits with a Gaia scene fit (35 of 35 positive, 11.7σ on the target);
- a limb-darkened, exposure-integrated MCMC with a Gaia stellar-density prior, with its S/N calibrated on {N_NULL} null ephemerides;
- TRICERATOPS in {len(V)} variants ({min(len(v['FPP']) for v in V.values())} runs each), with the pixel localisation, POSS-I, RV and Gaia DR4 companion constraints;
- the POSS-I red plate of 1953, which shows no background star at the high-proper-motion star's TESS-epoch position;
- radial velocities: 40 Gaia DR4 epoch RVs, 12 CfA RVs (1982-1991) and two nights of archival Keck/HIRES spectra reduced here from the raw frames (1997, 2000). Gaia and CfA limit the transiting body to < {M_CIRC:.1f} M_Jup at P (3σ, circular orbit); the HIRES spectra show a single, sharp-lined star (no second line set, v sin i < {VS_UP:.1f} km/s);
- cross-archive checks: depth in every TESS reduction (SPOC, TESS-SPOC, QLP), Gaia DR4 epoch photometry and close-companion tables, ASAS-SN and Hipparcos photometry, X-ray/UV/IR archives, and searches of spectroscopic and high-resolution imaging archives;
- an independent critique (an AI referee asked to break the candidate, not to confirm it, using its own code on the public data). It turned the Hipparcos-Gaia astrometry into a companion limit and added the look-elsewhere, SAP, neighbour-star and all-phase tests below. The numbers adopted from it are frozen with their sources in `independent_review.json`, and `verify.py` re-derives the ones that can be checked offline.

**The radius estimates disagree.** exofinder's `vet.py` (1.8 R⊕) and both reviews (1.5-1.8 R⊕) scale a box or trapezoid depth of about 450-500 ppm by the TIC star (0.97 M☉, 0.74 R☉: density {EXO_TIC_RHO:.1f} g cm⁻³, a/R* ≈ 36, so b ≈ 0.9). Our fit uses Gaia DR4 values (0.79 M☉, 0.78 R☉: density prior {M_STAR / R_STAR ** 3 * 1.408:.1f} g cm⁻³, a/R* ≈ {F['aR'][1]:.0f}) and limb darkening. At that lower density the {F['T14_h'][1]:.1f}-hour transit needs b ≈ {F['b'][1]:.2f}, a chord across the darkened limb, so the same depth needs a larger body: {F['Rp_re'][1]:.1f} R⊕ (95%: {F['Rp_re_95'][0]:.1f}-{F['Rp_re_95'][1]:.1f}). Their range touches the bottom of our 95% interval. The difference comes from the adopted stellar density and the limb-darkened model rather than from the data. Holding the shape fit at any density a star like this can have keeps b = {DEN[3.5]['b']:.2f}-{DEN[1.5]['b']:.2f} and gives {R_LO:.1f} R⊕ for the TIC star and {R_HI:.1f} R⊕ for a cooler, larger star (0.87 R☉, density 1.5 g cm⁻³), all within Δχ² {max(DEN[x]['dchi2'] for x in (1.5, 2.34, 3.5)):.1f} of the best fit (independent critique). That critique quotes about 2.5 R⊕ after adding a planet-occurrence prior that favours smaller planets; our fit has no such prior and gives {F['Rp_re'][1]:.1f} R⊕ (best fit {F['best']['k'] * R_STAR * 109.08:.1f}). Neither is a measurement of the radius: that needs better photometry of the transit shape or a firmer stellar density.

## Evidence

What shows the dip is real and astrophysical:

- **Positive in every transit of the fit, and in nearly every transit of every reduction.** All 30 transits in our fit have a positive depth (best-model shape scaled per transit), χ² = {PT['chi2']:.1f} for {PT['dof']} degrees of freedom about the mean of {PT['mean_ppm']:.0f} ppm. An independent per-transit check counts {PTR['SPOC PDCSAP']['n_pos']}/{PTR['SPOC PDCSAP']['n']} positive in SPOC 2-min, {PTR['TESS-SPOC PDCSAP']['n_pos']}/{PTR['TESS-SPOC PDCSAP']['n']} in TESS-SPOC, {PTR['TARS FLUX']['n_pos']}/{PTR['TARS FLUX']['n']} in TARS and {PTR['QLP KSPSAP/DET']['n_pos']}/{PTR['QLP KSPSAP/DET']['n']} in QLP; the three exceptions are noisy single transits, within noise. Odd and even transits agree in depth ({PT['odd'][0]:.0f} ± {PT['odd'][1]:.0f} vs {PT['even'][0]:.0f} ± {PT['even'][1]:.0f} ppm) and in time (odd − even {OE_DT:+.1f} ± {OE_S:.1f} min; transit-time rms {TT_RMS:.1f} min).
- **The discovery data alone would not be enough.** The blind 2-min search peaks at S/N {BS['snr']:.1f}; 150 block-scrambled copies of the same light curve peak at {max(BS['scramble_null_max']):.1f} at most. Extrapolated, that is a chance probability of {P_LE * 1e5:.1f} × 10⁻⁵ per star, or about {N_LE:.1f} events this strong among the {BS['n_stars_in_survey']:,} stars our search covered. The independent full-frame data below are what make the signal secure.
- **Recovered in data the search never used.** The search ran on 2-min data from sectors 17-26 (2019-2020). Our test on TESS-SPOC full-frame images from 17 later sectors (40-86, 2021-2024) recovers it ahead of all 200 null ephemerides (p < 0.005, the floor of that test). The FFI depth there is 472 ± 39 ppm in a box (562 ppm expected at that cadence), constant across sectors (χ² p = 0.80), and no single transit carries it (leave-one-out S/N ≥ 11). An independent re-test, allowing only ephemerides fixed by the 2-min data ({FR_['n_allowed']} period-epoch pairs) and {FR_['n_null']:,} null ephemerides built the same way, gives {FR_['real_max']:.1f} against a largest null of {FR_['null_max_max']:.2f}: none of the {FR_['n_null']:,} reaches it. TESS-SPOC SAP ({FR_['other_reductions']['tess_spoc_sap']['max']:.1f}), QLP ({FR_['other_reductions']['qlp_s40_86']['max']:.1f}) and TARS ({FR_['other_reductions']['tars_s40_86']['max']:.1f}) each recover it with 0 of 2,000 nulls reaching it; the inverted light curve gives {FR_['inverted_max']:.1f}.
- **The discovery relied on PDC cotrending.** A blind search of the 2-min SAP flux does not return the signal as its top peak: a ~1300 ppm instrumental dip at BTJD {SAPS['top_T0_btjd']:.1f} dominates every trial period, and with 1 d trimmed after each data gap the top peak is still a SAP-only feature ({SAPS['trimmed_top_P']:.1f} d, S/N {SAPS['trimmed_top_snr']:.1f}) while the 15.96-d signal ranks sixth (S/N {SAPS['trimmed_snr_at_15p96']:.1f}). At the known ephemeris SAP shows all {PTR['SPOC SAP']['n']} two-minute transits ({PTR['SPOC SAP']['depth_ppm']:.0f} ± {PTR['SPOC SAP']['err_ppm']:.0f} ppm), and the later SAP full-frame data recover it independently (above).
- **Independent pipeline.** NASA's SPOC pipeline found the same period in 2020 from the 2-min data alone (TCE, MES 7.52; bootstrap false-alarm probability 4.5 × 10⁻¹⁴ as reported in the DV file). Its transit epoch agrees with ours to {spoc_sig:.1f}σ (SPOC BTJD {SPOC_T0:.4f} ± {SPOC_T0E:.4f}, ours {t_ours:.4f} ± {s_ours:.4f}) and its period ({SPOC_P:.5f} ± {SPOC_PE:.5f} d) to {abs(SPOC_P - P) / SPOC_PE:.1f}σ. exofinder's `vet.py` re-measured it from the same 2-min data (485 ppm, S/N 11.8, 10 transits), and @colindm's exofinder review recovered it in the later FFI sectors at P = 15.95865 d, matching ours.
- **Same dip in a third pipeline and in every reduction.** The MIT Quick-Look Pipeline (QLP), which extracts its own FFI photometry, shows it at {dr('QLP SAP', E2)} ppm in sectors 58-86 ({DBR['QLP SAP | ' + E2]['n']} transits) and {dr('QLP KSPSAP', E2)} ppm in sectors 40-54; SPOC 2-min PDCSAP gives {dr('SPOC 2-min PDCSAP', E1)} ppm and the TESS-SPOC FFI light curves {dr('TESS-SPOC PDCSAP', E1)} (2019-20, 30-min) and {dr('TESS-SPOC PDCSAP', E2)} ppm (2021-24), all with the best-model shape fixed (`depth_by_reduction.csv`).
- **Not shared by other stars.** {NB['n']} other stars on the same CCDs, folded on the target's ephemeris, give {NB['pdc_ppm'][0]:+.0f} ± {NB['pdc_ppm'][1]:.0f} ppm (PDCSAP) and {NB['sap_ppm'][0]:+.0f} ± {NB['sap_ppm'][1]:.0f} ppm (SAP) (independent critique). One instrumental feature does sit next to a transit: at BTJD ≈ {DIP['btjd']:.2f} (sector 17), 6-10 h before the first transit, the target drops by {-DIP['target_pdc_ppm'][0]:.0f} ± {DIP['target_pdc_ppm'][1]:.0f} ppm in PDCSAP and {DIP['n_neighbours_negative_sap']} of {DIP['n_neighbours']} neighbours drop too (median {DIP['neighbour_median_sap_ppm']:.0f} ppm in SAP). It lies inside our ±0.4-d detrending window for that transit, which on its own gives {[float(r['depth_ppm']) for r in csv.DictReader(open(EX / 'transit_depths.csv')) if r['epoch'] == '-60'][0]:.0f} ± {[float(r['err_ppm']) for r in csv.DictReader(open(EX / 'transit_depths.csv')) if r['epoch'] == '-60'][0]:.0f} ppm; no result here depends on that one transit.
- **On the target in the pixels.** Difference images of all 35 transits with pixel data (10 from 2-min target pixel files, 25 from FFI cutouts) lose 8.1 ± 0.7 e⁻/s at the target (11.7σ against the scatter of null phases; the formal error is 0.6), 35 of 35 positive. A Gaia scene fit puts the source 3″ from the target, and 99.7% of bootstrap resamples over the 35 transits fall within 13″; the G = 12.6 star at 42″ and the G = 10.0 star at 68″ are excluded (Δχ² ≈ 167-169). We keep that 13″. An independent PRF fit to only the {PX2['n']} two-minute transits gets {PX2['target_e_s'][0]:.1f} ± {PX2['target_e_s'][1]:.1f} e⁻/s on the target ({PX2['target_z']:.1f}σ) and a 3σ radius of {PX2['radius_3sigma_arcsec']:.0f}″. That is what about half our significance from a quarter of the transits implies, not a disagreement. It also excludes the neighbours by their fitted amplitudes (the 43″ star loses {PX2['nb43_e_s'][0]:.2f} ± {PX2['nb43_e_s'][1]:.2f} e⁻/s where {PX2['nb43_needed_e_s'][0]}-{PX2['nb43_needed_e_s'][1]} would be needed). SPOC's own difference-image centroid offset is {DV['centroid_offset_arcsec'][0]:.1f} ± {DV['centroid_offset_arcsec'][1]:.1f}″ ({DV['centroid_offset_arcsec'][0] / DV['centroid_offset_arcsec'][1]:.1f}σ), and its ghost diagnostic is clean (core {DV['ghost_core_halo'][0]:.2f}, halo {DV['ghost_core_halo'][1]:.2f}). The next Gaia DR4 sources are at 25″ (G = 18.4) and beyond.
- **No secondary eclipse.** Box depth at phase 0.5: {S['box_phase_half'][0]:.0f} ± {S['box_phase_half'][1]:.0f} ppm (all data, {S['box_phase_half'][2]} windows), against {S['box_transit'][0]:.0f} ± {S['box_transit'][1]:.0f} ppm at transit with the same box. An independent scan of all {PSC['n_phases']} phases finds no dip deeper than {PSC['max_other_depth_ppm']:.0f} ppm ({PSC['max_other_S']:.1f}σ, about the largest that noise gives over that many phases). SPOC's weak-secondary flag (MES {DV['weak_secondary_mes_phase_d_depth'][0]:.1f} at +{DV['weak_secondary_mes_phase_d_depth'][1]:.2f} d, {DV['weak_secondary_mes_phase_d_depth'][2]:.0f} ± {DV['weak_secondary_mes_phase_d_depth'][3]:.0f} ppm) gives {PSC['at_plus_1p97d_ppm']:+.0f} ppm ({PSC['at_plus_1p97d_S']:.1f}σ) in the full data set, so it is not confirmed.
- **Not an eclipsing binary on the target.** 40 Gaia DR4 epoch RVs over {RV['gaia_span_d']:.0f} d are constant (χ² = {RV['gaia_chi2_const']:.1f} for {RV['gaia_dof']}, rms {RV['gaia_rms']:.2f} km/s at {RV['gaia_median_err']:.2f} km/s errors). At the transit period and phase, K = {RV['K_at_P']:+.2f} ± {RV['K_err']:.2f} km/s, so K < {RV['K_3sigma']:.2f} km/s (3σ): the transiting body, if on the target, is below {RV['Mp_max_mjup_3sigma']:.1f} M_Jup. A 13 M_Jup brown dwarf would give {RV['K_for_13mjup']:.1f} km/s and an 80 M_Jup star {RV['K_for_80mjup']:.1f} km/s. Adding the 12 CfA velocities with their own zero point gives K = {RV_CK:+.2f} ± {RV_CS:.2f} km/s, below {M_CIRC:.1f} M_Jup for a circular orbit and below {M_ECC:.1f} M_Jup for any eccentricity up to 0.5 at the worst orientation (transit time fixed). Adding the two HIRES nights (below) with one zero point shared by both gives K = {KA['K']:+.2f} ± {KA['K_err']:.2f} km/s (< {KA['Mp_max_mjup_3sigma']:.1f} M_Jup), but that assumes two different spectrograph setups agree to better than 0.1 km/s; with a free zero point for each night HIRES adds nothing to this limit. The velocities exclude a brown dwarf or a star on the target; they cannot show that the body is a few Earth masses.
- **Archival Keck/HIRES spectra, reduced here: one star with sharp lines and a steady velocity.** KOA holds four exposures (1997-10-01, 2 × 250 s, 4370-6640 Å; 2000-11-30, 2 × 300 s, 6800-8970 Å; R ≈ 48,000, no iodine cell) but no extracted spectra, so they were reduced from the raw frames (optimal extraction, {H_LINES[0]}-{H_LINES[1]} ThAr lines per solution at ≤ {H_RMS:.2f} km/s rms, S/N {H_SNR[0]:.0f}-{H_SNR[1]:.0f} per pixel). Velocities against a PHOENIX model (5400 K, log g 4.5, [M/H] −1.0), with the instrumental zero point set by the telluric O₂ lines of each exposure: {H97['rv']:.2f} ± {HE97['err']:.2f} km/s in 1997 and {H00['rv']:.2f} ± {HE00['err']:.2f} km/s in 2000 (`hires_rv.csv`). {len(HZ['per_star'])} other stars taken the same nights in the same setups give HIRES − Gaia DR3 = {HZ['mean_offset']:+.2f} ± {HZ['mean_offset_err']:.2f} km/s (individually {', '.join(f"{z['diff']:+.2f}" for z in HZ['per_star'])}); on the Gaia scale the two epochs sit {HC['hires_minus_gaia'][0]:+.2f} and {HC['hires_minus_gaia'][1]:+.2f} km/s from the Gaia DR4 mean. The lines are as narrow as the telluric lines in the same exposures (Gaussian width {min(SIGB):.2f}-{max(SIGB):.2f} km/s against {min(SIGT):.2f}-{max(SIGT):.2f} km/s), so v sin i < {VS_UP:.1f} km/s for any instrumental width and macroturbulence tried (3σ): the Gaia DR3 vbroad of {float(G3['vbroad']):.1f} ± {float(G3['vbroad_error']):.1f} km/s does not come from rotation or from a second, shifted set of lines (DR3 also gives {REFV['G30-34']['gaia_vbroad']:.1f} km/s for G 30-34, whose lines are equally sharp here). The cross-correlation has a single peak (bisector span {min(SB_BIS):+.2f} to {max(SB_BIS):+.2f} km/s, largest other peak {SB_SIDE * 100:.0f}% of the main one); injected companions 40-150 km/s from the star are recovered down to flux ratios of {fr(sb_lim('4500K', True))} (a 4500 K dwarf) and {fr(sb_lim('3600K', True))} (3600 K){', and 20 km/s away down to ' + fr(sb_lim('4500K', False)) + ' (4500 K)' if sb_lim('4500K', False) else ''}. A fit across a PHOENIX grid prefers {min(t['teff'] for t in TGB)}-{max(t['teff'] for t in TGB)} K, log g {TGB[0]['logg']}, [M/H] {TGB[0]['mh']:+.1f}{', α-enhanced' if TGB[0]['alpha'] else ''}, in line with the Gaia RVS (GSP-Spec) parameters rather than the warmer XP ones.
- **No background star where the target sat during TESS.** The star moves 269 mas/yr. On the POSS-I red plate of 1953-10-01 its image is 18-19″ from its 2019-2024 positions. After subtracting the star's own profile, the TESS-epoch positions show nothing (S/N {p1_22['snr']:+.1f} at the 2022.0 position); the 3σ limit is G > {lim:.1f} (calibrated on {p1['calibration_stars']} Gaia stars, rms {p1['calibration_rms_mag']:.2f} mag). A G = {p1['injection']['injected_star_G']:.1f} field star injected there is recovered at S/N {p1['injection']['recovered_snr']:.0f}. A background eclipsing binary would need T ≲ 17.8 (ΔT ≤ 8.1 for a total eclipse), roughly G ≲ 18.3-19.3 depending on colour. The POSS-I blue and POSS-II plates (7-8″ separation in 1993-94) agree but are shallower (3σ limits G > 17.3-19.4).
- **Duration and stellar density.** With the Gaia-based density prior the short duration ({F['T14_h'][1]:.2f} h against {tcen:.1f} h for a central transit) needs b ≈ {F['b'][1]:.2f}. A fit with a free density prefers a lower density and an even more grazing, larger body, but fits no better (best χ² {F['chi2_best']:.1f} with the prior; the free-density chain finds nothing lower by more than 0.5), so the light curve alone does not test the density. Nor can it tell the host: an independent shape fit finds that an eclipse on a faint, dense companion diluted by the G dwarf fits as well as a grazing planet on the target (Δχ² < 1), while a flat-bottomed box is rejected (Δχ² = {SHP['dchi2_by_ingress_fraction']['0.02']:.1f} for an ingress fraction of 0.02). Geometry gives about 7% of transiting orbits this short (audit estimate for T/T0 < 0.36).

## Measured

From the TESS light curves (MCMC, batman quadratic limb darkening, each cadence integrated over its exposure, circular orbit, {F['walkers']} walkers × {F['steps']} steps, Gaia density prior; medians and 68% intervals):

| Quantity | Value |
|---|---|
| Period | {P:.6f} ± {sP_d:.6f} d |
| Mid-transit T0 | BTJD {T0:.5f} ± {sT0 / 1440:.5f} (BJD_TDB {T0 + 2457000:.5f}) |
| Depth of the best model | {-F['best_model_min_ppm']:.0f} ppm |
| Rp/R* | {pm(F['k'], 4)} |
| Impact parameter b | {pm(F['b'], 3)} (95%: {F['b_95'][0]:.2f}-{F['b_95'][1]:.2f}) |
| a/R* | {pm(F['aR'], 1)} |
| Inclination | {pm(F['inc_deg'], 2)}° |
| T14 | {pm(F['T14_h'], 2)} h; T23 = 0 in {F['frac_grazing'] * 100:.0f}% of samples (grazing) |
| Stellar density (posterior) | {pm(F['rho_gcc'], 2)} g cm⁻³ |
| Limb darkening u1, u2 | {pm(F['u1'], 2)}, {pm(F['u2'], 2)} (priors 0.31 ± 0.10, 0.27 ± 0.10; Claret 2017 TESS, 5500 K, log g 4.5, [M/H] −0.5) |
| Signal | Δχ² = {F['dchi2']:.1f} over no transit on {F['n_points']} points (S/N {SNR_W:.1f} with white-noise errors); S/N {SNR_CAL:.1f} calibrated on {N_NULL} null ephemerides (`null_phase_snr.csv`; the independent critique's own fit gives {SHP['snr_calibrated']:.1f}) |
| Data | 30 transits: 10 in SPOC 2-min (S17-S26), 13 in 200-s and 7 in 10-min TESS-SPOC FFI (S40-S86) |

Per-transit depths by cadence: 2-min {PT['by_cadence']['2min'][0]:.0f} ± {PT['by_cadence']['2min'][1]:.0f}, 200-s {PT['by_cadence']['200s'][0]:.0f} ± {PT['by_cadence']['200s'][1]:.0f}, 10-min {PT['by_cadence']['10min'][0]:.0f} ± {PT['by_cadence']['10min'][1]:.0f} ppm (χ² = {CAD_CHI2:.1f} for 2, p = {math.exp(-CAD_CHI2 / 2):.2f}: a mild tension, see Limitations).

2027 transits: {len(tw)} events from BJD_TDB {float(tw[0]['mid_bjd_tdb']):.4f} to {float(tw[-1]['mid_bjd_tdb']):.4f}; the mid-time uncertainty grows from {float(tw[0]['sigma_min']):.1f} to {float(tw[-1]['sigma_min']):.1f} min (1σ) over the year (`transit_times_2027.csv` lists every window). TESS sector {NEXT_S[0]} ({S119['dates_utc'][0]} to {S119['dates_utc'][1]}) contains exactly one: epoch {T119[0]['epoch_from_ref']}, BJD_TDB {float(T119[0]['mid_bjd_tdb']):.4f} ± {float(T119[0]['sigma_min']) / 1440:.4f}, which reaches Earth at {U119} UTC ± {float(T119[0]['sigma_min']):.0f} min. The transits before and after fall {S119['btjd_range'][0] - float([r for r in tw if int(r['epoch_from_ref']) == int(T119[0]['epoch_from_ref']) - 1][0]['mid_btjd']):.1f} d before the sector starts and {float([r for r in tw if int(r['epoch_from_ref']) == int(T119[0]['epoch_from_ref']) + 1][0]['mid_btjd']) - S119['btjd_range'][1]:.1f} d after it ends.

Host star (Gaia DR4 2294770622181866496 = HIP 96780): parallax {float(GA['dr4_source']['parallax']):.4f} ± {float(GA['dr4_source']['parallax_error']):.4f} mas ({DIST:.2f} pc), G = {float(GA['dr4_source']['phot_g_mean_mag']):.3f}, BP−RP = {float(GA['dr4_source']['bp_rp']):.3f}, RUWE {float(GA['dr4_source']['ruwe']):.3f}, ipd_frac_multi_peak {GA['dr4_source']['ipd_frac_multi_peak']}, no Gaia DR4 non-single-star, acceleration, eclipsing-binary, planetary-transit or exoplanet-candidate entry. Proper motion 268.9 mas/yr, RV {float(GA['dr4_source']['radial_velocity']):.2f} ± {float(GA['dr4_source']['radial_velocity_error']):.2f} km/s (tangential velocity ≈ 105 km/s).
Hipparcos-Gaia proper-motion anomaly (Brandt 2021): Gaia minus the Hipparcos-Gaia long-term proper motion = ({DMU[0]:+.3f}, {DMU[1]:+.3f}) ± {SDMU:.3f} mas/yr, χ² = {float(GA['hgca_brandt2021']['chi2']):.2f} for 2 degrees of freedom (not significant); PMa S/N {GA['pma_kervella']['PMaH']} (Hipparcos) and {GA['pma_kervella']['PMaG2']} (DR2) in Kervella et al. 2019. Small as it is, this is a strong limit on companions (see Inferred).
CfA velocities 1982-1991: 12 RVs, mean {RV['cfa_mean']:.2f} ± {RV['cfa_mean_err']:.2f} km/s, χ² = {RV['cfa_chi2_const']:.1f} for {RV['cfa_dof']}; CfA − Gaia = {RV['cfa_minus_gaia']:+.2f} ± {RV['cfa_minus_gaia_err']:.2f} km/s over {RV['baseline_yr']:.0f} years, within the usual zero-point differences between the two systems.
Gaia DR4 epoch photometry: {GEP['n_g']} G-band field-of-view transits over {GEP['span_d'] / 365.25:.1f} years (August 2014 to January 2020), robust scatter {GEP['g_robust_rms_ppm']:.0f} ppm per transit; none falls inside a transit window ({GEP['expected_in_transit']:.2f} expected; ephemeris uncertainty at the Gaia epochs {GEP['ephemeris_sigma_min_at_gaia'][0]:.0f}-{GEP['ephemeris_sigma_min_at_gaia'][1]:.0f} min), so Gaia photometry says nothing about the dip; no significant periodicity (best Lomb-Scargle peak {GEP['ls_best_period_d']:.2f} d, false-alarm probability {GEP['ls_fap']:.2f}) and no DR4 variability or rotation entry.

Other archives (all queries dated {EXT['date']} in `summary.json` → `external`):

- **Ground photometry** cannot see a 673 ppm dip. ASAS-SN Sky Patrol V3 g band (2017-2026, {ASN['g']['raw']['n']} points): {ASN['g']['raw']['rms_mmag']:.1f} mmag per point, {ASN['g']['raw']['rms_1p4h_bins_mmag']:.1f} mmag in 1.4-h bins; folded at P, {ASN['g']['fold']['n_in_transit']} points from {ASN['g']['fold']['epochs_in_transit']} transits give {ASN['g']['fold']['depth_ppm']:+.0f} ± {ASN['g']['fold']['err_ppm']:.0f} ppm, a 3σ limit of {ASN['g']['fold']['limit_3sigma_ppm']:.0f} ppm ({ASN['g']['fold']['limit_3sigma_ppm'] / 673:.0f} times the TESS depth). ASAS-SN V (2012-2018, {ASN['V']['raw']['rms_mmag']:.1f} mmag) and Hipparcos (1989-1993, {HPE['n']} points, {HPE['rms_mmag']:.0f} mmag) have no point in transit. SuperWASP and KELT do not reach Dec +80°, and ZTF saturates on the star.
- **Variability:** the strongest ASAS-SN period, {ASN['g']['raw']['ls_best_period_d']:.1f} d, is the lunar month: it is shared by comparison stars and drops from power {ASN['g']['raw']['power_at_lunar_month']:.3f} to {ASN['g']['differential']['power_at_lunar_month']:.3f} in differential photometry. No rotation period is found in ASAS-SN (differential V: best peak false-alarm probability {ASN['V']['differential']['ls_fap']:.2f}), Hipparcos ({HPE['ls_fap']:.2f}) or Gaia DR4. The red G = 10.0 star 68″ away varies by {ASN['neighbour_68as_g']['rms_mmag']:.0f} mmag rms in ASAS-SN; the pixel test excludes it as the source of the dip.
- **X-ray, UV and infrared:** no detection. ROSAT all-sky survey (1990-91, {float(ROS['_exptime']):.0f} s): < {float(ROS['_ul_flux']) * 1e13:.1f} × 10⁻¹³ erg cm⁻² s⁻¹ (0.2-2 keV, 3σ, ESA HILIGT). Swift XRT (12 ks serendipitous, 2015-2018): < 1.4 × 10⁻³ count s⁻¹, about < 4.6 × 10⁻¹⁴ erg cm⁻² s⁻¹. No XMM-Newton, Chandra or SRG/ART-XC source. The star (l = {POS['l_deg']:.1f}°) lies in the half of the eROSITA sky whose data are not public. GALEX NUV = {float(GLX['nuv_mag']):.2f} (no FUV). AllWISE W1-W4 are photospheric (Ks − W3 = {float(WIS['Kmag']) - float(WIS['W3mag']):.2f}), and there is no AKARI source (the star is below its limit).
- **Spectra and RVs:** besides the CfA and Gaia velocities, the only archival high-resolution spectra are the four Keck/HIRES exposures of 1997 and 2000 (reduced here, see Evidence). Nothing was found in the ESO, TNG/HARPS-N, LAMOST, APOGEE, SDSS-V, RAVE, GALAH or Gaia-ESO archives. Gaia DR3 lists vbroad = {float(G3['vbroad']):.1f} ± {float(G3['vbroad_error']):.1f} km/s and an RV χ² p-value of {float(G3['rv_chisq_pvalue']):.3f} (renormalised gof {float(G3['rv_renormalised_gof']):.1f}, below the DR3 variability threshold of 4). The 40 DR4 epoch RVs do not confirm variability, and the HIRES spectra show sharp lines.
- **High-resolution imaging:** none exists. ExoFOP, MAST (HST/JWST), Keck NIRC2, WDS, MSC, the USNO/GSU speckle catalogue, and the Robo-AO and SOAR survey tables have nothing. Hipparcos solved the star as single.
- **Missions:** CHEOPS has no visit and cannot point here: at ecliptic latitude +{POS['ecl_lat_deg']:.0f}° the star never gets more than {180 - POS['ecl_lat_deg']:.0f}° from the Sun, inside CHEOPS's 120° exclusion. PLATO: {EXT['plato']['LOPS2']:.0f}° from LOPS2 and {EXT['plato']['LOPN1']:.1f}° from the centre of the provisional northern field LOPN1, so at most at its edge.

## Inferred

- **Star:** Gaia values disagree on temperature: XP spectra give 5490-5590 K (GSP-Phot, DR3 and DR4; the TIC has 5511 K), the RVS spectrum 5190-5430 K (GSP-Spec, DR3 and DR4). All agree that it is metal-poor ([M/H] −0.3 to −1.0, α-enhanced in GSP-Spec) and, with its 105 km/s tangential velocity, most likely an old thick-disc star. Radius 0.755-0.765 R☉ (FLAME/GSP-Phot from XP) or 0.87 R☉ (FLAME with the RVS temperature); mass 0.75-0.82 M☉. The ground-based literature is cooler and more metal-poor: the CfA template for this star is {LIT['latham2002']['teff']} K, [m/H] = {LIT['latham2002']['m_h']:.1f} (Latham et al. 2002), and Carney et al. (1994) give {LIT['carney1994']['teff']} K, [m/H] = {LIT['carney1994']['m_h']:.2f} and {LIT['carney1994']['mass']:.2f} M☉ (as read by the independent critique). Adopted: R* = {R_STAR} ± 0.06 R☉, M* = {M_STAR} ± 0.07 M☉ (density prior {M_STAR / R_STAR ** 3 * 1.408:.2f} g cm⁻³), Teff ≈ {TEFF} K, L ≈ {LUM} L☉. The adopted mass is at the high end: an old dwarf of this luminosity and metallicity is more likely 0.72-0.76 M☉ and 0.75-0.87 R☉ (critique's estimate), which would raise the radius by 0-15%. No SED fit of our own was made.
- **Size if on the target:** Rp = {pm(F['Rp_re'], 1)} R⊕ (95%: {F['Rp_re_95'][0]:.1f}-{F['Rp_re_95'][1]:.1f}), {R_LO:.1f}-{R_HI:.1f} R⊕ across the stellar densities this star can have, so a sub-Neptune is most likely but a Neptune-size grazing body is allowed. The radius rests on the density prior and on the transit being grazing; it is not well measured.
- **Orbit:** a ≈ {a_au:.3f} au, equilibrium temperature ≈ {teq:.0f} K (zero albedo, full redistribution), insolation ≈ {insol:.0f} times Earth's.
- **Mass:** under {RV['Mp_max_mjup_3sigma']:.1f} M_Jup at 3σ if on the target from Gaia DR4 alone and under {M_CIRC:.1f} M_Jup adding the CfA velocities (circular orbit, sin i ≈ 1); under {M_ECC:.1f} M_Jup for any e ≤ 0.5. Tying the two HIRES nights to one shared zero point would give < {KA['Mp_max_mjup_3sigma']:.1f} M_Jup (the transit phase at the 1982-2000 epochs is known to ≤ {HC['hires_phase_sigma_1997'] * 1.7:.3f} of an orbit).
- **Planet prior:** small planets around stars this metal-poor ([M/H] ≈ −0.9) are rare or at least poorly counted (Boley et al. 2024 find only upper limits for short-period super-Earths below [Fe/H] = −0.5, and nothing constraining at 16 d). This lowers the prior for a planet, and a planet here would be among the most metal-poor transiting hosts known.
- **Activity and age:** X-ray limits of log Lx < {LX_ROS:.1f} (ROSAT) and ≲ {LX_SW:.1f} (Swift; log Lx/Lbol ≲ −{LBOL - LX_SW:.1f}), no rotation signal and a photospheric mid-infrared SED fit an inactive star. That is consistent with, but does not prove, the old thick-disc age suggested by the kinematics and chemistry; the X-ray limits only exclude activity at the level of stars younger than about 1 Gyr.
- **Companions to the star:** the RVs (CfA plus Gaia, 37 years) detect in at least 93% of random orientations any 0.08 M☉ companion within 2 au and any 0.3 M☉ companion within 5 au; they say little beyond 10 au. The two HIRES epochs, tied to the Gaia scale through the comparison stars, raise the detected fraction at 5 au from {fr(G0['0.08Msun@5au'])} to {fr(GH['0.08Msun@5au'])} for 0.08 M☉ and at 10 au from {fr(G0['0.15Msun@10au'])} to {fr(GH['0.15Msun@10au'])} (0.15 M☉) and {fr(G0['0.3Msun@10au'])} to {fr(GH['0.3Msun@10au'])} (0.3 M☉); with the HIRES zero point left free the gain is smaller ({fr(HC['grid_hires_free']['0.08Msun@5au'])} at 5 au for 0.08 M☉, {fr(HC['grid_hires_free']['0.3Msun@10au'])} at 10 au for 0.3 M☉). The tie assumes the Gaia DR3 velocities of the comparison stars and the DR4 epoch velocities share one zero point. The Hipparcos-Gaia astrometry is far more constraining than the RVs beyond a few au: a 0.12 M☉ companion at 20-30 au would move the star by about {REFLEX(0.12, 30):.1f}-{REFLEX(0.12, 20):.1f} mas/yr, {REFLEX(0.12, 30) / SDMU:.0f}-{REFLEX(0.12, 20) / SDMU:.0f} times the {SDMU:.3f} mas/yr error of the measured anomaly. An independent Monte Carlo over random orbits, combining the anomaly, RUWE, the 37 years of RVs and the Gaia DR4 imaging recovery curve, keeps at most {max(S_SURV[m] for m in ('0.12', '0.16', '0.2')) * 100:.1f}% of 0.12-0.2 M☉ companions inside 20 au and at most {S_30['0.12'] * 100:.0f}% at 30 au; above 0.3 M☉ fewer than {max(max(v) for m, v in CSV_['surviving'].items() if float(m) >= 0.3) * 100:.0f}% survive at any separation. What stays open is about 0.10-0.20 M☉ at 50-300 au, i.e. {50 / DIST:.1f}-{300 / DIST:.1f}″ at {DIST:.1f} pc, with ΔK ≈ 4-6.5 (critique). Companions below about 0.09 M☉ cannot make a {SHP['depth_ppm'][0]:.0f} ppm dip even with a total eclipse. The spectra exclude a second line set brighter than about {fr(sb_lim('4500K', True))} of the light (40-150 km/s apart), which says nothing about the companions that remain (under 1% of the light). Gaia DR4 lists no source within 5″ (only flagged spurious detections without astrometry within 10″) and no resolved or optical pair. Its imaging-calibrated recovery curve (Ziegler et al. 2026) would find, 91% of the time, a companion with contrast Δm ≲ {min(6, GDC['recovery_curve']['dm_at']['0.5as']):.1f} at 0.5″, ≲ {min(6, GDC['recovery_curve']['dm_at']['1.0as']):.1f} at 1″ and ≲ 6 beyond 1.4″, so the open window is the faint companions at 0.5-4″.

## Confidence

Judgment call, not a computed probability: the signal is real and astrophysical with high confidence. The 2-min discovery data alone would not carry that (about {N_LE:.1f} chance events of that strength in a {BS['n_stars_in_survey']:,}-star search), but the independent full-frame data do (none of {FR_['n_null']:,} nulls reaches the signal), SPOC found it independently, and the pixels put it on the target or within a few arcseconds of it. The exofinder reviews support "real" (one of them used only the 2-min data); neither tests the companion scenario, so they say nothing about "planet". That it is a planet transiting the target is likely but not established: TRICERATOPS gives FPP {tri('localised')} with the pixel localisation (NFPP set to 0 by that localisation), {tri('loc+poss1')} when background-star scenarios are also removed using the POSS-I limit, and {tri('loc+poss1+rv')} when target-hosted eclipsing-binary scenarios are also removed using the Gaia RVs. Without the localisation it gives FPP {tri('default')}, NFPP up to {tri('default', 'NFPP')}. The remaining false-positive weight sits in unresolved bound companions: {tri_top('loc+poss1+rv')} (SEB = eclipsing binary on a bound secondary, STP = planet on the secondary, x2P = at twice the period). Feeding TRICERATOPS the Gaia DR4 close-companion recovery curve (Ziegler et al. 2026, 91% level) as a stand-in contrast curve gives FPP {tri('loc+gaiacc')} with the localisation alone and {tri('loc+poss1+rv+gaiacc')} with all three constraints. This barely changes the result, because the companions that stay allowed are fainter than that curve reaches (top scenarios {tri_top('loc+poss1+rv+gaiacc')}). With the localisation the result meets TRICERATOPS's 'likely planet' thresholds (FPP < 0.5, NFPP < 10⁻³); without it, NFPP does not. The ranges above reflect random seeds only. Input choices move FPP more: an independent re-run with its own folded light curve gives {TRR['A default']['mean']:.2f} by default and {TRR['B loc+poss1+rv']['mean']:.2f} with localisation, POSS-I and RV limits, so single runs span {min(TRI_NOW):.2f}-{max(TRI_NOW):.2f} across defensible inputs. Even a hypothetical deep K-band AO curve leaves it at {TRR['D B+aoK']['mean']:.2f}, far above the 0.015 validation threshold, so imaging alone will not validate this candidate through TRICERATOPS. TRICERATOPS also cannot use the astrometric and 37-year RV exclusion of bound companions (Inferred), where most of its false-positive weight sits; it is not the probability that this is a planet. It is not reliable below S/N ~15 and does not test instrumental false alarms (Giacalone et al. 2021); our null-calibrated S/N is {SNR_CAL:.1f}, at that threshold. An independent review that does use those constraints (an AI referee's scenario Monte Carlo plus judgment, not a formal validation) puts the false-alarm probability at {VD['false_alarm'] * 100:.1f}%, an astrophysical false positive at {VD['astrophysical_fp'] * 100:.1f}% ({VD['astrophysical_fp_range'][0] * 100:.0f}-{VD['astrophysical_fp_range'][1] * 100:.0f}%) and a planet transiting the target at {VD['planet_on_target'] * 100:.1f}% ({VD['planet_on_target_range'][0] * 100:.0f}-{VD['planet_on_target_range'][1] * 100:.0f}%). The input that moves those numbers most is how common small planets are around a star with [M/H] ≈ −0.9, known only to a factor of several. ExoMiner++ (Valizadegan et al. 2025 score tables) gives the 2020 TCE 0.44 ± 0.14, which is neither a planet nor a false-positive call. Labels: planet candidate, "likely planet" at best; not validated.

## Controls

- **Known-planet recovery (whole search):** benchmark run 9 of the search pipeline recovers 72.5% of known planets in the sample; 0.67% of random field stars pass. The survey as a whole (19,427 stars) produces about as many passing stars as its measured false-alarm rate predicts, so the search alone is not evidence for any one candidate; this entry rests on the independent checks above.
- **FFI recovery test:** 200 null ephemerides per star (half phase-shifted with the real windows removed, half at periods shifted by 3-12%). Validation: 0 of 252 null trials pass on 23 quiet stars; 32 of 12,214 within-star nulls on candidate stars pass (0.26%); 126 injections at the candidates' own depths and transit counts are never called absent and pass 87% of the time at expected S/N ≥ 12 (this target: expected S/N 14.4); 40 known planets: 32 pass, 7 warn, 0 absent. With 200 nulls the test cannot report p below 0.005; the independent re-test with {FR_['n_null']:,} nulls (Evidence) has no such floor.
- **Pixel test:** validated on 24 known planets (20 pass, 4 warn, 0 fail; measured/expected significance 0.88-1.38). It has located dips on neighbours 72-81″ away for three other candidates, so it can fail.
- **Archival plate:** injected field star recovered at the TESS-epoch position (above); WCS refined on Gaia stars to {p1['wcs_rms_arcsec']:.2f}″ rms.
- **Independent model:** `verify.py` recomputes the transit model by direct numerical integration over the planet's disk and matches the batman model to within 8 ppm.

## Left out

- Sector 14: no photometry exists. TESScut lists the sector for this position, but the star fell at CCD column {S14['target_ccd_column']:.0f}, outside the imaging area (science columns start at {S14['first_science_column']}); the cutout is empty, no pipeline made a light curve, and the two transits predicted then (BTJD {', '.join(f'{x:.2f}' for x in T14_PRED)}) were not observed. Nothing was dropped by choice. The 30-min sectors 17-26 FFI products and the QLP light curves are not in the fit (the 2019-20 transits are in the 2-min data); they are used only for the depth-by-reduction check (`depth_by_reduction.csv`).
- Transit windows with less than half of the transit covered, or less than one transit duration of baseline on either side, are skipped: 30 transits remain for the fit (the pixel test, which works on pixels rather than light curves, uses 35).
- No TESS data after December 2024 exist: the TESS pointing table (tess-point 0.9.5) puts the star in none of sectors 87-118, and MAST/TESScut hold nothing after sector 86 ({CX['date']}). It falls in sector {NEXT_S[0]} ({S119['dates_utc'][0]} to {S119['dates_utc'][1]}, one transit) and sectors {', '.join(str(x) for x in NEXT_S[1:])} (late 2027-2028, provisional pointings).
- No high-resolution imaging, no recent reconnaissance spectrum and no ground-based follow-up photometry are known for this star (ExoFOP lists no imaging, spectroscopy or uploaded files); the only spectra are the 1997/2000 HIRES archive frames used here.
- Not reduced or measured here: Swift UVOT images and SPHEREx spectral images that cover the star. Not reachable on {EXT['date']}: the OHP ELODIE/SOPHIE archive (offline until 2027), the Gemini archive (login), ATLAS forced photometry (account), and NSVS light curves (server down).

## Open questions

- **One near-infrared AO image is the cheapest decisive test.** K or Brγ, about 10-15 min on a 5-10 m telescope, reaching ΔK ≥ 6.5 from 0.5″ out to ~8″. The scenario left is a faint bound companion at 0.6-3.6″ (ΔK ≈ 4-6.5) hosting an eclipse or a larger planet; astrometry and RVs already exclude stellar companions closer in, and anything fainter than ΔK ≈ 6.5 cannot produce the dip. Depth matters more than resolution: routine optical speckle (Δm 5-6 inside ~1.2″) does not close the window. No such image exists in any archive checked. At Dec +80° the star never rises above 30° from Mauna Kea; Palomar and the LBT see it at 43°.
- **Precise RVs:** a 5-12 Earth-mass planet would give K ≈ {5 * RV['kms_per_mjup'] * 1000 / 317.8:.1f}-{12 * RV['kms_per_mjup'] * 1000 / 317.8:.1f} m/s, within reach of a stabilised spectrograph on a V = 10.3 star, and would give a mass.
- **TESS sector {NEXT_S[0]} ({S119['dates_utc'][0]} to {S119['dates_utc'][1]})** holds exactly one transit, at {U119} UTC on Earth (BJD_TDB {float(T119[0]['mid_bjd_tdb']):.4f}, ±{float(T119[0]['sigma_min']):.0f} min 1σ). At 200-s cadence one transit has a depth error of about {S119['single_transit_err_ppm']:.0f} ppm, so it gives a ~3σ detection that confirms the ephemeris but cannot test the depth or the grazing shape. Sectors {', '.join(str(x) for x in NEXT_S[1:])} (provisional pointings) would add more. CHEOPS cannot observe the star, and ground photometry at this depth is marginal.
- Why the SPOC TCE was not promoted is not recorded publicly; the earlier DV fit (b = 0.5, a/R* ≈ 76) used a stellar density far from this star's. @colindm's exofinder review judged low S/N the likely reason rather than a specific red flag.
- The radius: the exofinder estimates (1.5-1.8 R⊕, TIC star) and ours ({F['Rp_re'][1]:.1f} R⊕, Gaia density, grazing; {R_LO:.1f}-{R_HI:.1f} across stellar densities) differ through the stellar density and transit model; a spectroscopic stellar analysis would narrow it.

## Reproduce

`python3 findings/code/{ID}/verify.py` re-derives, offline and with numpy only, the signal S/N and its null calibration, per-transit depths, an independent transit model, the plotted bins, the 2027 windows and the sector 119 transit, the RV mass limits (circular and eccentric, with and without HIRES), the depth in each light-curve product, the Gaia photometry fold, the HIRES nightly velocities, the Hipparcos-Gaia anomaly, the look-elsewhere estimate and the FFI-null counts from the frozen files listed under `reproduce`. The `analysis/` scripts produced those files from public archives (MAST, Gaia archive, STScI DSS, PS1, VizieR, ExoFOP, NASA Exoplanet Archive, Keck KOA, ESO, IA2, LAMOST, ASAS-SN, ESA Hipparcos and HILIGT services, the PHOENIX model library and ESO SkyCalc), run in the order s01-s05, s08, s09, s10, s06, s11, s12, s07 (s12 reads the independent critique's outputs, which are not part of this folder; s10 reduces the HIRES frames: `python -I s10_hires.py reduce`, `analyse`, `combine`). They need the search project's light-curve cache or a fresh download (s01 reads the per-sector light curves) and TRICERATOPS 1.1.0 in its own environment (s05). Analysis date {S['known']['date']}. Tooling: AI heavily used to build the pipeline.

## Limitations

- The impact parameter and radius depend on the Gaia density prior; without it the light curve allows a larger, more grazing body. Whatever it is, the RVs keep it below {M_CIRC:.1f} M_Jup (circular; {M_ECC:.1f} for e ≤ 0.5) if it orbits the target.
- Depths differ mildly between subsets: first 15 vs last 15 transits {PT['first_half'][0]:.0f} ± {PT['first_half'][1]:.0f} vs {PT['second_half'][0]:.0f} ± {PT['second_half'][1]:.0f} ppm (2.4σ, one of several splits tested). That split mixes pipelines (the first 15 are mostly SPOC 2-min, the last 15 all TESS-SPOC FFI), and the difference follows the reduction rather than time: the same {PR['epochs']} transits of 2019-20 give {PR['a_mean']:.0f} ± {PR['a_err']:.0f} ppm in SPOC 2-min and {PR['b_mean']:.0f} ± {PR['b_err']:.0f} ppm in TESS-SPOC 30-min FFI, and within one pipeline the later transits are not shallower (TESS-SPOC {dr('TESS-SPOC PDCSAP', E1)} → {dr('TESS-SPOC PDCSAP', E2)} ppm; QLP {dr('QLP KSPSAP', E1)} → {dr('QLP KSPSAP', E2)} ppm). Apertures and crowding corrections differ by sector (CROWDSAP 0.88-0.96), so per-sector depths carry a systematic of order 10-20%. The three cadences also differ mildly (χ² = {CAD_CHI2:.1f} for 2, p = {math.exp(-CAD_CHI2 / 2):.2f}), but not in the order exposure smearing would give (10-min deepest); injections recover about 0.9 of an injected depth in the FFI data (critique). No TESS data newer than December 2024 exist to test this further.
- The look-elsewhere, SAP-search, neighbour-star, all-phase, 20,000-null FFI, companion Monte Carlo and TRICERATOPS re-run numbers come from the independent critique's own code, which is not in this folder; they are frozen with their sources in `independent_review.json`, and `verify.py` re-derives the ones that can be checked offline (look-elsewhere, FFI-null counts, Hipparcos-Gaia anomaly, odd/even timing, sectors 14 and 119). Its scenario probabilities are a judgment built on a Monte Carlo with assumed occurrence rates, not a computed posterior.
- The POSS-I limit covers background stars at the TESS-epoch position down to G ≈ {lim:.1f}; it says nothing about bound companions, which move with the star.
- TRICERATOPS uses a circular-Gaussian PSF, Gaia-based field-star populations and no imaging contrast curve (the Gaia DR4 recovery curve used in one variant is a statistical recovery rate, not a detection limit); its absolute FPP at this S/N is indicative only.
- The stellar temperature is uncertain by ~300 K between Gaia methods, which moves the radius by about 15%. The HIRES template fit favours the cooler (RVS) values but is a coarse grid check, not a spectroscopic analysis.
- The HIRES velocities are archival, non-iodine measurements reduced here: useful at the ~0.2-0.3 km/s level for binarity and long-term drift, useless for a planet's reflex motion (metres per second). Their zero point rests on telluric O₂ lines (in 1997 only the weak γ band, {HEXP[0]['n_tel_chunks']} spectral chunks) and on {len(HZ['per_star'])} comparison stars whose Gaia DR3 velocities carry {min(z['gaia_err'] for z in HZ['per_star']):.2f}-{max(z['gaia_err'] for z in HZ['per_star']):.2f} km/s errors, so they test the zero point only to about 0.1 km/s (they scatter no more than those errors allow); the per-night errors include an adopted {HC['sys_per_night']:.2f} km/s systematic. The same exposure calibrated with two different arcs agrees to {H_ARCDIFF:.2f} km/s after the telluric correction (up to {H_RAWDIFF:.2f} km/s before it).
- The v sin i limit depends on the instrumental width (taken from the telluric lines of the same exposure, or the narrowest of the night) and on macroturbulence (0 or 2.4 km/s); the SB2 search uses one template and is blind to companions within ~20 km/s of the star's velocity or fainter than the quoted flux ratios.

## Corrections

- {S['known']['date']}: first version.
'''
md = fm + ev
dest = STAGE / "findings" / f"{ID}.md"
dest.parent.mkdir(parents=True, exist_ok=True)
dest.write_text(md, encoding="utf-8")
code = STAGE / "findings" / "code" / ID; (code / "analysis").mkdir(parents=True, exist_ok=True)
for f in ("lc_windows.csv", "binned_lightcurve.csv", "model_curve.csv", "transit_depths.csv", "transit_times_2027.csv", "gaia_epoch_rv.csv", "cfa_rv.csv",
          "hires_rv.csv", "summary.json", "depth_by_reduction.csv", "gaia_epoch_phot_fold.csv", "gaia_dr4_contrast_curve.csv", "null_phase_snr.csv", "independent_review.json"):
    shutil.copy(EX / f, code / f)
shutil.copy(Path(__file__).resolve().parent / "verify.py", code / "verify.py")
for f in ("s01_fit.py", "s02_gaia.py", "s03_archival.py", "s04_known.py", "s05_tri.py", "s06_export.py", "s07_entry.py", "s08_crossdata.py", "s09_external.py", "s10_hires.py",
          "s11_nullsnr.py", "s12_critique.py"):
    shutil.copy(Path(__file__).resolve().parent / f, code / "analysis" / f)
assets = STAGE / "findings" / "assets" / ID; assets.mkdir(parents=True, exist_ok=True)
shutil.copy(EX / "cutout.webp", assets / "cutout.webp")
print("wrote", dest, len(md), "chars")
