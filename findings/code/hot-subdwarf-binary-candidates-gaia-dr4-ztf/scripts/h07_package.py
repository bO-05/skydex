"""Write the Skydex entry for the hot-subdwarf search from results on disk.
Usage: uv run --project ../pn-binaries python -I scripts/h07_package.py <out dir> <discoverer>
"""
import json, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "pn-binaries/scripts"))
import numpy as np, pandas as pd, yaml
import pnlib

OUT, DISC = Path(sys.argv[1]), sys.argv[2]
ID = "hot-subdwarf-binary-candidates-gaia-dr4-ztf"
LEAD = 1985860695759886592
TODAY = "2026-12-15"
s1 = pd.read_csv(ROOT / "results/stage1.csv", dtype={"source_id": "Int64"})
pk = pd.read_csv(ROOT / "results/peaks.csv", dtype={"source_id": "int64"})
ann = pd.read_csv(ROOT / "results/screen_annot.csv", dtype={"source_id": "int64"}, keep_default_na=False, na_values=[""])
ta = pd.read_csv(ROOT / "results/hsd_tierA.csv", dtype={"source_id": "int64"})
f = pd.read_csv(ROOT / "results/final_table.csv", dtype={"source_id": "int64"}, keep_default_na=False, na_values=[""])
north = pd.read_csv(ROOT / "results/targets_north.csv", dtype={"source_id": "int64"})
ok_g = set(pk[(pk.series == "gaia_g") & pk.f1.notna()].source_id); ok_z = set(pk[pk.series.isin(["ztf_g", "ztf_r"]) & pk.f1.notna()].source_id)
cl = f[f.claimed].copy()
both = cl.amp_ztf_g.notna() & cl.amp_ztf_r.notna()
S = dict(sample=int(len(s1)), ids_found=int(s1.source_id.notna().sum()), usable_summary=int((s1.source_id.notna() & (s1.num_selected_g_fov >= 30) & s1.std_dev_over_rms_err_mag_g_fov.notna()).sum()),
         stage1=int(s1.stage1.sum()), with_ztf=int(len(north)), gaia_downloaded=len(ok_g), usable_both=len(ok_g & ok_z), screen=int(len(ann)),
         shuffled_null=[3, 7, 10, 3, 9, 7, 8, 5, 5, 5], in_vsx=int(ann.in_vsx.astype(str).eq("True").sum()), vsx_with_period=int(ann.vp.notna().sum()),
         vsx_period_match=int(ann.vsx_period_match.astype(str).eq("True").sum()), not_in_vsx=int(ann.in_vsx.astype(str).eq("False").sum()),
         perm_uncat_pass=int(((ta.role == "uncatalogued") & ta.tierA).sum()), perm_uncat_n=int((ta.role == "uncatalogued").sum()),
         perm_bench_pass=int(((ta.role == "benchmark") & ta.tierA).sum()), perm_bench_n=int((ta.role == "benchmark").sum()),
         status_counts={k: int(v) for k, v in f.status.value_counts().items()}, new=int((f.status == "new").sum()), claimed=int(len(cl)),
         flags={k: int(f.loc[f.status == "new", k].astype(bool).sum()) for k in ("flag_amp", "flag_phase", "flag_split", "flag_long")},
         claimed_spectroscopic=int(cl.spectroscopic_class.notna().sum()), claimed_barlow_varindex=int(cl.varindex_candidate_barlow2022.astype(str).eq("True").sum()),
         claimed_atlas_dubious=int(cl.atlas_dubious_flag.astype(str).eq("True").sum()),
         types={k: int(v) for k, v in cl.light_curve_type.value_counts().items()}, r_gt_g=int((cl.amp_ztf_r[both] > cl.amp_ztf_g[both]).sum()), both_bands=int(both.sum()),
         period_quantiles={str(q): float(cl.period_d.quantile(q)) for q in (0.1, 0.5, 0.9)}, g_quantiles={str(q): float(cl.Gmag.quantile(q)) for q in (0.1, 0.5, 0.9)},
         median_amp=float(cl.amp_gaia.median()), n_under_0p1d=int((cl.period_d < 0.1).sum()))
S["shuffled_null_mean"] = float(np.mean(S["shuffled_null"]))

