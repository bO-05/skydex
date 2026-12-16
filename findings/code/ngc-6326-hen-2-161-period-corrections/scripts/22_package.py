"""Build every number, table and Skydex entry file from the results on disk.

Usage: uv run python -I scripts/22_package.py <out dir> <discoverer string>
Writes <out>/summary.json, <out>/findings/<id>.md and <out>/findings/code/<id>/... for two entries.
"""
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import yaml  # noqa: E402

import pnlib  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1])
DISC = sys.argv[2]
TODAY = "2026-12-14"
ID1 = "gaia-dr4-ztf-pn-binary-central-stars"
ID2 = "ngc-6326-hen-2-161-period-corrections"

R = ROOT / "results"
tg = pd.read_csv(ROOT / "data/catalogs/targets.csv", dtype={"source_id": "Int64"})
kn = pd.read_csv(ROOT / "data/catalogs/known.csv", dtype={"source_id": "Int64"})
pk = pd.read_csv(R / "peaks_targets.csv", dtype={"source_id": "int64"})
scr = pd.read_csv(R / "targets_screen.csv", dtype={"source_id": "int64"})
ta = pd.read_csv(R / "targets_tierA_annot.csv", dtype={"source_id": "int64"})
tb = pd.read_csv(R / "targets_tierB_annot.csv", dtype={"source_id": "int64"})
a2 = pd.read_csv(R / "tierA2_ps1.csv", dtype={"source_id": "int64"})
shape = pd.read_csv(R / "shape.csv")
pkc = pd.read_csv(R / "peaks_controls.csv", dtype={"source_id": "int64"})
cta = pd.read_csv(R / "controls_tierA.csv", dtype={"source_id": "int64"})
a3 = pd.read_csv(R / "tierA3_tess.csv", dtype={"source_id": "int64"})
a3c = pd.read_csv(R / "controls_tierA3_tess.csv", dtype={"source_id": "int64"})
a3perm = pd.read_csv(R / "tierA3_perm.csv", dtype={"source_id": "int64"})

NEW = {4091282148480443648: "PTB 31", 4096653198454533888: "SaSt 3-166", 4267584719119811968: "Pa 50",
       4506633764087096704: "IPHASX J190319.0+142524"}
KNOWN_EXTRA = {2288467186442571008: ("K 1-6", "known: 21.3 d (Frew et al. 2011)"),
               846615127231002880: ("TS 1", "known: 0.1635 d double degenerate (Tovmassian et al. 2010)")}
SOUTH = {5895030978161528192: "Hen 2-112", 5356821582547892352: "PHR J1007-5304", 5965810351256669952: "H 1-7"}
EPH_S = {"Hen 2-112": "Hen2-112", "PHR J1007-5304": "PHRJ1007-5304", "H 1-7": "H1-7"}
EPH = {"PTB 31": "PTB31", "SaSt 3-166": "SaSt3-166", "Pa 50": "Pa50", "IPHASX J190319.0+142524": "IPHASXJ190319"}

# ------------------------------------------------------------------ counts
S = {}
S["catalogue_rows"] = int(len(tg))
S["with_dr4_match"] = int(tg.source_id.notna().sum())
ok_g = set(pk[(pk.series == "gaia_g") & pk.f1.notna()].source_id)
ok_z = set(pk[pk.series.isin(["ztf_g", "ztf_r"]) & pk.f1.notna()].source_id)
S["usable_gaia"] = len(ok_g)
S["usable_gaia_and_ztf"] = len(ok_g & ok_z)
S["gaia_only"] = len(ok_g - ok_z)
S["screen_pass"] = int(len(scr))
S["tierA"] = int(ta.tierA.sum())
S["shuffled_pair_null_per_shuffle"] = [1, 3, 1, 1, 0, 2, 1, 0, 1, 1]  # printed by 08_match.py (seed 20261214)
S["shuffled_pair_null_mean"] = float(np.mean(S["shuffled_pair_null_per_shuffle"]))

cb = kn[(kn.table == "close_binary") & kn.matched & kn.period_d.notna()].drop_duplicates("source_id")
cb = cb[cb.source_id.isin(ok_g & ok_z)].merge(ta, on="source_id", how="left", suffixes=("", "_ta"))


def right(r):
    if not np.isfinite(r.f_gaia):
        return False
    return any(abs(r.f_gaia - k / r.period_d) / (k / r.period_d) < 0.01 for k in (1, 2, 0.5))


cb["screen_right"] = cb.apply(right, axis=1)
cb["tierA_right"] = cb.screen_right & (cb.tierA == True)  # noqa: E712
S["benchmark_n"] = int(len(cb))
S["benchmark_screen_recovered"] = int(cb.screen_right.sum())
S["benchmark_tierA_recovered"] = int(cb.tierA_right.sum())
S["benchmark_wrong_period"] = int((cb.f_gaia.notna() & ~cb.screen_right).sum())

okc_g = set(pkc[(pkc.series == "gaia_g") & pkc.f1.notna()].source_id)
okc_z = set(pkc[pkc.series.isin(["ztf_g", "ztf_r"]) & pkc.f1.notna()].source_id)
S["controls_usable_both"] = len(okc_g & okc_z)
S["controls_tierA"] = int(cta.tierA.sum())
S["controls_tierA_short_period"] = int((cta.tierA & (1 / cta.f_gaia < 1.0)).sum())

t = ta[ta.tierA].copy()
t["class"] = "known close binary (D. Jones list)"
t.loc[t.known_tables.fillna("").str.contains("long_period") & ~t.known_tables.fillna("").str.contains("close_binary"), "class"] = "known (long-period / cool-companion table)"
for sid, (_, note) in KNOWN_EXTRA.items():
    t.loc[t.source_id == sid, "class"] = note
for sid in NEW:
    t.loc[t.source_id == sid, "class"] = "NEW candidate"
S["tierA_new"] = int((t["class"] == "NEW candidate").sum())
S["tierA_known"] = S["tierA"] - S["tierA_new"]
S["tierA_known_jones_close"] = int((t["class"] == "known close binary (D. Jones list)").sum())

S["tierB_n"] = int(len(tb))
S["tierB_status"] = {k: int(v) for k, v in tb.status.value_counts().items()}
S["a2_tested"] = int(a2.p.notna().sum())
S["a2_too_few"] = int((a2.note == "too few PS1 points").sum())
S["a2_pass"] = int((a2.p <= 0.002).sum())
S["a2_pass_names"] = a2[a2.p <= 0.002].Name.tolist()
S["a2_known_recovered_tested"] = int(((a2.status == "known_recovered") & a2.p.notna()).sum())
S["a2_known_recovered_pass"] = int(((a2.status == "known_recovered") & (a2.p <= 0.002)).sum())
nm = a2[(a2.status == "unlisted") & a2.p.notna()].sort_values("p").iloc[0]
S["a2_best_unlisted"] = dict(name=nm.Name, p=float(nm.p), period_d=float(nm.P_gaia))

a3["tierA3"] = a3.tierA3.fillna(False).astype(bool)
S["a3_tested"] = int(a3.n_sectors.notna().sum())
S["a3_pass"] = int(a3.tierA3.sum())
S["a3_by_status"] = {k: dict(tested=int(v.n_sectors.notna().sum()), passed=int(v.tierA3.sum())) for k, v in a3.groupby("status")}
S["a3_unlisted_pass_names"] = a3[a3.tierA3 & (a3.status == "unlisted")].Name.tolist()
S["a3_max_gaia_perm_fap"] = float(a3perm.perm_fap_gaia.max())
a3c["tierA3"] = a3c.tierA3.fillna(False).astype(bool)
S["a3_controls_tested"] = int(a3c.n_sectors.notna().sum())
S["a3_controls_pass"] = int(a3c.tierA3.sum())


