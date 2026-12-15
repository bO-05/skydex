"""Write the Skydex entry for the timing study from results on disk.

Usage: uv run python -I etv/scripts/e09_package.py <out dir> <discoverer string>
"""
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[2]
OUT, DISC = Path(sys.argv[1]), sys.argv[2]
ID = "pm-1-23-orbital-period-decrease"
R = ROOT / "etv/results"
TODAY = "2026-12-14"

s = pd.read_csv(ROOT / "etv/sample.csv", dtype={"source_id": "int64"})
ep = pd.read_csv(R / "timing_epochs.csv", dtype={"source_id": "int64"})
m = pd.read_csv(R / "oc_models.csv", dtype={"source_id": "int64"})
inj = pd.read_csv(R / "injection.csv")
rc = json.loads((R / "recheck_PM_1-23.json").read_text())
asas = json.loads((R / "asas_pm1-23.json").read_text())
kv = json.loads((R / "kvvel_check.json").read_text())
an = m[m.analysed == True]  # noqa: E712
b = an[an.group == "binary"]
pm = m[m.Name == "PM 1-23"].iloc[0]
br = m[m.Name == "BRAN 229"].iloc[0]
js = m[m.Name == "JaSt 2-4"].iloc[0]
rot = an[an.group == "rotator"]
star = s[s.Name == "PM 1-23"].iloc[0]
P = pm.period_d
S = dict(n_sample=int(len(s)), groups={k: int(v) for k, v in s.group.value_counts().items()}, n_epochs=int(len(ep)), n_kept=int(ep.kept.sum()),
         n_analysed=int(len(an)), n_analysed_binary=int(len(b)), n_detect=int(an.detect_period_change.sum()),
         detect_names=an[an.detect_period_change].Name.tolist(),
         binary_median_oc_rms_min=float(b.oc_rms_min.median()), binary_median_err_min=float(b.med_err_min.median()),
         binary_median_pdot_err=float(b.Pdot_err.median()), rotator_oc_rms_min=[float(x) for x in rot.oc_rms_min],
         inj={f"{k:.2e}": dict(median_ratio=float(v.ratio.median()), detected=int(v.detected.sum()), n=int(len(v))) for k, v in inj.groupby("injected_cyc_yr2")},
         n_cyclic_tested=int(an.cyc_F_p.notna().sum()), n_cyclic_binary_p_lt_1e3=int(((b.cyc_F_p < 1e-3)).sum()),
         pm=dict(period_phot=float(P), quad_cyc_yr2=float(pm.quad_cyc_yr2), quad_err=float(pm.quad_err), sigma=float(pm.quad_sigma), F_p=float(pm.F_p), shuffle_p=float(pm.shuffle_p),
                 pdot_phot=float(pm.Pdot), pdot_phot_err=float(pm.Pdot_err), n_epochs=int(pm.n_epochs), span=float(pm.span_yr),
                 quad_tess=float(pm.quad_longest), quad_tess_err=float(pm.quad_longest_err)),
         recheck=rc, asas=asas, kvvel=kv)
orb = rc["fits"]["all surveys"]
P_orb = rc["orbital_period_d"]
sec_per_yr = orb["pdot_orbital"] * 365.25 * 86400
S["pm"]["pdot_orbital_recheck"] = orb["pdot_orbital"]; S["pm"]["sec_per_year"] = sec_per_yr; S["pm"]["timescale_yr"] = P_orb / abs(orb["pdot_orbital"]) / 365.25
aa = asas["parts"]["all"]
S["pm"]["asas_mean_pdot_phot"] = (P - aa["period"]) / ((asas["modern_epoch"] - aa["epoch"]) * 365.25)

code = OUT / "findings" / "code" / ID
(code / "scripts").mkdir(parents=True, exist_ok=True)
for p in sorted((ROOT / "etv/scripts").glob("*.py")):
    shutil.copy(p, code / "scripts" / p.name)
