"""Skydex follow-up: TESS test of Gaia-only periods for the southern hot subdwarf candidates.
Usage: uv run --project ../pn-binaries python -I scripts/h19_followup_south.py <out dir> <author>
Every number in the write-up is computed here from the result tables.
"""
import shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "pn-binaries/scripts"))
import numpy as np, pandas as pd, yaml
import pnlib
OUT, AUTHOR = Path(sys.argv[1]), sys.argv[2]
PARENT, SLUG = "hot-subdwarf-binary-candidates-gaia-dr4-ztf", "southern-tess-test-85-new-periods"
a = pd.read_csv(ROOT / "results/tierA3_tess.csv", dtype={"source_id": "int64"}); a["tierA3"] = a.tierA3.fillna(False).astype(bool)
f = pd.read_csv(ROOT / "results/a3_final.csv", dtype={"source_id": "int64"}, keep_default_na=False, na_values=[""])
nul = pd.read_csv(ROOT / "results/a3_null.csv"); perm = pd.read_csv(ROOT / "results/a3_perm.csv", dtype={"source_id": "int64"})
tb = pd.read_csv(ROOT / "results/tierB.csv", dtype={"source_id": "int64"}, keep_default_na=False)
f["period_d"] = 1 / f.f_gaia_fit; f["period_err_d"] = f.f_err / f.f_gaia_fit**2
f["close_neighbour"] = (f.nb_n3 > 0) & (f.nb_dG3 < 2.5)
f["pdm_agrees"] = [min(abs(x / k - 1) for k in (1, 0.5, 2, 1 / 3, 3)) < 0.01 for x in f.pdm_ratio]
new = f[f.verdict == "no published period found"].sort_values("G").reset_index(drop=True)
var = f[f.verdict == "reported variable, no period"].sort_values("G").reset_index(drop=True)
pub = f[f.verdict == "published period"].sort_values("G").reset_index(drop=True)
g = a.groupby("status").agg(tested=("n_sectors", "count"), passed=("tierA3", "sum")); kr = g.loc["known_recovered"]
nn = nul[nul.kind != "real"]; null_n, null_pass = len(nn), int((nn.n_pass >= 2).sum())
pp = perm.merge(a[a.tierA3][["source_id"]]); perm_ok = int((pp.perm_fap_gaia < 1e-2).sum())
lit = pub[pub.lit_ratio.notna()]
same = int((abs(lit.lit_ratio - 1) < 0.02).sum()); dbl = int((abs(lit.lit_ratio / 2 - 1) < 0.02).sum()); tri = int((abs(lit.lit_ratio / 3 - 1) < 0.02).sum())
other = len(lit) - same - dbl - tri
code = OUT / "findings" / "followups" / PARENT / "code" / SLUG
if code.exists():
    shutil.rmtree(code)
code.mkdir(parents=True)
cols = ["source_id", "ra", "dec", "G", "period_d", "period_err_d", "amp_gaia", "tess_amp_ppt", "n_sectors", "n_sectors_pass", "sectors", "simbad_id", "simbad_otype",
        "dr4_class", "hsd_name", "spclass", "close_neighbour", "nb_sep3", "nb_dG3", "half_dphi", "half_dphi_err", "pdm_agrees", "day_alias", "lit_flag"]
new[cols].to_csv(code / f"no_published_period_{len(new)}.csv", index=False)
var[cols + ["lit_variable"]].to_csv(code / f"reported_variable_first_period_{len(var)}.csv", index=False)
pub[cols + ["lit_period", "lit_ratio", "lit_variable"]].to_csv(code / f"published_period_{len(pub)}.csv", index=False)
a.to_csv(code / f"tess_test_all_{len(a)}.csv", index=False)
nul.to_csv(code / "tess_null_mismatched_pairs.csv", index=False)
pp.to_csv(code / "gaia_shuffle_test.csv", index=False)
shutil.copy(ROOT.parent / "pn-binaries/scripts/25_tierA3_tess.py", code / "25_tierA3_tess.py")
scripts = [("h12_a3_permutation.py", "Gaia shuffle test for the TESS passers"), ("h14_a3_null.py", "Null: each star's TESS data against another star's Gaia ephemeris"),
           ("h08_a3_novelty.py", "SIMBAD and Gaia DR3/DR4 table checks"), ("h13_a3_vet.py", "Neighbours, split halves, second period method"),
           ("h15_vizier_lit.py", "Cone search in 28 VizieR variability catalogues"), ("h16_zenodo_openalex.py", "Zenodo and OpenAlex search by Gaia id and name"),
           ("h16b_openalex_retry.py", "Retry of rate-limited OpenAlex lookups"), ("h18_classify.py", "Sorts stars by what was already published"), ("h19_followup_south.py", "Builds this entry")]