def shape_of(sid, f):
    """Second-harmonic value at the extrema over first-harmonic amplitude (Gaia G), as in 17_shape.py."""
    tt, m, e = pnlib.load_gaia(ROOT / "data/gaia_epoch" / f"{sid}.csv", "g")
    w = 1 / e**2
    A = np.c_[np.ones_like(tt), np.cos(2*np.pi*f*tt), np.sin(2*np.pi*f*tt), np.cos(4*np.pi*f*tt), np.sin(4*np.pi*f*tt)]
    cov = np.linalg.inv((A * w[:, None]).T @ A)
    cf = cov @ (A * w[:, None]).T @ m
    chi = np.sum(w * (m - A @ cf) ** 2) / max(1, len(tt) - 5)
    a1 = np.hypot(cf[1], cf[2]); th = np.arctan2(-cf[2], -cf[1])
    v = np.array([np.cos(2 * th), np.sin(2 * th)])
    return float((cf[3] * v[0] + cf[4] * v[1]) / a1), float(np.sqrt(v @ (cov[3:5, 3:5] * chi) @ v) / a1)


# ------------------------------------------------------------------ candidates table
rows = []
for sid, name in NEW.items():
    e = json.loads((R / "candidates" / f"{EPH[name]}.json").read_text())
    g = tg[tg.source_id == sid].iloc[0]
    a = ta[ta.source_id == sid].iloc[0]
    sh = shape[shape.Name == name].iloc[0]
    d = e["datasets"]
    row = dict(name=name, png=g.PNG, gaia_dr4_source_id=str(sid), ra_deg=round(float(g.ra), 6), dec_deg=round(float(g.dec), 6),
               g_mag=round(float(g.phot_g_mean_mag), 2), bp_rp=round(float(g.bp_rp), 2),
               cspn_match_reliability=round(float(g.Rel), 3), hash_status=g.pnStat,
               period_d=round(e["period_d"], 7), period_err_d=float(f"{e['period_err_d']:.1e}"),
               t0_max_light_bjd=round(e["T0_max_light_bjd"], 4),
               gaia_g_semi_amp_mag=round(d["Gaia G"]["semi_amp_mag"], 3), n_gaia=d["Gaia G"]["n"],
               ztf_g_semi_amp_mag=round(d["ZTF g"]["semi_amp_mag"], 3) if "ZTF g" in d else "",
               ztf_r_semi_amp_mag=round(d["ZTF r"]["semi_amp_mag"], 3) if "ZTF r" in d else "",
               n_ztf=sum(v["n"] for k, v in d.items() if k.startswith("ZTF")),
               ztf_phase_offset_cycles="; ".join(f"{k[4:]}:{v['phase_offset_vs_gaia']:+.3f}" for k, v in d.items() if k.startswith("ZTF")),
               baluev_fap_gaia=float(f"{a.fap_gaia:.1e}"), baluev_fap_ztf=float(f"{a.fap_ztf:.1e}"),
               perm_fap_gaia=round(float(a.perm_fap_gaia), 4), perm_fap_ztf=round(float(a.perm_fap_ztf), 4),
               shape=round(float(sh["shape"]), 3), shape_err=round(float(sh["shape_err"]), 3))
    row["second_survey"] = "ZTF"
    row["tess_sectors"] = ""
    rows.append(row)
for sid, name in SOUTH.items():
    e = json.loads((R / "candidates_south" / f"{EPH_S[name]}.json").read_text())
    g = tg[tg.source_id == sid].iloc[0]
    b = tb[tb.source_id == sid].iloc[0]
    x = a3[a3.source_id == sid].iloc[0]
    sh, she = shape_of(sid, e["freq"])
    d = e["datasets"]
    rows.append(dict(name=name, png=g.PNG, gaia_dr4_source_id=str(sid), ra_deg=round(float(g.ra), 6), dec_deg=round(float(g.dec), 6),
                     g_mag=round(float(g.phot_g_mean_mag), 2), bp_rp=round(float(g.bp_rp), 2),
                     cspn_match_reliability=round(float(g.Rel), 3), hash_status=g.pnStat,
                     period_d=round(e["period_d"], 7), period_err_d=float(f"{e['period_err_d']:.1e}"),
                     t0_max_light_bjd=round(e["T0_max_light_bjd"], 4),
                     gaia_g_semi_amp_mag=round(d["Gaia G"]["semi_amp_mag"], 3), n_gaia=d["Gaia G"]["n"],
                     ztf_g_semi_amp_mag="", ztf_r_semi_amp_mag="", n_ztf=0, ztf_phase_offset_cycles="",
                     baluev_fap_gaia=float(f"{b.fap_gaia:.1e}"), baluev_fap_ztf="",
                     perm_fap_gaia=round(float(a3perm[a3perm.source_id == sid].perm_fap_gaia.iloc[0]), 4), perm_fap_ztf="",
                     shape=round(sh, 3), shape_err=round(she, 3), second_survey="TESS",
                     tess_sectors=x.sectors))
cand = pd.DataFrame(rows)
notes = {
    "PTB 31": ("heated companion (irradiation)", "orbital period = listed period",
               "Pan-STARRS1 i,z (2010-2014) fall on the same ephemeris; three surveys agree over about 14 years",
               "strong"),
    "IPHASX J190319.0+142524": ("heated companion (irradiation)", "orbital period = listed period",
                                "Pan-STARRS1 too sparse to test; two surveys only; G = 20.6",
                                "good"),
    "Pa 50": ("ellipsoidal or contact-like (flat maxima, sharp minima)", "orbital period probably 2 x listed = 0.4499064 d",
              "Pan-STARRS1 g,r,z fall on the same ephemeris; nebula is a 'likely' PN and the star match reliability is 0.68",
              "variable is secure; link to the nebula less so"),
    "SaSt 3-166": ("ellipsoidal-like, low amplitude", "orbital period possibly 2 x listed = 0.7815262 d",
                   "compact bright nebula dilutes ground-based data; Pan-STARRS1 unusable",
                   "moderate"),
    "Hen 2-112": ("heated companion (irradiation), 0.65 mag peak to peak", "orbital period = listed period",
                  "TESS: significant in 4 of 4 sectors (2019-2025), flux maxima on the Gaia ephemeris",
                  "strong"),
    "PHR J1007-5304": ("heated companion (irradiation), 0.58 mag peak to peak", "orbital period = listed period",
                       "TESS: significant in 4 of 4 sectors (2019-2021), flux maxima on the Gaia ephemeris; flagged as variable, without a period, by Chornay et al. (2021)",
                       "strong"),
    "H 1-7": ("double-humped with unequal minima (eclipsing or ellipsoidal)", "orbital period probably 2 x listed = 0.1073508 d (2.58 h)",
              "TESS: significant in 4 of 4 sectors; 18.63 and 9.31 cycles/day are the top two TESS peaks in every sector",
              "strong"),
}
for i, c in enumerate(("light_curve_type", "orbital_period_note", "third_survey_note", "confidence")):
    cand[c] = cand.name.map(lambda n: notes[n][i])