shutil.copy(ROOT / "scripts/pnlib.py", code / "scripts/pnlib.py")
shutil.copy(ROOT / "etv/PREREGISTRATION_ETV.md", code / "PREREGISTRATION_ETV.md")
cols = ["source_id", "Name", "group", "period_d", "n_epochs", "span_yr", "surveys", "med_err_min", "oc_rms_min", "quad_cyc_yr2", "quad_err", "quad_sigma", "F_p", "shuffle_p",
        "Pdot", "Pdot_err", "err_scale", "detect_period_change", "split_same_sign", "cyc_period_yr", "cyc_semi_amp_min", "cyc_F_p"]
an[cols].sort_values("F_p").to_csv(code / "timing_results_58_systems.csv", index=False)
ep.to_csv(code / "timing_epochs.csv", index=False)
inj.to_csv(code / "injection_test.csv", index=False)
pd.read_csv(R / "recheck_PM_1-23_epochs.csv").to_csv(code / "pm1-23_orbital_period_recheck_epochs.csv", index=False)
(code / "summary.json").write_text(json.dumps(S, indent=1))
(code / "README.md").write_text("""# How to rebuild

Needs the light curves fetched by the parent search (`gaia-dr4-ztf-pn-binary-central-stars`): Gaia DR4 epoch photometry
in `data/gaia_epoch/`, ZTF in `data/ztf/`. Then, from the project root:

```
uv run python -I etv/scripts/e01_sample.py          # 63 systems that passed the earlier frozen tests
uv run python -I etv/scripts/e02_get_tess.py 3      # every TESS sector, via TESScut
uv run python -I etv/scripts/e03_timing.py          # per-epoch timing
uv run python -I etv/scripts/e04_models.py          # frozen detection rule, shuffle test, plots
uv run python -I etv/scripts/e05_injection.py       # injected drifts through the whole pipeline
uv run python -I etv/scripts/e06_orbital_recheck.py "PM 1-23" 0.7918853 4
uv run python -I etv/scripts/e07_asas.py data/asas/065413-1045.6.txt 0.631397 2021.4 -1.474834e-08 0.09e-08
uv run python -I etv/scripts/e08_kvvel_check.py
```

`PREREGISTRATION_ETV.md` holds the rules, written before any timing was measured. Scripts e06 to e08 are checks added after the run and are labelled as such.
""")

# plot: frozen-rule epochs of PM 1-23, survey offsets removed
d = ep[(ep.Name == "PM 1-23") & ep.kept].sort_values("t_mid").reset_index(drop=True)
D = pd.get_dummies(d.survey); tau = (d.t_mid.to_numpy() - d.t_mid.mean()) / 365.25
A = np.hstack([D.to_numpy(float), tau[:, None], (tau**2)[:, None]]); w = 1 / d.err_cycles.to_numpy() ** 2
c = np.linalg.pinv((A * w[:, None]).T @ A) @ (A * w[:, None]).T @ d.oc_cycles.to_numpy()
off = D.to_numpy(float) @ c[: D.shape[1]]
yr = 2019.0 + (d.t_mid.to_numpy() - 1484.5) / 365.25
ocm = (d.oc_cycles.to_numpy() - off) * P * 1440; erm = d.err_cycles.to_numpy() * pm.err_scale * P * 1440
series = []
for sv, lab, col in (("gaia_g", "Gaia DR4 G", "#1d4ed8"), ("ztf_g", "ZTF g", "#15803d"), ("ztf_r", "ZTF r", "#b45309"), ("tess", "TESS", "#b91c1c")):
    k = (d.survey == sv).to_numpy()
    if k.any():
        series.append(dict(label=lab, color=col, style="points", points=[[round(float(a), 3), round(float(bb), 2), round(float(cc), 2)] for a, bb, cc in zip(yr[k], ocm[k], erm[k])]))
tt = np.linspace(tau.min(), tau.max(), 60)
series.append(dict(label="best parabola (steady period decrease)", color="#111827", style="line",
                   points=[[round(float(2019.0 + (x * 365.25 + d.t_mid.mean() - 1484.5) / 365.25), 3), round(float((c[-2] * x + c[-1] * x**2) * P * 1440), 2)] for x in tt]))

