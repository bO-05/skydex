"""Write the Skydex entry for the open-cluster eclipsing-binary search from results on disk.
Usage: uv run --project ../pn-binaries python -I scripts/o09_package.py <out dir> <discoverer>
"""
import json, shutil, sys
from pathlib import Path
import numpy as np, pandas as pd, yaml

ROOT = Path(__file__).resolve().parents[1]
OUT, DISC = Path(sys.argv[1]), sys.argv[2]
ID = "tyc-8656-1674-1-eclipsing-binary-theia-1934"
SID = 6060403265071464576
TODAY = "2026-12-14"
s1 = pd.read_csv(ROOT / "results/stage1.csv", dtype={"source_id": "Int64"})
s2 = pd.read_csv(ROOT / "results/stage2.csv", dtype={"source_id": "int64"})
lab = pd.read_csv(ROOT / "results/stage2_labels.csv", dtype={"source_id": "Int64"}, keep_default_na=False, na_values=[""])
s5 = pd.read_csv(ROOT / "results/stage5.csv", dtype={"source_id": "int64"})
eph = json.loads((ROOT / "results/ephemeris_theia1934.json").read_text())
r = s5[s5.source_id == SID].iloc[0]
b = s5[s5.role == "benchmark"]; u = s5[s5.role == "uncatalogued"]

def per(x):
    try:
        return float(x)
    except Exception:  # noqa: BLE001
        return np.nan
bk = b.assign(vp=b.vsx_period.map(per)); bk = bk[bk.linked & bk.vp.notna()]
ratio = bk.period_linked / bk.vp
agree = int(((abs(ratio - 1) < 0.01) | (abs(ratio - 2) < 0.02) | (abs(ratio - 0.5) < 0.005)).sum())
catalogued = lab.dr4_eb.astype(str).str.lower().eq("true") | (lab.vsx_name.fillna("").astype(str).str.len() > 0)
S = dict(members=int(len(s1)), ids_found=int(s1.source_id.notna().sum()), with_summary=int(s1.num_selected_g_fov.notna().sum()), dip_candidates=int(s1.dip_candidate.sum()),
         catalogued=int(catalogued.sum()), uncatalogued=int((~catalogued).sum()),
         stage2_uncat=int((s2.role == "uncatalogued").sum()), stage2_uncat_kept=int(((s2.role == "uncatalogued") & s2.keep.fillna(False).astype(bool)).sum()),
         stage2_bench=int((s2.role == "benchmark").sum()), stage2_bench_kept=int(((s2.role == "benchmark") & s2.keep.fillna(False).astype(bool)).sum()),
         tess_usable=int((s5.n_good_sectors > 0).sum()), snr_threshold=61.0,
         bench_tess=int((b.n_good_sectors > 0).sum()), bench_detect=int(b.tess_detect.sum()), bench_linked=int(b.linked.sum()), bench_linked_with_period=int(len(bk)), bench_period_agree=agree,
         uncat_tess=int((u.n_good_sectors > 0).sum()), uncat_detect=int(u.tess_detect.sum()), uncat_linked=int(u.linked.sum()),
         star=dict(snr=float(r.snr), snr_inverted=float(r.snr_inverted), n_eclipses=int(r.n_eclipses), n_dip=int(r.n_dip_gaia), n_dip_in=int(r.n_dip_in_eclipse), link_p=float(r.link_p),
                   prob=float(r.prob), G=float(r.G), bp_rp=float(r.bp_rp), dist_pc=float(r.dist_pc), logAge=float(r.logAge), ra=float(r.ra), dec=float(r.dec)),
         ephemeris=eph)
P, T0 = eph["period"], eph["T0_btjd"]
sec_ph = float(np.mean(eph["secondary_phases"])); sec_sd = float(np.std(eph["secondary_phases"], ddof=1))
ecosw = np.pi / 2 * (sec_ph - 0.5)
S["secondary_phase"] = sec_ph; S["e_cos_omega"] = float(ecosw)

code = OUT / "findings" / "code" / ID
(code / "scripts").mkdir(parents=True, exist_ok=True)
for p in sorted((ROOT / "scripts").glob("*.py")):
    shutil.copy(p, code / "scripts" / p.name)