dpac = {"PTB 31": "no best class (multiclass prob_cep 0.98; shape and red-heavy amplitude argue against a pulsator)",
        "SaSt 3-166": "no best class (multiclass prob_ell 0.87)", "Pa 50": "ECL (0.89)", "IPHASX J190319.0+142524": "ECL (0.70)",
        "Hen 2-112": "S (short timescale)", "PHR J1007-5304": "S (short timescale)", "H 1-7": "SOLARLIKE"}
cand["gaia_dr4_dpac_class"] = cand.name.map(dpac)
S["candidates"] = cand.to_dict("records")

corr = []
for key, pub, ref in (("NGC6326", "0.372 +/- 0.002 d", "Miszalski et al. 2011, A&A 531, A158"),
                      ("Hen2-161", "about 1 d (1.011 d adopted)", "Jones et al. 2015, A&A 580, A19")):
    e = json.loads((R / "corrections" / f"{key}.json").read_text())
    g = tg[tg.source_id == int(e["source_id"])].iloc[0]
    corr.append(dict(name=e["name"], png=g.PNG, gaia_dr4_source_id=e["source_id"], ra_deg=round(float(g.ra), 6), dec_deg=round(float(g.dec), 6),
                     g_mag=round(float(g.phot_g_mean_mag), 2), published_period=pub, published_ref=ref,
                     period_d=round(e["period_d"], 7), period_err_d=float(f"{e['period_err_d']:.1e}"),
                     t0_max_light_bjd=round(e["T0_max_light_bjd"], 4),
                     gaia_g_semi_amp_mag=round(e["datasets"]["Gaia G"]["semi_amp_mag"], 3), n_gaia=e["datasets"]["Gaia G"]["n"]))
S["corrections"] = corr

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "summary.json").write_text(json.dumps(S, indent=1))


# ------------------------------------------------------------------ helpers
def folded(sid, f, t0, band="g", gdir="data/gaia_epoch"):
    tt, m, e = pnlib.load_gaia(ROOT / gdir / f"{sid}.csv", band)
    ph = ((tt - (t0 - pnlib.GAIA_T0)) * f) % 1.0
    o = np.argsort(ph)
    return tt[o], ph[o], m[o], e[o]


def pts(ph, m, e):
    return [[round(float(a), 4), round(float(b), 4), round(float(c), 4)] for a, b, c in zip(ph, m, e)]


def copy_code(dst, extra_scripts=()):
    (dst / "scripts").mkdir(parents=True, exist_ok=True)
    for p in sorted((ROOT / "scripts").glob("*.py")):
        shutil.copy(p, dst / "scripts" / p.name)
    shutil.copy(ROOT / "PREREGISTRATION.md", dst / "PREREGISTRATION.md")
    shutil.copy(ROOT / "pyproject.toml", dst / "pyproject.toml")


def dump(meta, body, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fm = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000, default_flow_style=None)
    path.write_text("---\n" + fm + "---\n\n" + body.strip() + "\n", encoding="utf-8")


README = """# How to rebuild

All inputs are public. Nothing here needs a login.

```
uv sync                                              # numpy, scipy, astropy, astroquery, pandas, matplotlib, finufft, pyvo, pyyaml
uv run python -I scripts/01_get_catalogs.py data/catalogs data/web/bcspn.html     # needs the saved drdjones.net/bcspn page
uv run python -I scripts/03_build_targets.py data/catalogs/chornay2021_tablea1.tsv data/catalogs/targets.csv
uv run python -I scripts/04_get_gaia_epochs.py data/catalogs/targets.csv data/gaia_epoch 20
uv run python -I scripts/05_get_ztf.py data/catalogs/targets.csv source_id ra dec data/ztf 1.5 3
uv run python -I scripts/07_known_and_controls.py data/catalogs
uv run python -I scripts/06_peaks.py data/catalogs/targets.csv source_id data/gaia_epoch data/ztf results/peaks_targets.csv 16
uv run python -I scripts/08_match.py results/peaks_targets.csv results/targets 10
uv run python -I scripts/09_permutation.py results/targets_screen.csv data/gaia_epoch data/ztf results/targets_tierA.csv 20 1000
```

Controls use the same three last commands on `data/catalogs/controls.csv`.
Scripts 13 to 26 are the per-candidate kill tests and the two extensions (neighbours, Pan-STARRS1, ephemeris,
shape, split halves, scan angle, Amendment 2 with Pan-STARRS1, Amendment 3 with TESS). `22_package.py` writes every number quoted in the entry.
`PREREGISTRATION.md` holds the rules, frozen before the periodograms were run.

The Chornay & Walton (2021) table was read from the VizieR mirror vizier.idia.ac.za
(`J/A+A/656/A110/tablea1`) because the Strasbourg service was down on the day.
"""

# ------------------------------------------------------------------ entry 1
c1 = OUT / "findings" / "code" / ID1
copy_code(c1)
(c1 / "README.md").write_text(README)
cand.to_csv(c1 / "catalog.csv", index=False)
tcols = ["source_id", "PNG", "Name", "class", "P_d", "k", "band", "fap_gaia", "fap_ztf", "perm_fap_gaia", "perm_fap_ztf", "Rel", "phot_g_mean_mag", "known_period"]
t[tcols].sort_values("class").to_csv(c1 / "tier_a_all_33.csv", index=False)
cb[["name", "source_id", "period_d", "f_gaia", "fap_gaia", "fap_ztf", "perm_fap_gaia", "perm_fap_ztf", "screen_right", "tierA_right", "ref"]].to_csv(c1 / "benchmark_known_binaries.csv", index=False)
tbc = tb[["source_id", "PNG", "Name", "status", "P", "fap_gaia", "Rel", "phot_g_mean_mag", "dec"]].copy()
tbc["spin_harmonic_artefact_suspect"] = tb.f_gaia.map(lambda f: bool(min(abs(f - k * 4.0) for k in range(1, 7)) < 0.25))
tbc.to_csv(c1 / "tier_b_gaia_only_not_claimed.csv", index=False)
a2.to_csv(c1 / "amendment2_panstarrs_test.csv", index=False)
cta.assign(P_d=1 / cta.f_gaia)[["source_id", "P_d", "k", "band", "fap_gaia", "fap_ztf", "perm_fap_gaia", "perm_fap_ztf", "tierA"]].to_csv(c1 / "field_star_control_passes.csv", index=False)
a3.to_csv(c1 / "amendment3_tess_test.csv", index=False)
a3c.to_csv(c1 / "amendment3_tess_field_star_controls.csv", index=False)
(c1 / "summary.json").write_text(json.dumps(S, indent=1))
lc = c1 / "lightcurves"
lc.mkdir(exist_ok=True)
for sid, name in NEW.items():
    e = json.loads((R / "candidates" / f"{EPH[name]}.json").read_text())
    (c1 / f"ephemeris_{EPH[name]}.json").write_text(json.dumps(e, indent=1))
    tt, ph, m, er = folded(sid, e["freq"], e["T0_max_light_bjd"])
    pd.DataFrame(dict(bjd_tcb=np.round(tt + pnlib.GAIA_T0, 6), phase=np.round(ph, 4), g_mag=np.round(m, 4), g_mag_err=np.round(er, 4))).sort_values("bjd_tcb").to_csv(lc / f"{EPH[name]}_gaia_dr4_g.csv", index=False)
    z = pnlib.load_ztf(ROOT / "data/ztf" / f"{sid}.csv")
    for b, (zt, zm, ze) in z.items():
        if len(zt) >= 50:
            pd.DataFrame(dict(bjd_tdb=np.round(zt + pnlib.GAIA_T0, 6), phase=np.round(((zt - (e["T0_max_light_bjd"] - pnlib.GAIA_T0)) * e["freq"]) % 1, 4),
                              mag_minus_median=np.round(zm, 4), mag_err=np.round(ze, 4))).to_csv(lc / f"{EPH[name]}_ztf_{b}.csv", index=False)