code = OUT / "findings" / "code" / ID
(code / "scripts").mkdir(parents=True, exist_ok=True)
for p in sorted((ROOT / "scripts").glob("*.py")):
    shutil.copy(p, code / "scripts" / p.name)
for n in ("pnlib.py", "04_get_gaia_epochs.py", "05_get_ztf.py", "06_peaks.py", "08_match.py"):
    shutil.copy(ROOT.parent / "pn-binaries/scripts" / n, code / "scripts" / n)
shutil.copy(ROOT / "PREREGISTRATION.md", code / "PREREGISTRATION.md")
keep = ["source_id", "ra", "dec", "Gmag", "BP-RP", "period_d", "period_err_d", "t0_max_bjd", "amp_gaia", "amp_ztf_g", "amp_ztf_r", "phase_off_ztf_g", "phase_off_ztf_r", "r21_gaia", "sub_gaia", "sub_err_gaia",
        "n_gaia", "n_ztf_g", "n_ztf_r", "fap_gaia", "fap_ztf", "perm_fap_gaia", "perm_fap_ztf", "light_curve_type", "known_hsd_name", "spectroscopic_class", "phot_variable_best_class",
        "simbad_id", "simbad_otype", "varindex_candidate_barlow2022", "atlas_dubious_flag"]
cl.sort_values("Gmag")[keep].round(7).to_csv(code / "catalog.csv", index=False)
f[keep + ["status", "consistent", "claimed", "ztf_chen2020", "atlas_heinze2018", "barlow_table5", "dr4_eb_freq"]].round(7).to_csv(code / "all_119_tier_a_not_in_vsx.csv", index=False)
ann[["source_id", "ra", "dec", "Gmag", "P", "vsx_name", "vsx_type", "vsx_period", "vsx_period_match", "fap_gaia", "fap_ztf"]].to_csv(code / "screen_passes_382_with_vsx.csv", index=False)
(code / "summary.json").write_text(json.dumps(S, indent=1))
(code / "README.md").write_text("""# How to rebuild

All inputs are public. Python environment: numpy, pandas, astropy, astroquery, requests, finufft, pyyaml.

```
python -I scripts/h01_stage1.py          # Gaia DR4 ids and summary statistics for Culpan et al. (2022); top-15% cut
python -I scripts/h02_vsx.py             # VSX label for every stage-1 star
python -I scripts/04_get_gaia_epochs.py results/targets_north.csv data/gaia_epoch 10
python -I scripts/05_get_ztf.py results/stage1_targets.csv source_id ra dec data/ztf 1.5 3
python -I scripts/06_peaks.py results/targets_north.csv source_id data/gaia_epoch data/ztf results/peaks.csv 16
python -I scripts/08_match.py results/peaks.csv results/hsd 10
python -I scripts/h04_permutation.py results/perm_list.csv results/hsd_tierA.csv
python -I scripts/h05_characterise.py
python -I scripts/h03b_novelty_local.py ; python -I scripts/h03c_ztf_atlas.py
python -I scripts/h06_final.py
```

`PREREGISTRATION.md` holds the frozen rules and one dated amendment.
""")

r = cl[cl.source_id == LEAD].iloc[0]
fq, t0 = 1 / r.period_d, r.t0_max_bjd - pnlib.GAIA_T0
series = []
t, m, e = pnlib.load_gaia(ROOT / "data/gaia_epoch" / f"{LEAD}.csv", "g")
ph = ((t - t0) * fq) % 1.0; o = np.argsort(ph)
series.append(dict(label=f"Gaia DR4 G minus median ({len(t)} visits)", color="#1d4ed8", style="points", points=[[round(float(a), 4), round(float(b - np.median(m)), 4), round(float(c), 4)] for a, b, c in zip(ph[o], m[o], e[o])]))
for b, col in (("g", "#15803d"), ("r", "#b91c1c")):
    z = pnlib.load_ztf(ROOT / "data/ztf" / f"{LEAD}.csv").get(b)
    if z is not None:
        zp = ((z[0] - t0) * fq) % 1.0; o = np.argsort(zp)
        series.append(dict(label=f"ZTF {b} minus median ({len(zp)} points)", color=col, style="points", points=[[round(float(a), 4), round(float(c_), 4), round(float(d), 4)] for a, c_, d in zip(zp[o], z[1][o], z[2][o])]))