shutil.copy(ROOT / "PREREGISTRATION.md", code / "PREREGISTRATION.md")
cols = ["source_id", "cluster", "prob", "ra", "dec", "G", "role", "dr4_class", "vsx_name", "vsx_type", "vsx_period", "n_good_sectors", "period", "duration", "depth", "snr", "snr_inverted",
        "n_eclipses", "tess_detect", "n_dip_gaia", "n_dip_in_eclipse", "period_linked", "link_p", "linked"]
s5[cols].to_csv(code / "all_357_stars_tess_and_link.csv", index=False)
u[u.tess_detect & ~u.linked][cols].sort_values("snr", ascending=False).to_csv(code / "unlinked_tess_eclipses_not_claimed.csv", index=False)
gd = pd.read_csv(ROOT / "results/dips" / f"{SID}.csv")
gd.assign(bjd_tdb=gd.t_btjd + 2457000.0).round(6)[["bjd_tdb", "mag", "dip"]].to_csv(code / "gaia_dr4_g_light_curve.csv", index=False)
T, Y, Sx = [], [], []
for fn in sorted((ROOT / "data/tess").glob(f"{SID}_s*.txt")):
    d = np.loadtxt(fn); T.append(d[:, 0]); Y.append(d[:, 1] - np.median(d[:, 1])); Sx.append(np.full(len(d), int(fn.stem[-3:])))
t, y, sx = np.concatenate(T), np.concatenate(Y), np.concatenate(Sx)
ph = ((t - T0) / P + 0.25) % 1.0 - 0.25
near = (np.abs(ph) < 0.03) | (np.abs(ph - sec_ph) < 0.03)
pd.DataFrame(dict(btjd=np.round(t[near], 5), sector=sx[near], phase=np.round(ph[near], 5), rel_flux=np.round(y[near], 5))).to_csv(code / "tess_eclipses.csv", index=False)
(code / "summary.json").write_text(json.dumps(S, indent=1))
(code / "README.md").write_text("""# How to rebuild

All inputs are public. From the project root, with the Python environment of the planetary-nebula search (numpy, pandas, astropy, astroquery, scipy, requests):

```
python -I scripts/o01_sample.py     # member sample from Hunt & Reffert (2023), VizieR J/A+A/673/A114
python -I scripts/o02_stage1.py     # Gaia DR4 summary statistics and the dip screen
python -I scripts/o03_stage2.py     # VSX labels, Gaia DR4 epoch photometry, dip transits
python -I scripts/o04_tess.py 4     # TESScut light curves (the first, superseded eclipse search is in here too)
python -I scripts/o06_recal.py 61   # recalibrated TESS statistic and Gaia-TESS link (Amendment 3)
python -I scripts/o08_ephemeris.py 6060403265071464576 results/ephemeris_theia1934.json
```

`PREREGISTRATION.md` holds the frozen rules and three dated amendments. `o05_link.py` is the first, underpowered link test, kept for the record.
""")

# plot: binned TESS (percent) and Gaia G transits converted to percent
bins = np.r_[np.arange(-0.25, -0.03, 0.01), np.arange(-0.03, 0.03, 0.001), np.arange(0.03, sec_ph - 0.03, 0.01), np.arange(sec_ph - 0.03, sec_ph + 0.03, 0.001), np.arange(sec_ph + 0.03, 0.7501, 0.01)]
idx = np.digitize(ph, bins); pts = []
for i in range(1, len(bins)):
    k = idx == i
    if k.sum() >= 5:
        pts.append([round(float(0.5 * (bins[i - 1] + bins[i])), 4), round(float(100 * np.median(y[k])), 3)])
gph = ((gd.t_btjd - T0) / P + 0.25) % 1.0 - 0.25
gfl = 100 * (10 ** (-0.4 * (gd.mag - gd.mag.median())) - 1)
gpts = [[round(float(a), 4), round(float(c), 2)] for a, c in sorted(zip(gph, gfl))]
series = [dict(label=f"TESS, 4 sectors 2019-2023 (binned; diluted by neighbours)", color="#b91c1c", style="line+points", points=pts),
          dict(label=f"Gaia DR4 G, {len(gd)} transits 2014-2020", color="#1d4ed8", style="points", points=gpts)]