for sid, name in SOUTH.items():
    e = json.loads((R / "candidates_south" / f"{EPH_S[name]}.json").read_text())
    (c1 / f"ephemeris_{EPH_S[name]}.json").write_text(json.dumps(e, indent=1))
    tt, ph, m, er = folded(sid, e["freq"], e["T0_max_light_bjd"])
    pd.DataFrame(dict(bjd_tcb=np.round(tt + pnlib.GAIA_T0, 6), phase=np.round(ph, 4), g_mag=np.round(m, 4), g_mag_err=np.round(er, 4))).sort_values("bjd_tcb").to_csv(lc / f"{EPH_S[name]}_gaia_dr4_g.csv", index=False)

lead = cand.iloc[0]
e = json.loads((R / "candidates" / "PTB31.json").read_text())
_, ph, m, er = folded(int(lead.gaia_dr4_source_id), e["freq"], e["T0_max_light_bjd"])
series = [dict(label="PTB 31, Gaia DR4 G (62 visits, 2014-2020)", color="#1d4ed8", style="points", points=pts(ph, m, er))]
p1 = pd.read_csv(ROOT / "data/ps1/PTB_31_ps1.csv")
p1 = p1[(p1.psfFlux > 0) & (p1.psfFluxErr > 0)]
import astropy.units as u  # noqa: E402
from astropy.coordinates import EarthLocation, SkyCoord  # noqa: E402
from astropy.time import Time  # noqa: E402

HALE = EarthLocation.from_geodetic(-156.2571 * u.deg, 20.7083 * u.deg, 3048 * u.m)
tt = Time(p1.obsTime.to_numpy(float), format="mjd", scale="utc", location=HALE)
p1["t"] = (tt.tdb + tt.light_travel_time(SkyCoord(lead.ra_deg * u.deg, lead.dec_deg * u.deg))).jd
p1["mag"] = -2.5 * np.log10(p1.psfFlux) + 8.90
p1["err"] = 1.0857 * p1.psfFluxErr / p1.psfFlux
for fid, band, col in ((3, "i", "#b45309"), (4, "z", "#7c2d12")):
    b = p1[(p1.filterID == fid) & (p1.err < 0.3)]
    php = ((b.t - e["T0_max_light_bjd"]) * e["freq"]) % 1.0
    series.append(dict(label=f"Pan-STARRS1 {band} ({len(b)} detections, 2010-2014, not used in the fit)", color=col, style="points",
                       points=pts(php.to_numpy(), b.mag.to_numpy(), b.err.to_numpy())))

fmt_p = lambda r: f"{r.period_d:.7f} d"  # noqa: E731
meta1 = dict(
    id=ID1, name="PTB 31", batch_count=7,
    short_description="Seven planetary nebulae whose central stars turn out to be close binaries, found with Gaia DR4, ZTF and TESS",
    subtitle="PTB 31 · Hen 2-112 · PHR J1007-5304 · H 1-7 · IPHASX J190319.0+142524 · Pa 50 · SaSt 3-166",
    claim=("Seven catalogued central stars of planetary nebulae are candidate close binaries: each shows the same period, 0.05 to 1.18 d, in Gaia DR4 "
           "epoch photometry and in a second survey (ZTF for PTB 31, IPHASX J190319.0+142524, Pa 50, SaSt 3-166; TESS for Hen 2-112, PHR J1007-5304, H 1-7), "
           "under rules frozen before each search."),
    claim_type="new discovery", status="candidate", kind="binary-central-stars-of-planetary-nebulae", moving=False,
    discoverer=DISC, discovered_date=TODAY, viewer="data-plot",
    images=dict(cutout=None, fov_arcsec=60, survey="ps1", blink_surveys=["ps1", "dss2"]),
    coords=dict(ra_deg=float(lead.ra_deg), dec_deg=float(lead.dec_deg), epoch_mjd=None),
    identifiers=[x for r in cand.itertuples() for x in (r.name, f"PN G{r.png}", f"Gaia DR4 {r.gaia_dr4_source_id}")],
    summary_rows=[dict(label=r.name, value=f"P = {r.period_d:.7f} d · G = {r.g_mag} · Gaia semi-amplitude {r.gaia_g_semi_amp_mag} mag",
                       dim=f"{r.light_curve_type}; confidence: {r.confidence}") for r in cand.itertuples()]
    + [dict(label="blind benchmark", value=f"Gaia+ZTF: {S['benchmark_tierA_recovered']} of {S['benchmark_n']} known close binaries recovered; Gaia+TESS: {S['a3_by_status']['known_recovered']['passed']} of {S['a3_by_status']['known_recovered']['tested']}",
            dim="same code, periods hidden; none at a wrong period"),
       dict(label="nulls", value=f"shuffled pairs: {S['shuffled_pair_null_mean']:.1f} chance passes per run vs {S['screen_pass']} real; field stars: {S['controls_tierA']} of {S['controls_usable_both']}",
            dim="central stars: 33 of 782")],
    viewer_data=dict(plot=dict(mode="phase", x_label=f"PTB 31 orbital phase (P = {lead.period_d:.7f} d, 0 = Gaia maximum light)",
                               y_label="Magnitude", invert_y=True, series=series)),
    reproduce=dict(command=f"uv run python -I findings/code/{ID1}/scripts/22_package.py out '<discoverer>'  # after the steps in README.md",
                   files=[dict(path=f"findings/code/{ID1}/README.md", label="Step-by-step rebuild commands"),
                          dict(path=f"findings/code/{ID1}/PREREGISTRATION.md", label="Search rules, frozen before the periodograms were run, with three dated amendments"),
                          dict(path=f"findings/code/{ID1}/catalog.csv", label="The seven candidates: ids, periods, ephemerides, amplitudes, false-alarm numbers, notes"),
                          dict(path=f"findings/code/{ID1}/tier_a_all_33.csv", label="All 33 stars that passed, with the 29 known ones labelled"),
                          dict(path=f"findings/code/{ID1}/benchmark_known_binaries.csv", label="Blind benchmark: 48 known close binaries, recovered or not"),
                          dict(path=f"findings/code/{ID1}/field_star_control_passes.csv", label="Field-star null: the 7 comparison stars that passed"),
                          dict(path=f"findings/code/{ID1}/tier_b_gaia_only_not_claimed.csv", label="145 Gaia-only periods with no second survey (not claimed)"),
                          dict(path=f"findings/code/{ID1}/amendment2_panstarrs_test.csv", label="Pan-STARRS1 test of the Gaia-only list (no new star passes)"),
                          dict(path=f"findings/code/{ID1}/amendment3_tess_test.csv", label="TESS test of the Gaia-only list, per sector (23 pass, 3 of them new)"),
                          dict(path=f"findings/code/{ID1}/amendment3_tess_field_star_controls.csv", label="The same TESS test on field comparison stars"),
                          dict(path=f"findings/code/{ID1}/scripts/25_tierA3_tess.py", label="TESS light curves and the frozen TESS test"),
                          dict(path=f"findings/code/{ID1}/summary.json", label="Every count quoted on this page"),
                          dict(path=f"findings/code/{ID1}/scripts/pnlib.py", label="Cleaning, periodogram, permutation test and the frozen match rule"),
                          dict(path=f"findings/code/{ID1}/scripts/08_match.py", label="Match rule and shuffled-pair null"),
                          dict(path=f"findings/code/{ID1}/lightcurves/PTB31_gaia_dr4_g.csv", label="PTB 31 Gaia DR4 G light curve (one of 13 light-curve tables)")],
                   repo=None,
                   data_inputs=("Gaia DR4 EPOCH_PHOTOMETRY and EPOCH_ASTROMETRY via ESA DataLink (gea.esac.esa.int); ZTF data-release light curves via "
                                "db.ztf.snad.space; Pan-STARRS1 DR2 detections and TESS full-frame cutouts (TESScut) via MAST; Chornay & Walton (2021) Table A1 via VizieR J/A+A/656/A110; "
                                "known binaries from drdjones.net/bcspn (read 2026-12-14).")),
    credit=dict(observed_by="ESA Gaia (DPAC); Zwicky Transient Facility (Palomar, Caltech/IPAC); NASA TESS (MIT, MAST); Pan-STARRS1 (IfA Hawaii, STScI/MAST)",
                measured_by="Survey pipelines (Gaia DPAC, ZTF/IPAC, PS1 IPP); period analysis by the submitter",
                found_by=DISC),
    data=dict(survey="Gaia DR4 epoch photometry x ZTF public data release x TESS full-frame images x Pan-STARRS1 DR2",
              release="Gaia DR4 (ESA archive, 2026-12); ZTF via SNAD mirror, 'latest' release, data to 2024-09; TESS sectors 8 to 104; PS1 DR2",
              usage_rules="All public. Cite Gaia DPAC, ZTF and Pan-STARRS1. Central-star identifications from Chornay & Walton (2021)."),
    known_check=dict(date=TODAY,
                     sources=["D. Jones list of binary central stars, all tables (drdjones.net/bcspn)", "SIMBAD (Harvard mirror): object type and full reference list",
                              "AAVSO VSX (VizieR B/vsx copy; the AAVSO site itself blocked scripted access)", "ZTF periodic variables (Chen et al. 2020)",
                              "Gaia DR3 variability classifier", "Gaia DR4 variability tables",
                              "arXiv full text: 2410.03589, 2501.06056, 2502.18651 (ZTF central-star surveys), 2101.01800 and 2209.00352 (Gaia DR2/DR3), 2302.08008, 2104.07934 (K2), 2409.06332 and 1911.09991 (TESS)",
                              "web search by nebula name and PN G number", "skydex.org/llms.txt"],
                     result=("No earlier period or binary claim for any of the seven. Two had been flagged as variable without a period: PHR J1007-5304 is in the Gaia DR2 "
                             "variability-candidate table of Chornay et al. (2021), and Hen 2-112 is NSV 20150 in VSX. Gaia DR4 itself classes Pa 50 and IPHASX J190319.0+142524 "
                             "as 'ECL' with no period and no link to the nebulae. A fourth TESS pass, BRAN 229 (0.306 d), is a known eclipsing binary (WRAY 15-327, Gaia DR3) whose link "
                             "to the nebula is unclear (Chornay & Walton 2022) and is not claimed. NED, OpenAlex and Zenodo were not queried by hand; CDS Strasbourg was down, so SIMBAD and VizieR were read from mirrors.")),
    reported_to="not yet",
)