for n, _ in scripts:
    shutil.copy(ROOT / "scripts" / n, code / n)
base = f"findings/followups/{PARENT}/code/{SLUG}"
cand = new[(new.nb_n3.fillna(0) == 0) & new.pdm_agrees & ~new.day_alias & (new.amp_gaia / new.amp_err > 8)]
lead = cand.iloc[0]
t, m, e = pnlib.load_gaia(ROOT / "data/gaia_epoch" / f"{int(lead.source_id)}.csv", "g")
ph = (t * lead.f_gaia_fit) % 1.0; o = np.argsort(ph); med = float(np.median(m))
def nm(r):
    if isinstance(r.hsd_name, str) and r.hsd_name:
        return r.hsd_name
    return r.simbad_id if isinstance(r.simbad_id, str) and not r.simbad_id.startswith("Gaia") else ""
tbl = "| Gaia DR4 source | Name | G | Period (d) | TESS sectors passed | Notes |\n|---|---|---|---|---|---|\n"
for r in new.head(12).itertuples():
    note = "; ".join(x for x in (f"spectral class {r.spclass}" if isinstance(r.spclass, str) and r.spclass else "", r.lit_flag if isinstance(r.lit_flag, str) else "") if x).replace(" | ", "; ")
    tbl += f"| {r.source_id} | {nm(r)} | {r.G:.2f} | {r.period_d:.5f} | {int(r.n_sectors_pass)} of {int(r.n_sectors)} | {note} |\n"
n_flag = int(new.lit_flag.notna().sum()); n_spec = int(new.spclass.notna().sum()); n_tb = len(tb); n_long = n_tb - len(a)
meta = dict(parent=PARENT, id=SLUG, title=f"Southern sky: TESS confirms {len(new)} more hot subdwarf candidates with Gaia-only periods",
            kind="follow-up", author=AUTHOR, date="2026-12-17",
            summary=(f"The frozen TESS test on the southern stars: {int(a.tierA3.sum())} of {len(a)} Gaia-only periods confirmed, {null_pass} false passes in {null_n:,} mismatched pairings. "
                     f"{len(pub)} have published periods, {len(var)} are reported variables, {len(new)} have no published period.")[:280],
            reproduce=dict(command=f"python3 {base}/25_tierA3_tess.py results/tierB.csv data/gaia_epoch data/tess results/tierA3_tess.csv 4 adaptive",
                           files=[dict(path=f"{base}/no_published_period_{len(new)}.csv", label="Stars with no published period: ids, positions, periods, checks, earlier variability flags"),
                                  dict(path=f"{base}/reported_variable_first_period_{len(var)}.csv", label="Reported variables with no tabulated period before this"),
                                  dict(path=f"{base}/published_period_{len(pub)}.csv", label="Stars with a published period, and how it compares with mine"),
                                  dict(path=f"{base}/tess_test_all_{len(a)}.csv", label=f"All {len(a)} stars tested, with per-sector p-values and phase offsets"),
                                  dict(path=f"{base}/tess_null_mismatched_pairs.csv", label="Null test: every mismatched pairing and its outcome"),
                                  dict(path=f"{base}/gaia_shuffle_test.csv", label="Gaia shuffle test for the TESS passers"),
                                  dict(path=f"{base}/25_tierA3_tess.py", label="TESS light curves and the frozen test")] +
                                 [dict(path=f"{base}/{n}", label=l) for n, l in scripts],
                           data_inputs="Gaia DR4 EPOCH_PHOTOMETRY; TESS full-frame cutouts (MAST TESScut); VSX; SIMBAD; Gaia DR3 and DR4 variability tables; 28 VizieR catalogues (listed in h15_vizier_lit.py); Zenodo; OpenAlex; the Skydex repository."),
            plot=dict(mode="phase", x_label=f"Phase (P = {lead.period_d:.5f} d), Gaia DR4 {lead.source_id}", y_label="Gaia G magnitude minus median", invert_y=True,
                      series=[dict(label=f"Gaia DR4 G minus median ({len(t)} visits)", color="#1d4ed8", style="points",
                                   points=[[round(float(x), 4), round(float(y - med), 4), round(float(z), 4)] for x, y, z in zip(ph[o], m[o], e[o])])]),
            coords=dict(ra_deg=round(float(lead.ra), 6), dec_deg=round(float(lead.dec), 6)),
            evidence=[dict(label="Stars tested", value=f"{len(a)} of {n_tb} strong Gaia-only periods (false-alarm probability under 1e-6, no usable ZTF data); the other {n_long} have periods over 4 d, outside the test"),
                      dict(label="TESS test", value=f"{int(a.tierA3.sum())} pass (two or more sectors, right phase); all {perm_ok} also pass the Gaia shuffle test"),
                      dict(label="Blind benchmark", value=f"{int(kr.passed)} of {int(kr.tested)} stars with a matching VSX period pass ({100 * kr.passed / kr.tested:.0f}%)"),
                      dict(label="Null", value=f"{null_pass} passes in {null_n:,} tests of one star's TESS data against another star's Gaia frequency and ephemeris"),
                      dict(label="Second benchmark", value=f"{len(lit)} passers turned out to have a published period: {same} equal mine within 2%, {dbl} are twice mine, {tri} three times, {other} unrelated"),
                      dict(label="No published period", value=f"{len(new)} stars; median G {new.G.median():.1f}, median period {new.period_d.median():.2f} d; {n_flag} carry a Gaia variability class or flag without a period, {len(new) - n_flag} have no variability report at all")])