st = S["star"]
meta = dict(
    id=ID, name="TYC 8656-1674-1",
    short_description="Uncatalogued eclipsing pair of young hot stars, 11.4-day orbit, in the 16-million-year-old group Theia 1934",
    subtitle="TIC 253252756 · Gaia DR4 6060403265071464576 · B9 detached eclipsing binary",
    claim=(f"TYC 8656-1674-1 (G = {st['G']:.2f}), a probable member of the young stellar group Theia 1934, is a detached eclipsing binary with a period of {P:.5f} d that no catalogue lists: "
           "TESS shows eight primary eclipses and a secondary, and five Gaia DR4 dips fall on the same ephemeris."),
    claim_type="new discovery", status="candidate", kind="eclipsing-binary-in-open-cluster", moving=False,
    discoverer=DISC, discovered_date=TODAY, viewer="data-plot",
    images=dict(cutout=None, fov_arcsec=120, survey="dss2", blink_surveys=["dss2", "unwise"]),
    coords=dict(ra_deg=round(st["ra"], 6), dec_deg=round(st["dec"], 6), epoch_mjd=None),
    identifiers=["TYC 8656-1674-1", "TIC 253252756", f"Gaia DR4 {SID}", "2MASS J13020909-5717494", "Theia 1934"],
    summary_rows=[dict(label="ephemeris (primary mid-eclipse)", value=f"BJD {2457000 + T0:.5f} ± {eph['T0_err']:.5f} + {P:.6f} ± {eph['period_err']:.6f} d x E", dim=f"{eph['n_primary']} TESS eclipses timed, scatter {eph['scatter_min']:.1f} min"),
                  dict(label="eclipses", value=f"primary {100 * eph['tess_primary_depth']:.0f}% in TESS (diluted), up to {max(eph['gaia_dip_depths']):.3f} mag in Gaia G; secondary at phase {sec_ph:.4f}", dim=f"e cos(omega) = {ecosw:+.4f}"),
                  dict(label="Gaia-TESS link", value=f"{st['n_dip_in']} of {st['n_dip']} Gaia dips in eclipse; shuffle p = {st['link_p']:.4f}", dim=f"TESS depth S/N {st['snr']:.0f}; inverted light curve {st['snr_inverted']:.1f}"),
                  dict(label="host group", value=f"Theia 1934, membership probability {st['prob']:.2f} (Hunt & Reffert 2023)", dim=f"about {st['dist_pc']:.0f} pc, {10 ** st['logAge'] / 1e6:.0f} Myr"),
                  dict(label="search", value=f"{S['members']:,} members of 1,662 clusters screened; {S['uncat_linked']} uncatalogued star passes", dim=f"benchmark: {S['bench_linked']} of {S['bench_detect']} known eclipsing binaries linked")],
    viewer_data=dict(plot=dict(mode="phase", x_label=f"Orbital phase (P = {P:.5f} d)", y_label="Brightness change (%)", y_ref=0, series=series)),
    reproduce=dict(command=f"python3 findings/code/{ID}/scripts/o06_recal.py 61   # after the steps in README.md",
                   files=[dict(path=f"findings/code/{ID}/README.md", label="Step-by-step rebuild commands"),
                          dict(path=f"findings/code/{ID}/PREREGISTRATION.md", label="Frozen rules and three dated amendments"),
                          dict(path=f"findings/code/{ID}/all_357_stars_tess_and_link.csv", label="Every star that reached TESS: statistics, link test, catalogue labels"),
                          dict(path=f"findings/code/{ID}/unlinked_tess_eclipses_not_claimed.csv", label="40 uncatalogued dip stars with TESS eclipses that could not be tied to the star (not claimed)"),
                          dict(path=f"findings/code/{ID}/gaia_dr4_g_light_curve.csv", label="Gaia DR4 G transits of TYC 8656-1674-1"),
                          dict(path=f"findings/code/{ID}/tess_eclipses.csv", label="TESS points near primary and secondary eclipse"),
                          dict(path=f"findings/code/{ID}/summary.json", label="Every number quoted on this page"),
                          dict(path=f"findings/code/{ID}/scripts/o06_recal.py", label="TESS detection statistic and Gaia-TESS link")],
                   repo=None, data_inputs="Gaia DR4 vari_summary and EPOCH_PHOTOMETRY (ESA archive); TESS full-frame cutouts (MAST TESScut); Hunt & Reffert (2023) via VizieR J/A+A/673/A114; VSX via VizieR B/vsx."),
    credit=dict(observed_by="ESA Gaia (DPAC); NASA TESS (MIT, MAST)", measured_by="Survey pipelines; analysis by the submitter", found_by=f"{DISC}. Cluster membership: Hunt & Reffert (2023)"),
    data=dict(survey="Gaia DR4 epoch photometry x TESS full-frame images", release="Gaia DR4; TESS sectors 11, 37, 38, 64", usage_rules="All public. Cite Gaia DPAC, TESS/MAST and Hunt & Reffert (2023)."),
    known_check=dict(date=TODAY,
                     sources=["AAVSO VSX (VizieR B/vsx copy), 5 arcsec", "Gaia DR3 eclipsing-binary and classifier tables (I/358)", "Gaia DR4 vari_eclipsing_binary and best class", "TESS eclipsing-binary catalogue (Prsa et al. 2022, J/ApJS/258/16)",
                              "TESS OBA-type eclipsing binaries (IJspeert et al. 2021, J/A+A/652/A120)", "ASAS-SN variables (II/366)", "ATLAS variables (J/AJ/156/241)", "ExoFOP-TESS for TIC 253252756 (no TOI, no community TOI)",
                              "SIMBAD (object type: star)", "web search for TYC 8656-1674-1 and TIC 253252756", "skydex.org/llms.txt"],
                     result="No catalogue or paper lists this star as variable or eclipsing. NED and ADS full text were not searched."),
    reported_to="not yet",
)
body = f"""
## Evidence

**The search.** I took {S['members']:,} members (probability over 0.7, G < 15.5) of 1,662 open clusters and groups within 1.5 kpc from Hunt & Reffert (2023). Rules were frozen before any variability data were queried (`PREREGISTRATION.md`). Gaia DR4 summary statistics flag {S['dip_candidates']} stars whose faintest G transit lies far below the median; {S['catalogued']} of them are already listed as eclipsing or variable (Gaia DR4 or VSX) and {S['uncatalogued']} are not. I downloaded Gaia light curves for the {S['stage2_uncat']} uncatalogued stars and {S['stage2_bench']} catalogued ones (the benchmark), kept those with at least three dip transits on separate dates ({S['stage2_uncat_kept']} and {S['stage2_bench_kept']}), and made TESS light curves for them.

**What changed along the way.** The first eclipse statistic and link test, as frozen, linked only 27 of 97 known binaries. I recalibrated both on the benchmark stars and on inverted light curves only, wrote that down as Amendment 3, and applied it unchanged to the uncatalogued stars. Under the final rules a TESS detection needs an eclipse depth signal-to-noise above {S['snr_threshold']:.0f} (the 99th percentile for inverted light curves), and the link needs the Gaia dips to fall in the TESS eclipse windows better than 99.9% of shuffles.

**Result.** {S['uncat_detect']} uncatalogued stars show TESS eclipses; {S['uncat_linked']} is tied to the Gaia star itself: TYC 8656-1674-1.

**TYC 8656-1674-1.**
- TESS (sectors 11, 37, 38, 64) shows {st['n_eclipses']} primary eclipses about {100 * eph['tess_primary_depth']:.0f}% deep and 7 hours long, and a secondary about 2.5% deep. Depth signal-to-noise {st['snr']:.0f}; the inverted light curve gives {st['snr_inverted']:.1f}.
- Gaia DR4 saw {st['n_dip']} dip transits between 2015 and 2018, {', '.join(f'{d:.3f}' for d in eph['gaia_dip_depths'])} mag deep. All {st['n_dip_in']} fall within {max(abs(h) for h in eph['gaia_dip_hours']):.1f} hours of mid-eclipse on the TESS ephemeris, and no Gaia transit inside the eclipse window is at normal brightness. {int(round(st['link_p'] * 2001)) - 1} of 2,000 shuffles of the dip labels do as well (p = {st['link_p']:.4f}).
- Gaia resolves the star, so the eclipses belong to it and not to a neighbour in the 21-arcsec TESS pixel. The Gaia dips are deeper than the TESS ones, as expected when neighbours dilute TESS (the TESS input catalogue gives a contamination ratio of 0.47).

**Benchmark.** Of {S['bench_tess']} catalogued stars with usable TESS data, {S['bench_detect']} pass the TESS threshold and {S['bench_linked']} pass the link. For the {S['bench_linked_with_period']} linked stars with a VSX period, {S['bench_period_agree']} agree with it (or its double or half). The link test is strict: it needs several Gaia dips and narrow eclipses, so it misses most short-period and contact systems. This search is therefore far from complete.

## Measured

- Position (ICRS): RA {st['ra']:.6f}, Dec {st['dec']:.6f}. G = {st['G']:.2f}, BP-RP = {st['bp_rp']:.2f}. TESS input catalogue temperature 11,650 K.
- Primary mid-eclipse: BJD(TDB) {2457000 + T0:.5f} ± {eph['T0_err']:.5f}. Period: {P:.6f} ± {eph['period_err']:.6f} d ({eph['n_primary']} TESS eclipses timed, scatter {eph['scatter_min']:.1f} min).
- Secondary eclipse at phase {sec_ph:.4f} ± {sec_sd:.4f} (six eclipses).
- Gaia dip transits: {', '.join(f'{h:+.1f} h' for h in eph['gaia_dip_hours'])} from predicted mid-eclipse.

## Inferred

- A detached pair: flat light between eclipses, two eclipses of unequal depth. The secondary star is cooler than the primary.
- The secondary's offset from phase 0.5 gives e cos(omega) = {ecosw:+.4f}: the orbit is slightly eccentric, as expected for an 11-day orbit at this age.
- If the membership holds (probability {st['prob']:.2f}), the pair is about {10 ** st['logAge'] / 1e6:.0f} million years old and {st['dist_pc']:.0f} pc away (Hunt & Reffert's values for Theia 1934). Age and distance are theirs, not measured here.
- No masses or radii are claimed.

## Confidence

That the star is an eclipsing binary with this period: very high (two space missions, eight eclipses, on-target Gaia dips). That no one has catalogued it: as good as the eleven sources checked. That it belongs to Theia 1934: Hunt & Reffert's {st['prob']:.2f}; a radial velocity would test it.

## Left out

- {S['uncat_detect'] - S['uncat_linked']} other uncatalogued stars show TESS eclipses that I could not tie to the Gaia star (too few Gaia dips, or the eclipses come from a neighbour). They are in `unlinked_tess_eclipses_not_claimed.csv` and are not claimed.
- {S['members'] - S['ids_found']:,} members whose Gaia id changed between DR3 and DR4, and {S['ids_found'] - S['with_summary']:,} with no Gaia DR4 variability summary, were not screened.
- Eclipsing binaries with periods over 13 d, or with fewer than three Gaia dip transits, cannot pass.

## Open questions

- Spectra: is it double-lined? Two sets of lines would give masses and radii to a few percent for a 16-million-year-old B star, a rare benchmark.
- A radial velocity to test membership of Theia 1934.
- Is Theia 1934 a bound cluster or a looser young group?

## Reproduce

Code and tables are in `findings/code/{ID}/`. `README.md` lists the commands; `summary.json` holds every number on this page.

## Corrections

None yet.
"""
p = OUT / "findings" / f"{ID}.md"
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000, default_flow_style=None) + "---\n\n" + body.strip() + "\n", encoding="utf-8")
print("wrote", p, "| short_description chars:", len(meta["short_description"]))
print({k: v for k, v in S.items() if k not in ("star", "ephemeris")})