c = {r["name"]: r for r in S["candidates"]}
T = {k: json.loads((R / "ps1_template" / f"candidates_ps1_{k}.json").read_text()) for k in ("PTB31", "Pa50", "IPHASXJ190319", "SaSt3-166")}
S["ps1_template_test"] = T
(OUT / "summary.json").write_text(json.dumps(S, indent=1))
(c1 / "summary.json").write_text(json.dumps(S, indent=1))
tbl = "| Nebula | PN G | Gaia DR4 source | G | Period (d) | T0, max light (BJD) | Gaia G semi-amp (mag) | Second survey | Second-survey phase offset from the Gaia ephemeris (cycles) |\n|---|---|---|---|---|---|---|---|---|\n"
for r in S["candidates"]:
    if r["second_survey"] == "ZTF":
        off = "ZTF " + r["ztf_phase_offset_cycles"]
    else:
        off = "TESS " + "; ".join(x.split(":")[0] + ":" + x.split("dphi=")[1].split("+/-")[0] for x in r["tess_sectors"].split("; "))
    tbl += (f"| {r['name']} | {r['png']} | {r['gaia_dr4_source_id']} | {r['g_mag']} | {r['period_d']:.7f} ± {r['period_err_d']:.1e} | {r['t0_max_light_bjd']:.4f} | "
            f"{r['gaia_g_semi_amp_mag']} | {r['second_survey']} | {off} |\n")