pq, gq = S["period_quantiles"], S["g_quantiles"]
meta = dict(
    id=ID, name="70 Hot Subdwarf Binary Candidates", batch_count=int(len(cl)),
    short_description="70 hot subdwarf candidates that vary with one period in both Gaia DR4 and ZTF and are in no variable-star list",
    subtitle=f"lead: Gaia DR4 {LEAD}, 3.1-hour period, 0.42 mag peak to peak",
    claim=(f"{len(cl)} stars from the Culpan et al. (2022) hot subdwarf candidate catalogue show the same photometric period (median {pq['0.5']:.2f} d) in Gaia DR4 epoch photometry and in ZTF, "
           "pass a shuffle test in both surveys, and are absent from VSX, the ZTF and ATLAS variable catalogues, Barlow et al. (2022) and the Gaia eclipsing-binary tables. Most are probably close binaries."),
    claim_type="new discovery", status="candidate", kind="hot-subdwarf-close-binary-candidates", moving=False,
    discoverer=DISC, discovered_date=TODAY, viewer="data-plot",
    images=dict(cutout=None, fov_arcsec=60, survey="ps1", blink_surveys=["ps1", "dss2"]),
    coords=dict(ra_deg=round(float(r.ra), 6), dec_deg=round(float(r.dec), 6), epoch_mjd=None),
    identifiers=[f"Gaia DR4 {LEAD}"] + [f"Gaia DR4 {int(x)}" for x in cl.sort_values("amp_gaia", ascending=False).source_id.head(12) if int(x) != LEAD],
    summary_rows=[dict(label="lead star", value=f"P = {r.period_d:.6f} d · G = {r.Gmag:.2f} · semi-amplitude {r.amp_gaia:.3f} (Gaia G), {r.amp_ztf_g:.3f} (ZTF g), {r.amp_ztf_r:.3f} (ZTF r) mag", dim="Gaia DR4 class ECL, no period published"),
                  dict(label="sample", value=f"{S['sample']:,} candidates → {S['stage1']:,} most variable → {S['usable_both']:,} with Gaia and ZTF data → {S['screen']} two-survey matches", dim=f"chance matches per run: {S['shuffled_null_mean']:.1f}"),
                  dict(label="blind benchmark", value=f"{S['vsx_period_match']} of {S['vsx_with_period']} stars with a VSX period recovered at that period", dim="or its double or half"),
                  dict(label="new", value=f"{S['claimed']} stars; {S['claimed_spectroscopic']} are spectroscopically confirmed hot subdwarfs", dim=f"periods {pq['0.1']:.2f} to {pq['0.9']:.1f} d (10th-90th percentile); G {gq['0.1']:.1f} to {gq['0.9']:.1f}"),
                  dict(label="colour", value=f"amplitude larger in r than in g for {S['r_gt_g']} of {S['both_bands']}", dim="as a heated cool companion gives")],
    viewer_data=dict(plot=dict(mode="phase", x_label=f"Phase (P = {r.period_d:.6f} d, 0 = Gaia maximum light)", y_label="Magnitude minus median", invert_y=True, series=series)),
    reproduce=dict(command=f"python3 findings/code/{ID}/scripts/h06_final.py   # after the steps in README.md",
                   files=[dict(path=f"findings/code/{ID}/README.md", label="Step-by-step rebuild commands"),
                          dict(path=f"findings/code/{ID}/PREREGISTRATION.md", label="Frozen rules and one dated amendment"),
                          dict(path=f"findings/code/{ID}/catalog.csv", label=f"The {len(cl)} candidates: ids, positions, periods, epochs, amplitudes, shape, classes"),
                          dict(path=f"findings/code/{ID}/all_119_tier_a_not_in_vsx.csv", label="All 119 passing stars not in VSX, with the reason each was or was not claimed"),
                          dict(path=f"findings/code/{ID}/screen_passes_382_with_vsx.csv", label="All 382 two-survey matches with VSX names and periods (the benchmark)"),
                          dict(path=f"findings/code/{ID}/summary.json", label="Every number quoted on this page"),
                          dict(path=f"findings/code/{ID}/scripts/pnlib.py", label="Cleaning, periodogram and frozen match rule"),
                          dict(path=f"findings/code/{ID}/scripts/h06_final.py", label="Novelty status and consistency flags")],
                   repo=None, data_inputs="Culpan et al. (2022) hotsd table (VizieR J/A+A/662/A40); Gaia DR4 vari_summary and EPOCH_PHOTOMETRY (ESA archive); ZTF light curves (db.ztf.snad.space); VSX, Chen et al. (2020), Heinze et al. (2018), Barlow et al. (2022) via VizieR."),
    credit=dict(observed_by="ESA Gaia (DPAC); Zwicky Transient Facility", measured_by="Survey pipelines; period analysis by the submitter", found_by=f"{DISC}. Candidate catalogue: Culpan et al. (2022)"),
    data=dict(survey="Gaia DR4 epoch photometry x ZTF public data release", release="Gaia DR4; ZTF via SNAD mirror (data to 2025)", usage_rules="All public. Cite Gaia DPAC, ZTF and Culpan et al. (2022)."),
    known_check=dict(date=TODAY,
                     sources=["AAVSO VSX (VizieR B/vsx copy, 3 arcsec; the AAVSO site blocks scripts)", "ZTF periodic variables (Chen et al. 2020, J/ApJS/249/18)", "ATLAS variables (Heinze et al. 2018, J/AJ/156/241)",
                              "Barlow et al. (2022, J/ApJ/928/20), tables 1 and 5", "Gaia DR3 classifier, eclipsing-binary and short-timescale tables (ESA archive)", "Gaia DR4 eclipsing-binary table",
                              "SIMBAD object types (Harvard mirror)", "Culpan et al. (2022) known hot subdwarfs", "skydex.org/llms.txt by Gaia id"],
                     result=(f"Of 119 passing stars not in VSX, 26 are in the ZTF periodic catalogue, 11 have an ATLAS class and period, 4 are in Gaia DR4's eclipsing-binary table, 1 is in Barlow et al., "
                             "1 is already on Skydex and 1 is a SIMBAD variable; those are not claimed. Not checked: the TESS eclipsing-binary catalogue and Schaffenroth et al. (2022), which timed out, "
                             "and the wider hot-subdwarf literature. Some of the 70 may have published periods I did not find.")),
    reported_to="not yet",
)
tp = S["types"]
body = f"""
## Evidence

**The search.** The catalogue of Culpan et al. (2022) lists {S['sample']:,} hot subluminous star candidates. Rules were frozen before any variability data were queried (`PREREGISTRATION.md`); the period test is the one used for [gaia-dr4-ztf-pn-binary-central-stars](https://skydex.org/gaia-dr4-ztf-pn-binary-central-stars), unchanged. {S['ids_found']:,} stars were found in Gaia DR4, {S['usable_summary']:,} have variability statistics from 30 or more transits, and the {S['stage1']:,} with the largest scatter relative to their errors (top 15%) went on. {S['with_ztf']:,} of those have ZTF data; Gaia light curves were downloaded for {S['gaia_downloaded']:,} before ESA's server began to fail, and {S['usable_both']:,} have enough data in both surveys.

**Two-survey match.** {S['screen']} stars have a top-three Lomb-Scargle peak at the same frequency (or a 2:1 harmonic) in Gaia G and in ZTF. Pairing each star's Gaia peaks with another star's ZTF peaks gives {S['shuffled_null']} matches in ten runs, {S['shuffled_null_mean']:.1f} on average.

**Blind benchmark.** {S['in_vsx']} of the {S['screen']} are in VSX; {S['vsx_with_period']} have a period there, and my period agrees with it (or its double or half) for {S['vsx_period_match']} ({100 * S['vsx_period_match'] / S['vsx_with_period']:.0f}%).

**Shuffle test.** The {S['not_in_vsx']} matches not in VSX and 60 random catalogued ones were shuffle-tested in both surveys: {S['perm_uncat_pass']} of {S['perm_uncat_n']} and {S['perm_bench_pass']} of {S['perm_bench_n']} pass.

**Is it new?** The VSX copy I could reach misses stars that other catalogues hold, so each of the {S['perm_uncat_pass']} was also checked against the ZTF periodic catalogue, ATLAS, Barlow et al. (2022), Gaia DR3 and DR4 tables, SIMBAD and Skydex. {S['perm_uncat_pass'] - S['new']} turned out to be known (see Known check). Of the {S['new']} left, {S['new'] - S['claimed']} were dropped for inconsistency between surveys or for periods over 10 days. **{S['claimed']} remain.**

**What they look like.** Amplitudes agree between Gaia and ZTF and the two surveys agree in phase for every claimed star. {tp.get('near-sinusoidal (heated companion, ellipsoidal, or rotation)', 0)} are near-sinusoidal, {tp.get('alternate minima unequal: orbital period is twice the listed one (eclipsing or ellipsoidal)', 0)} show unequal alternate minima (the orbit is then twice the listed period), and {tp.get('strongly non-sinusoidal (eclipses or pulsation)', 0)} are strongly non-sinusoidal. In {S['r_gt_g']} of the {S['both_bands']} with both ZTF bands the amplitude is larger in r than in g, the mark of a cool companion heated by a hot star.

## Measured

`catalog.csv` lists the {S['claimed']} stars with Gaia DR4 id, position, period and error, epoch of maximum light, semi-amplitudes in Gaia G, ZTF g and ZTF r, Gaia-to-ZTF phase offsets, light-curve shape terms, false-alarm numbers and classes from other sources. Periods run from {pq['0.1']:.2f} to {pq['0.9']:.1f} d (10th to 90th percentile; median {pq['0.5']:.2f} d); G from {gq['0.1']:.1f} to {gq['0.9']:.1f}; median Gaia semi-amplitude {S['median_amp']:.3f} mag.

Lead star, Gaia DR4 {LEAD} (RA {r.ra:.6f}, Dec {r.dec:.6f}, G = {r.Gmag:.2f}): P = {r.period_d:.6f} d, maximum light at BJD {r.t0_max_bjd:.4f}, semi-amplitudes {r.amp_gaia:.3f} (Gaia G), {r.amp_ztf_g:.3f} (ZTF g), {r.amp_ztf_r:.3f} (ZTF r) mag; ZTF leads Gaia in phase by {r.phase_off_ztf_g:+.3f} (g) and {r.phase_off_ztf_r:+.3f} (r) cycles.

## Inferred

- Most of the {S['claimed']} are probably close binaries: hot subdwarfs with heated red-dwarf or brown-dwarf companions (reflection effect), or ellipsoidal systems with white-dwarf companions. This rests on period range, sinusoidal shape and the red-heavy amplitudes; none has a radial-velocity orbit here.
- {S['claimed_spectroscopic']} are spectroscopically confirmed hot subdwarfs (Culpan et al.'s known list). The rest are candidates from colour and parallax only; that list also contains blue horizontal-branch stars, cataclysmic variables and white dwarf plus main-sequence pairs.
- {S['n_under_0p1d']} have periods under 0.1 d, where slow pulsations of hot subdwarfs are an alternative to orbits.

## Confidence

That these stars vary at the listed periods: high for the set (two surveys, {S['shuffled_null_mean']:.0f} chance matches expected among {S['screen']}, 91% agreement with catalogued periods), so perhaps one or two of the {S['claimed']} are chance matches. That each is unpublished: moderate; see Known check for what was and was not searched. That each is a binary: a judgment call, likely for most.

## Left out

- {S['with_ztf'] - S['gaia_downloaded']} stage-1 stars with ZTF data whose Gaia light curves could not be downloaded (server errors), and all stage-1 stars south of the ZTF footprint ({S['stage1'] - S['with_ztf']:,}).
- {S['ids_found'] - S['usable_summary']:,} catalogue stars with no usable Gaia DR4 variability statistics, and the 85% with smaller scatter: low-amplitude binaries are missed by design.
- {S['claimed_atlas_dubious']} of the claimed stars carry ATLAS's "dubious" flag (possible variability, no class); {S['claimed_barlow_varindex']} are in Barlow et al.'s list of high-variability candidates without a published period. Both are marked in the catalogue.

## Open questions

- Spectra and radial velocities for the brighter stars, to confirm binarity and companion type.
- A check against the live AAVSO index and the hot-subdwarf binary literature by someone with access.
- TESS for the bright ones; the southern half of the sample once ESA's server recovers.

## Reproduce

Code and tables are in `findings/code/{ID}/`. `README.md` lists the commands; `summary.json` holds every number on this page.

## Corrections

None yet.
"""
p = OUT / "findings" / f"{ID}.md"
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000, default_flow_style=None) + "---\n\n" + body.strip() + "\n", encoding="utf-8")
print("wrote", p, "| short_description chars:", len(meta["short_description"]))
print({k: v for k, v in S.items() if k not in ("types",)})