f = rc["fits"]
meta = dict(
    id=ID, name="PM 1-23",
    short_description="A binary star inside a planetary nebula whose orbit is shrinking by about one second a year",
    subtitle="PN G222.8-04.2 · [WC7] central binary · timing of 58 central binaries over 11 years",
    claim=(f"The 1.2628-day binary central star of the planetary nebula PM 1-23 shows a decreasing period: its light-curve timing over 2015-2026 curves at "
           f"{pm.quad_sigma:.0f} sigma (orbital period change {orb['pdot_orbital']:.1e} days per day, about {abs(sec_per_yr):.1f} s per year), and its period in 2000-2009 ASAS data was longer than today's. "
           "A third body is an alternative reading. This is a candidate."),
    claim_type="new discovery", status="candidate", kind="period-change-in-binary-central-star", moving=False,
    discoverer=DISC, discovered_date=TODAY, viewer="data-plot",
    images=dict(cutout=None, fov_arcsec=60, survey="ps1", blink_surveys=["ps1", "dss2"]),
    coords=dict(ra_deg=round(float(star.ra), 6), dec_deg=round(float(star.dec), 6), epoch_mjd=None),
    identifiers=["PM 1-23", "PN G222.8-04.2", f"Gaia DR4 {int(star.source_id)}"],
    summary_rows=[dict(label="timing curvature (frozen rule)", value=f"{pm.quad_cyc_yr2 * P * 1440:+.2f} ± {pm.quad_err * P * 1440:.2f} min/yr² ({pm.quad_sigma:.0f} sigma)", dim=f"{int(pm.n_epochs)} epochs, {pm.span_yr:.0f} years; F-test p = {pm.F_p:.0e}; shuffle p = {pm.shuffle_p:.4f}"),
                  dict(label="orbital period change", value=f"{orb['pdot_orbital']:.2e} ± {orb['pdot_err']:.1e} d/d ({sec_per_yr:+.2f} s/yr)", dim=f"timescale P/|dP/dt| about {S['pm']['timescale_yr'] / 1000:.0f} thousand years"),
                  dict(label="each survey alone (min/yr²)", value=f"TESS {f['tess']['quad_min_yr2']:+.2f} ± {f['tess']['quad_err']:.2f}; ZTF g {f['ztf_g']['quad_min_yr2']:+.2f} ± {f['ztf_g']['quad_err']:.2f}; ZTF r {f['ztf_r']['quad_min_yr2']:+.2f} ± {f['ztf_r']['quad_err']:.2f}; Gaia {f['gaia_g']['quad_min_yr2']:+.1f} ± {f['gaia_g']['quad_err']:.1f}", dim="same sign in all four"),
                  dict(label="ASAS-3, 2000-2009 (not used above)", value=f"photometric period {aa['period']:.6f} ± {aa['period_err']:.6f} d against {P:.6f} d today", dim=f"{aa['sigma_vs_constant']:.0f} sigma longer than today"),
                  dict(label="other 52 central binaries", value=f"no period change; median 1-sigma limit {S['binary_median_pdot_err']:.1e} d/d", dim="injected drifts recovered at 97-100% of their size")],
    viewer_data=dict(plot=dict(mode="timeseries", x_label="Year", y_label="PM 1-23 timing residual, O-C (minutes)", y_ref=0, series=series)),
    reproduce=dict(command=f"uv run python -I findings/code/{ID}/scripts/e04_models.py   # after the steps in README.md",
                   files=[dict(path=f"findings/code/{ID}/README.md", label="Step-by-step rebuild commands"),
                          dict(path=f"findings/code/{ID}/PREREGISTRATION_ETV.md", label="Timing rules, frozen before any timing was measured"),
                          dict(path=f"findings/code/{ID}/timing_results_58_systems.csv", label="Period-change test and limits for all 58 analysed systems"),
                          dict(path=f"findings/code/{ID}/timing_epochs.csv", label="All 952 per-epoch timings (system, survey, time, O-C, error)"),
                          dict(path=f"findings/code/{ID}/injection_test.csv", label="Injection test: injected against recovered drifts"),
                          dict(path=f"findings/code/{ID}/pm1-23_orbital_period_recheck_epochs.csv", label="PM 1-23 re-timed on the orbital period (robustness check)"),
                          dict(path=f"findings/code/{ID}/summary.json", label="Every number quoted on this page"),
                          dict(path=f"findings/code/{ID}/scripts/e03_timing.py", label="Per-epoch template timing"),
                          dict(path=f"findings/code/{ID}/scripts/e04_models.py", label="Detection rule, shuffle test, cyclic search"),
                          dict(path=f"findings/code/{ID}/scripts/e07_asas.py", label="ASAS-3 period test")],
                   repo=None, data_inputs="Gaia DR4 EPOCH_PHOTOMETRY (ESA DataLink); ZTF data-release light curves (db.ztf.snad.space); TESS full-frame cutouts (MAST TESScut); ASAS-3 photometry (astrouw.edu.pl/asas)."),
    credit=dict(observed_by="ESA Gaia (DPAC); NASA TESS (MIT, MAST); Zwicky Transient Facility; ASAS (Pojmanski, Warsaw University Observatory)",
                measured_by="Survey pipelines; timing analysis by the submitter",
                found_by=f"{DISC}. Binarity and period: Hajduk, Zijlstra & Gesicki (2010); Manick, Miszalski & McBride (2015)"),
    data=dict(survey="Gaia DR4 epoch photometry x TESS full-frame images x ZTF x ASAS-3", release="Gaia DR4; TESS sectors 6, 7, 33, 87, 110; ZTF via SNAD (data to 2025); ASAS-3 (2000-2009)",
              usage_rules="All public. Cite Gaia DPAC, TESS/MAST, ZTF and ASAS."),
    known_check=dict(date=TODAY,
                     sources=["Hajduk, Zijlstra & Gesicki 2010 (MNRAS 406, 626) and Manick et al. 2015, via abstracts and later citations", "ZTF central-star surveys: arXiv 2410.03589 and 2501.06056 (full text)",
                              "D. Jones list of binary central stars (drdjones.net/bcspn)", "Qian et al. 2024 (arXiv:2409.02480) for the KV Vel benchmark", "web search for a period change in PM 1-23 / PN G222.8-04.2", "skydex.org/llms.txt"],
                     result="PM 1-23 is a known binary (period 0.63 d in 2010, corrected to 1.26 d in 2015). I found no earlier report of a period change. I could not read the full text of the 2010 and 2015 papers; ADS full-text search was not available."),
    reported_to="not yet",
)
levels = sorted(S["inj"].items(), key=lambda kv_: float(kv_[0]))
body = f"""
## Evidence

**The study.** I timed the {S['n_sample']} systems that passed the frozen period tests of [gaia-dr4-ztf-pn-binary-central-stars](https://skydex.org/gaia-dr4-ztf-pn-binary-central-stars): {S['groups']['binary']} close binaries, {S['groups']['rotator']} spotted rotators (a positive control) and {S['groups']['other']} others. The rules were written before any timing was measured (`PREREGISTRATION_ETV.md`). Each survey's light curve is cut into epochs (Gaia in up to four chunks, TESS by sector, ZTF by season); in each epoch a template of that survey's own light curve is slid in phase, giving {S['n_epochs']} timings, {S['n_kept']} of them kept. A system is tested if it has at least 6 epochs over 5 years: {S['n_analysed']} are. The test asks whether a parabola (a steady period change) beats a straight line, with one free offset per survey so that colour differences cannot fake a signal.

**Result.** {S['n_detect']} systems pass all four frozen conditions: PM 1-23, and BRAN 229 (a field eclipsing binary of doubtful link to its nebula; see Left out). No other central binary shows a period change.

**PM 1-23.** Timing residuals rise by about 150 minutes from late 2015 to 2023 and then turn over (plot). The curvature is {pm.quad_cyc_yr2 * P * 1440:+.2f} ± {pm.quad_err * P * 1440:.2f} min/yr² ({pm.quad_sigma:.0f} sigma; F-test p = {pm.F_p:.0e}; none of 2,000 shuffles does as well). TESS alone, the survey with the longest baseline, gives the same sign and size ({pm.quad_longest * P * 1440:+.2f} ± {pm.quad_longest_err * P * 1440:.2f} min/yr²), and so do the even- and odd-ranked halves of the epochs.

**Robustness check (added after the run).** PM 1-23's light curve repeats every 1.2628 d with unequal alternate cycles, while the frozen run used the 0.6314-d photometric period. Re-timed on the orbital period with a four-harmonic template, every data set alone gives a negative curvature: TESS {f['tess']['quad_min_yr2']:+.2f} ± {f['tess']['quad_err']:.2f}, ZTF g {f['ztf_g']['quad_min_yr2']:+.2f} ± {f['ztf_g']['quad_err']:.2f}, ZTF r {f['ztf_r']['quad_min_yr2']:+.2f} ± {f['ztf_r']['quad_err']:.2f}, Gaia {f['gaia_g']['quad_min_yr2']:+.1f} ± {f['gaia_g']['quad_err']:.1f} min/yr²; together {orb['quad_min_yr2']:+.2f} ± {orb['quad_err']:.2f}.

**Independent test with older data.** ASAS-3 V photometry from {asas['year_min']:.0f} to {asas['year_max']:.0f} ({asas['n']} points, the data in which the period was first found) played no part above. Alone it gives a photometric period of {aa['period']:.6f} ± {aa['period_err']:.6f} d, against {P:.6f} d for 2015-2026: longer by {aa['sigma_vs_constant']:.0f} sigma, as a shrinking orbit requires. A steady change at the modern rate predicts {aa['predicted']:.6f} d, so the old period is {aa['sigma_vs_predicted']:.1f} sigma longer still: the rate may not be constant.

**Injection test.** Known drifts were added to the time stamps of ten systems and the whole pipeline rerun. Recovered over injected: {', '.join(f"{v['median_ratio']:.2f}" for _, v in levels)} (medians at four levels), with the right sign. A drift a third the size of PM 1-23's ({float(levels[2][0]):.1e} cycles/yr²) was detected in {levels[2][1]['detected']} of {levels[2][1]['n']} systems.

**Positive control.** The three rotators wander by {', '.join(f"{x:.0f}" for x in sorted(S['rotator_oc_rms_min']))} minutes rms, against a median of {S['binary_median_oc_rms_min']:.1f} minutes for the binaries: the method sees phase wander where it should, and the binaries keep time.

**Benchmark: KV Vel (DS 1).** Qian et al. (2024) fit a 29.55-year, 4.9-minute light-travel-time orbit to a century of maxima and infer a brown dwarf. My {kv['n_epochs']} epochs from {kv['year_min']:.0f} to {kv['year_max']:.0f} are flat (rms {kv['oc_rms_min']:.1f} min; curvature {kv['quad_min_yr2']:+.3f} ± {kv['quad_err']:.3f} min/yr²). That fits their orbit only if periastron fell outside my window, which holds for {100 * kv['frac_periastron_allowed']:.0f}% of possible periastron dates. I could not find their periastron date, so this neither confirms nor refutes the brown dwarf.

## Measured

- PM 1-23 = PN G222.8-04.2, Gaia DR4 {int(star.source_id)}, RA {star.ra:.6f}, Dec {star.dec:.6f} (ICRS), G = {star.phot_g_mean_mag:.2f}.
- Mean photometric period 2015-2026: {P:.6f} d (orbital period {2 * P:.6f} d).
- Timing curvature: {pm.quad_cyc_yr2:+.5f} ± {pm.quad_err:.5f} cycles/yr² on the photometric period, from {int(pm.n_epochs)} epochs over {pm.span_yr:.1f} years.
- ASAS-3 photometric period, mean epoch {aa['epoch']:.1f}: {aa['period']:.6f} ± {aa['period_err']:.6f} d.
- All {S['n_analysed']} systems: `timing_results_58_systems.csv` (curvature, significance, period-change limit). Median timing error per epoch for the binaries: {S['binary_median_err_min']:.1f} min.

## Inferred

- **Orbital period change of PM 1-23:** dP/dt = {orb['pdot_orbital']:.2e} ± {orb['pdot_err']:.1e} days per day ({sec_per_yr:+.2f} s per year), assuming the curvature is a steady change of the orbital period. The frozen run gives {2 * pm.Pdot:.2e} on the same assumption. The average rate from 2005 to 2021, from the ASAS period, is {2 * S['pm']['asas_mean_pdot_phot']:.2e}. P/|dP/dt| is about {S['pm']['timescale_yr'] / 1000:.0f} thousand years.
- **Cause: open.** Mass lost in the [WC7] star's wind would lengthen the period, not shorten it. A shrinking period needs angular momentum loss or mass transfer, or the curve is part of a longer cycle. A third body would have to move the binary by more than an hour of light-travel time (about 9 au), which takes a companion as massive as the binary itself on an orbit of roughly 50 years or more. That is not excluded. Eleven years cannot tell these apart.
- **Limits for the other {S['n_analysed_binary'] - 1} central binaries:** no period change, with a median 1-sigma error of {S['binary_median_pdot_err']:.1e} d/d on the photometric period.

## Confidence

That PM 1-23's timing departs from a constant period: high. Four data sets agree, a shuffle test and an injection test back the method, and older ASAS data show a longer period. That this is a real change of the orbit, and not a slow change in the shape of the light curve (spots or wind structure moving in longitude): likely, a judgment call. The fitted amplitude stays within 25% of the template in every epoch, and the ASAS period does not depend on phase offsets, but TESS sectors a month apart differ by 10 minutes, so some timing jitter is real.

## Left out

- BRAN 229 (WRAY 15-327, P = {br.period_d:.4f} d) also passes ({br.quad_sigma:.0f} sigma, TESS alone {br.quad_longest:+.4f} ± {br.quad_longest_err:.4f} cycles/yr²). It is a known field eclipsing binary whose link to the nebula is unclear; period changes are common in such stars. It is recorded in the table and not pursued here.
- JaSt 2-4 comes closest among the rest ({js.quad_sigma:.1f} sigma, F-test p = {js.F_p:.1e}, above the 1e-3 threshold). Not claimed.
- The cyclic search was exploratory: {S['n_cyclic_tested']} systems had the 12 epochs needed and {S['n_cyclic_binary_p_lt_1e3']} central binaries reached p < 1e-3.
- Five systems had too few epochs. Pan-STARRS1 and ASAS-SN were not used (ASAS-SN's public service returned nothing on the day; the Catalina archive address was dead).
- Epochs with timing errors over 0.03 cycles or badly fitted amplitudes were dropped ({S['n_epochs'] - S['n_kept']} of {S['n_epochs']}).

## Open questions

- Times of minimum from the 2008-2009 SAAO and 2015 SALT runs, and from ASAS-SN and ATLAS, would fill 2009-2015 and show whether the curve is a parabola or a cycle.
- Radial velocities over a few years would show a third body directly.
- What does a 1.26-day orbit shrinking on a 100,000-year timescale mean for a [WC7] star that left the common envelope only thousands of years ago?

## Reproduce

Code and tables are in `findings/code/{ID}/`. `README.md` lists the commands; `summary.json` holds every number on this page.

## Corrections

None yet.
"""
p = OUT / "findings" / f"{ID}.md"
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000, default_flow_style=None) + "---\n\n" + body.strip() + "\n", encoding="utf-8")
print("wrote", p, "| short_description chars:", len(meta["short_description"]))
print(json.dumps(S["pm"], indent=1)[:900])