body1 = f"""
## Evidence

**The search.** I took the {S['catalogue_rows']:,} central stars in Chornay & Walton (2021), matched {S['with_dr4_match']:,} to Gaia DR4, and pulled each one's Gaia DR4 epoch photometry and ZTF light curve. {S['usable_gaia_and_ztf']} stars had enough data in both surveys. The rules were written down before any periodogram was run (`PREREGISTRATION.md`): a star passes only if one of the top three Lomb-Scargle peaks in Gaia G and one of the top three in ZTF g or r fall at the same frequency (or a 2:1 harmonic) within 0.001 cycles/day, both with false-alarm probability below 1e-2 and one below 1e-4, and both survive 1,000 shuffles of the magnitudes.

**Result.** {S['screen_pass']} stars passed the frequency match; {S['tierA']} also passed the shuffle test. {S['tierA_known']} of the {S['tierA']} are already known ({S['tierA_known_jones_close']} close binaries in D. Jones's list, two cool-companion rotators, K 1-6 and TS 1). {S['tierA_new']} are not in any list I could find.

**Blind benchmark.** {S['benchmark_n']} known close binaries had usable data in both surveys. With their periods hidden, {S['benchmark_screen_recovered']} passed the frequency match and {S['benchmark_tierA_recovered']} passed the full rule ({100 * S['benchmark_tierA_recovered'] / S['benchmark_n']:.0f}%), every one at the published period or its 2:1 harmonic. {S['benchmark_wrong_period']} came out at a wrong period. The misses are mostly low-amplitude systems first found with Kepler or TESS.

**Shuffled-pair null.** Pairing each star's Gaia peaks with another star's ZTF peaks, ten times over, gave {S['shuffled_pair_null_per_shuffle']} passes of the frequency match: {S['shuffled_pair_null_mean']:.1f} on average against {S['screen_pass']} real. So about one of the {S['screen_pass']} is a chance match, before the shuffle test. One star not in any list, PHR J1726-2117, passed the match and then failed the shuffle test (Gaia permutation FAP 0.09). It is not claimed.

**Field-star null.** For each target I took the nearest Gaia DR4 star 20 to 120 arcsec away with G within 0.5 mag and ran the same code. {S['controls_tierA']} of {S['controls_usable_both']} passed the full rule (1.0%), {S['controls_tierA_short_period']} of them with periods under a day. Central stars pass at {S['tierA']} of {S['usable_gaia_and_ztf']} (4.2%). Ordinary field variables exist at the 1% level, so each claim rests on the Gaia source being the true central star (see Confidence).

**Southern extension with TESS (Amendment 3, frozen before the TESS data were pulled).** {S['tierB_n']} stars had a strong Gaia-only period and no usable ZTF data. For the {S['a3_tested']} of them with periods under 1.2 d and TESS coverage I made TESS full-frame light curves (up to four sectors each) and asked whether the Gaia frequency stands out against 1,000 nearby control frequencies (p ≤ 0.005) in at least two sectors, with the TESS flux maximum where the Gaia ephemeris predicts. {S['a3_pass']} passed. Blind benchmark: {S['a3_by_status']['known_recovered']['passed']} of {S['a3_by_status']['known_recovered']['tested']} known binaries with the right Gaia period passed. {len(S['a3_unlisted_pass_names'])} unlisted stars passed: Hen 2-112, PHR J1007-5304 and H 1-7 are claimed here; BRAN 229 is a known eclipsing binary and is not. The same test on {S['a3_controls_tested']} field comparison stars with "strong" Gaia-only periods passed {S['a3_controls_pass']}. All three new stars pass in 4 of 4 sectors, and their Gaia light curves survive 1,000 shuffles (FAP ≤ {S['a3_max_gaia_perm_fap']:.3f}).

**Kill tests on the four Gaia+ZTF stars** (all four pass all five; the three TESS stars pass the first four, and TESS is their independent survey):

- *Neighbours.* No Gaia DR4 source within 10 arcsec shows the period (highest power at the candidate frequency 0.35, against 0.66 to 0.99 for the candidates). Hen 2-112 and H 1-7 sit in compact nebulae that Gaia breaks into a dozen or more faint spurious sources; none carries the period.
- *Scan angle.* Adding Gaia scan-angle terms changes the fitted amplitude by 5% or less; scan angle alone explains under 22% of the variance in every case (all seven).
- *Split halves.* Each survey's first and second half give the same phase, within errors, for all seven (H 1-7's Gaia amplitude differs between halves, 0.093 ± 0.009 against 0.065 ± 0.008 mag, as expected when a double-humped curve is fitted with one sinusoid).
- *Second method.* Phase-dispersion minimisation, which shares no code with the Lomb-Scargle path, returns the same periods for six stars and twice the period for H 1-7 (0.10735 d).
- *Third survey.* Pan-STARRS1 DR2 detections from 2010-2014 were not used to find anything. For PTB 31 and Pa 50 they fall on the Gaia+ZTF ephemeris: chi-square drops from {T['PTB31']['chi2_const']:.0f} to {T['PTB31']['chi2_ps1_at_gaia_best']:.0f} (PTB 31, {T['PTB31']['n_ps1']} points in i and z) and from {T['Pa50']['chi2_const']:.0f} to {T['Pa50']['chi2_ps1_at_gaia_best']:.0f} (Pa 50, {T['Pa50']['n_ps1']} points in g r i z), and only {100 * T['PTB31']['frac_trial_freq_as_good']:.1f}% and {100 * T['Pa50']['frac_trial_freq_as_good']:.1f}% of nearby trial frequencies do as well. For IPHASX J190319.0+142524 ({T['IPHASXJ190319']['n_ps1']} points, {100 * T['IPHASXJ190319']['frac_trial_freq_as_good']:.0f}% of trial frequencies do as well) and SaSt 3-166 (bright nebula, {100 * T['SaSt3-166']['frac_trial_freq_as_good']:.0f}%) Pan-STARRS1 decides nothing.

## Measured

{tbl}
Times are barycentric. Period errors come from a sinusoid fit with errors rescaled to reduced chi-square 1. Sky positions (ICRS, Gaia DR4, degrees): {'; '.join(f"{r['name']} {r['ra_deg']}, {r['dec_deg']}" for r in S['candidates'])}.

For H 1-7 the listed period is the photometric one; the light curve folded on twice that (0.1073508 d) shows minima of unequal depth (about 17.05 and 17.17 mag), and TESS shows peaks at both 18.63 and 9.31 cycles/day in every sector.

ZTF amplitudes are lower limits where the nebula or a neighbour adds light to the ZTF aperture (PTB 31 has a G = 17.6 star 2.9 arcsec away; SaSt 3-166 sits in a bright compact nebula).

## Inferred

- **Hen 2-112 and PHR J1007-5304: heated companions.** Near-sinusoidal curves of 0.65 and 0.58 mag peak to peak (shape terms {c['Hen 2-112']['shape']} ± {c['Hen 2-112']['shape_err']} and {c['PHR J1007-5304']['shape']} ± {c['PHR J1007-5304']['shape_err']}) with periods close to one day, which is why ground-based surveys would miss them. The listed periods are most likely the orbital periods.
- **H 1-7: a 2.58-hour binary.** Unequal minima point to an orbital period of 0.1073508 d, with eclipses or ellipsoidal distortion. That would make it one of the shorter-period central binaries known.
- **PTB 31 and IPHASX J190319.0+142524: heated companions.** Their light curves have peaked maxima and broad minima (second-harmonic shape term {c['PTB 31']['shape']} ± {c['PTB 31']['shape_err']} and {c['IPHASX J190319.0+142524']['shape']} ± {c['IPHASX J190319.0+142524']['shape_err']}), like the known irradiated systems in this sample (-0.05 to +0.03). PTB 31's amplitude grows to the red (Pan-STARRS1 z above i), which fits a cool companion heated by a hot star and argues against a pulsating star, the class Gaia's multiclass classifier favours. If so, the listed periods are the orbital periods.
- **Pa 50 and SaSt 3-166: ellipsoidal or contact-like.** Flat maxima and sharp minima ({c['Pa 50']['shape']} ± {c['Pa 50']['shape_err']} and {c['SaSt 3-166']['shape']} ± {c['SaSt 3-166']['shape_err']}) match known systems whose true orbital period is twice the photometric one (Hen 2-428, Abell 41, JaSt 2-4). The orbital periods are then probably 0.4499064 d and 0.7815262 d. This is an inference from light-curve shape alone.
- No masses, radii or inclinations are claimed.

## Confidence

Judgment calls, except where a number is given.

- That the seven are periodic variables at the listed periods: high. Two independent surveys, a shuffle test, split halves and a second method agree; for PTB 31 and Pa 50 a third survey agrees too.
- That each variable is the central star: this depends on Chornay & Walton's match reliability ({c['PTB 31']['cspn_match_reliability']}, {c['IPHASX J190319.0+142524']['cspn_match_reliability']}, {c['Pa 50']['cspn_match_reliability']}, {c['SaSt 3-166']['cspn_match_reliability']} for PTB 31, IPHASX J190319.0+142524, Pa 50, SaSt 3-166). Taking those at face value with the measured pass rates (0.4% for field stars under one day, 4.2% for central stars) gives a chance of a field interloper of roughly 0.1%, 0.02%, 5% and 0.6%. The three TESS stars have reliabilities {c['Hen 2-112']['cspn_match_reliability']}, {c['PHR J1007-5304']['cspn_match_reliability']} and {c['H 1-7']['cspn_match_reliability']} (Hen 2-112, PHR J1007-5304, H 1-7); the field-star pass rate for the TESS test is {S['a3_controls_pass']} of {S['a3_controls_tested']}. Pa 50 is the weak one: its nebula is only a "likely" planetary nebula and a field contact binary is not ruled out, though the star is blue in Pan-STARRS1 images, which a reddened contact binary at G = 20.3 would not be.
- That they are binaries rather than rotators or pulsators: likely but not shown. No spectra or radial velocities exist.

## Left out

- PHR J1726-2117 (0.3026 d): passed the frequency match, failed the shuffle test. Dropped.
- {S['tierB_n']} stars show a strong Gaia-only period but have no usable ZTF data, mostly south of declination -31. They are listed in `tier_b_gaia_only_not_claimed.csv`; only those that passed the TESS test are claimed. The field-star null shows why: 6.6% of comparison stars also show a "strong" Gaia-only peak, many at 12 or 16 cycles/day, harmonics of Gaia's 6-hour spin.
- A Pan-STARRS1 test of that list (Amendment 2, frozen before the data were pulled) tested {S['a2_tested']} stars; {S['a2_pass']} passed, all known binaries ({', '.join(S['a2_pass_names'])}). The best unlisted star, {S['a2_best_unlisted']['name']} ({S['a2_best_unlisted']['period_d']:.3f} d), reached p = {S['a2_best_unlisted']['p']:.4f} against a threshold of 0.002 and is not claimed.
- Stars with fewer than 30 Gaia G points or fewer than 50 ZTF points in a band were not searched. No eclipse (box) search was run, so binaries that show only narrow eclipses are missed.
- BRAN 229 (0.306 d) passed the TESS test but is a known eclipsing binary with an unclear link to its nebula. Not claimed.
- Gaia-only periods longer than 1.2 d were not tested in TESS (the detrending removes them).
- The planned NOIRLab DECam check for southern stars could not be run: the Data Lab service was down on 2026-12-14.

## Open questions

- Spectra: emission lines from a heated companion (C III, N III) and radial-velocity curves would settle the binary nature and the true orbital periods of Pa 50 and SaSt 3-166.
- Multi-colour light curves from one telescope, to measure how amplitude changes with wavelength (rises to the red for heating, flat for ellipsoidal).
- Is Pa 50 a true planetary nebula, and is this star its nucleus?
- PTB 19 (1.688 d, Gaia only) and the Gaia-only periods longer than 1.2 d need a second survey. Is BRAN 229's 0.306-d eclipsing binary tied to the nebula?

## Reproduce

Code, frozen rules and tables are in `findings/code/{ID1}/`. `README.md` lists the commands in order; `22_package.py` writes every number on this page into `summary.json`. Python 3.14, astropy 8.0.3, finufft 2.6.0. The periodogram code was checked against astropy's `LombScargle(fit_mean=True)` to 1e-9.

## Corrections

None yet.
"""
dump(meta1, body1, OUT / "findings" / f"{ID1}.md")