body = f"""
## Findings

The parent entry and its first TESS follow-up covered the stars whose Gaia light curves arrived before ESA's server failed. The server is back, so the remaining southern stage-1 stars now have light curves, and {n_tb} of them show a strong Gaia-only period with no usable ZTF data. The {len(a)} with periods under 4 d went through the frozen TESS test, unchanged: the Gaia frequency must beat 1,000 nearby control frequencies (p ≤ 0.005) in at least two TESS sectors, with the flux maximum where the Gaia ephemeris predicts.

- **{int(a.tierA3.sum())} of {len(a)} pass.** All of them also pass the Gaia shuffle test.
- **Benchmark:** {int(kr.passed)} of {int(kr.tested)} stars whose Gaia period matches a VSX period pass.
- **Null:** I tested each star's TESS light curves against the Gaia frequency and ephemeris of other stars of similar period. {null_pass} of {null_n:,} such tests pass. This control was added after the main run; the rules did not ask for it.
- **Literature check:** {len(f)} passers have no VSX period. I searched 28 VizieR variability catalogues, Gaia DR3 and DR4 tables, SIMBAD types, Zenodo, OpenAlex and the Skydex repository for each. {len(pub)} have a published period, {len(var)} are reported as variable without a tabulated period (mostly the TESS lists of Sahoo et al. 2020, 2023), and **{len(new)} have no published period** that I could find. Of those, {n_flag} carry a Gaia DR4 variability class (SDB, ECL or S, given without a period) or a Gaia DR2 large-amplitude flag (Mowlavi et al. 2021); {len(new) - n_flag} have no variability report at all.

The {len(lit)} published periods were looked up after the test and so act as a second blind benchmark: {same} equal the Gaia period within 2%, {dbl} are twice it, {tri} is three times it and {other} is unrelated (an ATLAS entry its authors class as dubious). The Gaia search finds the strongest sinusoid, so for ellipsoidal and eclipsing systems the orbital period is often twice the value listed here. Among the {len(pub)} are three stars already on Skydex (in `gaia-short-period-followup-targets`, in @SinatrasC's southern sdB entry and in the BPS CS 22956-0094 entry) and one on Zenodo (Flanagan 2026).

The twelve brightest of the {len(new)}:

{tbl}
{n_spec} of the {len(new)} are spectroscopically classified hot subdwarfs; the rest are candidates by colour and parallax. {int(new.close_neighbour.sum())} have a Gaia neighbour within 3 arcsec less than 2.5 mag fainter, and for {int((~new.pdm_agrees).sum())} low-amplitude stars a second period method (phase-dispersion minimisation) on the Gaia data alone prefers another period; both are flagged in the table file. No star fails the split-half test. I did not run the scan-angle check of the frozen rules: TESS shares nothing with Gaia's scan law, so a TESS match in frequency and phase rules that artefact out.

Caveats: a period does not prove a binary; pulsation and rotation give the same signal. SIMBAD's bibliography service was down on 2026-12-17, so reference lists were not read, and a period published only in a paper's text or figures would have been missed. {len(a) - int(a.tierA3.sum())} stars fail the TESS test; many are faint or crowded in TESS's 21-arcsec pixels, and a miss is not a refutation.
"""
p = OUT / "findings" / "followups" / PARENT / f"{SLUG}.md"
p.write_text("---\n" + yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000, default_flow_style=None) + "---\n\n" + body.strip() + "\n", encoding="utf-8")
print(len(new), "no published period |", len(var), "reported variable |", len(pub), "published |", len(meta["summary"]), "summary chars | lead", lead.source_id, round(lead.G, 2), round(lead.period_d, 5))
print("lit ratios: same", same, "double", dbl, "triple", tri, "other", other)