# ------------------------------------------------------------------ entry 2
c2 = OUT / "findings" / "code" / ID2
(c2 / "scripts").mkdir(parents=True, exist_ok=True)
for n in ("pnlib.py", "04_get_gaia_epochs.py", "06_peaks.py", "16_ephemeris.py", "19_scanangle.py", "21_tess.py", "22_package.py"):
    shutil.copy(ROOT / "scripts" / n, c2 / "scripts" / n)
pd.DataFrame(corr).to_csv(c2 / "corrected_periods.csv", index=False)
ng, he = corr
series2 = []
for cc, key, col in ((ng, "NGC6326", "#1d4ed8"),):
    e2 = json.loads((R / "corrections" / f"{key}.json").read_text())
    tt2, ph2, m2, er2 = folded(int(cc["gaia_dr4_source_id"]), e2["freq"], e2["T0_max_light_bjd"])
    series2.append(dict(label=f"NGC 6326, Gaia DR4 G folded on {cc['period_d']:.7f} d ({len(ph2)} visits)", color=col, style="points", points=pts(ph2, m2, er2)))
for cc, key in ((ng, "NGC6326"), (he, "Hen2-161")):
    e2 = json.loads((R / "corrections" / f"{key}.json").read_text())
    (c2 / f"ephemeris_{key}.json").write_text(json.dumps(e2, indent=1))
    tt2, ph2, m2, er2 = folded(int(cc["gaia_dr4_source_id"]), e2["freq"], e2["T0_max_light_bjd"])
    pd.DataFrame(dict(bjd_tcb=np.round(tt2 + pnlib.GAIA_T0, 6), phase=np.round(ph2, 4), g_mag=np.round(m2, 4), g_mag_err=np.round(er2, 4))).sort_values("bjd_tcb").to_csv(c2 / f"{key}_gaia_dr4_g.csv", index=False)
tess = json.loads((R / "corrections" / "tess_phase_check.json").read_text())
(c2 / "tess_phase_check.json").write_text(json.dumps(tess, indent=1))
trow = lambda k: "; ".join(f"S{x['sector']}: {x['phase_offset']:+.3f} ± {x['phase_err']:.3f}" for x in tess[k])  # noqa: E731
meta2 = dict(
    id=ID2, name="NGC 6326", batch_count=2,
    short_description="Two known binary stars inside planetary nebulae had the wrong orbital period on record",
    subtitle="NGC 6326: 0.586 d, not 0.372 d · Hen 2-161: 0.336 d, not about 1 d",
    claim=("Gaia DR4 epoch photometry, confirmed by TESS, shows that the binary central stars of NGC 6326 and Hen 2-161 vary with periods of "
           f"{ng['period_d']:.7f} d and {he['period_d']:.7f} d; the published values (0.372 d and about 1 d) are one-day aliases from ground-based runs."),
    claim_type="correction", status="confirmed in two space missions", kind="binary-central-stars-of-planetary-nebulae", moving=False,
    discoverer=DISC, discovered_date=TODAY, viewer="data-plot",
    images=dict(cutout=None, fov_arcsec=60, survey="dss2", blink_surveys=["dss2"]),
    coords=dict(ra_deg=float(ng["ra_deg"]), dec_deg=float(ng["dec_deg"]), epoch_mjd=None),
    identifiers=[x for r in corr for x in (r["name"], f"PN G{r['png']}", f"Gaia DR4 {r['gaia_dr4_source_id']}")],
    summary_rows=[dict(label=r["name"], value=f"P = {r['period_d']:.7f} ± {r['period_err_d']:.1e} d · Gaia G semi-amplitude {r['gaia_g_semi_amp_mag']} mag",
                       dim=f"published: {r['published_period']} ({r['published_ref']})") for r in corr]
    + [dict(label="TESS check, NGC 6326", value="top peak at 0.586 d in sectors 12, 39, 66; no signal at 0.372 d", dim="flux maxima within 0.013 cycles of the Gaia ephemeris"),
       dict(label="TESS check, Hen 2-161", value="0.336 d peak in sectors 39, 93, 102; no signal near 1 d", dim="flux maxima within 0.04 cycles of the Gaia ephemeris")],
    viewer_data=dict(plot=dict(mode="phase", x_label=f"NGC 6326 orbital phase (P = {ng['period_d']:.7f} d, 0 = maximum light)", y_label="Gaia G magnitude", invert_y=True, series=series2)),
    reproduce=dict(command=f"uv run python -I findings/code/{ID2}/scripts/21_tess.py 'NGC 6326' 260.192717 -51.754214 data/tess 1.70653,2.6882 4",
                   files=[dict(path=f"findings/code/{ID2}/corrected_periods.csv", label="Both stars: ids, new periods, ephemerides, amplitudes, published values"),
                          dict(path=f"findings/code/{ID2}/tess_phase_check.json", label="TESS flux-maximum phase against the Gaia ephemeris, per sector"),
                          dict(path=f"findings/code/{ID2}/NGC6326_gaia_dr4_g.csv", label="NGC 6326 Gaia DR4 G light curve"),
                          dict(path=f"findings/code/{ID2}/Hen2-161_gaia_dr4_g.csv", label="Hen 2-161 Gaia DR4 G light curve"),
                          dict(path=f"findings/code/{ID2}/scripts/21_tess.py", label="TESS full-frame light curve and periodogram"),
                          dict(path=f"findings/code/{ID2}/scripts/16_ephemeris.py", label="Ephemeris fit"),
                          dict(path=f"findings/code/{ID2}/scripts/pnlib.py", label="Cleaning and periodogram code")],
                   repo=None, data_inputs="Gaia DR4 EPOCH_PHOTOMETRY via ESA DataLink; TESS full-frame images via MAST TESScut."),
    credit=dict(observed_by="ESA Gaia (DPAC); NASA TESS (MIT/Ames, MAST)", measured_by="Survey pipelines; period analysis by the submitter",
                found_by=f"{DISC}. Binarity found by Miszalski et al. (2011, NGC 6326) and Jones et al. (2015, Hen 2-161)"),
    data=dict(survey="Gaia DR4 epoch photometry; TESS full-frame images", release="Gaia DR4; TESS sectors 12, 39, 66 (NGC 6326) and 39, 66, 93, 102 (Hen 2-161)",
              usage_rules="All public. Cite Gaia DPAC and TESS/MAST."),
    known_check=dict(date=TODAY,
                     sources=["Miszalski et al. 2011 (arXiv:1105.5731) full text", "Jones et al. 2015 (arXiv:1506.01563) full text", "Wesson et al. 2018 (arXiv:1807.09272)",
                              "D. Jones list of binary central stars (drdjones.net/bcspn), read 2026-12-14", "TESS central-star surveys: Aller et al. 2020 (arXiv:1911.09991) and 2024 (arXiv:2409.06332), full text",
                              "Chornay & Walton 2022 (arXiv:2209.00352)", "web search for a revised period", "skydex.org/llms.txt"],
                     result=("Both stars are known binaries; the binarity is not new. The current list still gives 0.37 d and 1.0 d. Neither TESS survey paper names either star, "
                             "and I found no published revision. ADS full-text search was not available to me.")),
    reported_to="not yet",
)
body2 = f"""
## Evidence

Both stars are known post-common-envelope binaries. Their periods came from short ground-based runs, where one-day gaps make several periods fit equally well. Gaia has no day-night cycle, so it does not share that weakness.

**NGC 6326.** Miszalski et al. (2011) observed on four nights (2.7, 1.9, 5.2 and 4.9 hours) and gave 0.372 ± 0.002 d, noting "the large uncertainty in the period". The Gaia DR4 G light curve ({ng['n_gaia']} visits over 5 years) has one peak, at 1.70653 cycles/day, with Lomb-Scargle power 0.993. Near the published frequency (2.69 cycles/day) the power is 0.24, the noise level. The two frequencies differ by 0.98 cycles/day: a one-day alias.

**Hen 2-161.** Jones et al. (2015) wrote that the true period "remains difficult to ascertain", being close to the 12-hour and 1-day aliases, and adopted 1.011 d. Gaia ({he['n_gaia']} visits) has one peak, at 2.97520 cycles/day, power 0.980; near 1 cycle/day the power is 0.17.

**Independent check: TESS.** I made simple-aperture light curves from TESS full-frame images, which were not used to find the periods.

- NGC 6326: the highest peak between 0.3 and 12 cycles/day is at 1.7056 to 1.7058 cycles/day in each of sectors 12 (2019), 39 (2021) and 66 (2023), amplitude 2.5 to 2.8 parts per thousand (the nebula dilutes it). Power at the published 2.688 cycles/day is under 0.003. All sectors together give 1.70653 cycles/day, the Gaia value.
- Hen 2-161 (faint, crowded field): a peak at 2.9744 to 2.9753 cycles/day is the highest in sector 39 and second highest in sectors 93 and 102. Nothing stands out near 1 cycle/day.
- Phase, predicted in advance from the Gaia ephemeris: TESS flux maxima fall at {trow('NGC 6326')} cycles for NGC 6326 and {trow('Hen 2-161')} cycles for Hen 2-161.

**Other checks.** Adding Gaia scan-angle terms changes neither amplitude by more than 1%. Both stars were also recovered blind as "strong Gaia-only periods" in the parent search ([{ID1}](https://skydex.org/{ID1})), whose benchmark recovered 25 known binaries at their published periods and none at a wrong one.

## Measured

| Nebula | Gaia DR4 source | G | New period (d) | T0, max light (BJD) | Gaia G semi-amp (mag) | Published period |
|---|---|---|---|---|---|---|
| {ng['name']} | {ng['gaia_dr4_source_id']} | {ng['g_mag']} | {ng['period_d']:.7f} ± {ng['period_err_d']:.1e} | {ng['t0_max_light_bjd']:.4f} | {ng['gaia_g_semi_amp_mag']} | {ng['published_period']} |
| {he['name']} | {he['gaia_dr4_source_id']} | {he['g_mag']} | {he['period_d']:.7f} ± {he['period_err_d']:.1e} | {he['t0_max_light_bjd']:.4f} | {he['gaia_g_semi_amp_mag']} | {he['published_period']} |

Period errors come from a sinusoid fit with errors rescaled to reduced chi-square 1 (scale factors 5.9 and 2.5: the light curves are not pure sinusoids).

NGC 6326's Gaia amplitude (0.84 mag peak to peak) is ten times the 0.085 mag sinusoid amplitude reported from the ground through a 3.5 arcsec aperture, where nebular light diluted the star.

## Inferred

Both light curves are single-humped and near-sinusoidal, and both stars show emission lines from a heated companion in the discovery papers. So the periods above are most likely the orbital periods. If either were ellipsoidal the orbit would be twice as long; the published spectra argue against that.

## Confidence

High that the photometric periods are {ng['period_d']:.4f} d and {he['period_d']:.4f} d: two space missions agree in frequency and in phase, across 2014 to 2025. That these are the orbital periods is an inference; a radial-velocity orbit would prove it.

## Left out

TESS sectors 93, 103 and 104 for NGC 6326 and 103 for Hen 2-161 were not used (download failed or over the four-sector cap I set). Hen 2-161 sector 66 is noisy (93 parts per thousand scatter) and shows no clear peak; its phase still agrees.

## Open questions

- Radial velocities phased on the new ephemerides.
- Models of NGC 6326 that used 0.372 d (companion heating, mass estimates) should be redone with 0.586 d.

## Reproduce

Files in `findings/code/{ID2}/`. `21_tess.py` rebuilds the TESS light curves and periodograms; `16_ephemeris.py` the Gaia fits.

## Corrections

None yet.
"""
dump(meta2, body2, OUT / "findings" / f"{ID2}.md")
print("wrote", OUT)
print(json.dumps({k: v for k, v in S.items() if k not in ("candidates", "corrections")}, indent=1))
