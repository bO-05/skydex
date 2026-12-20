# SK1_REPORT.md — real S_k for the EJ Stage 0 template WU

**Item** OCS-EJ-SK-1 (D30). **Branch** `ocs-ej-sk-1` (off `ocs-ej-a2-1` = cc08954).
**Harness** DeepSeek / WorkBuddy on the Omen. **Scope** build + offline tests +
synthetic-subset dry run only; the farm-msi full run is a separate dispatch.

**Status: BUILD DONE. K5 is NOT evaluated (Sec. 6). No real S_k value exists yet,
and none is claimed here.**

---

## 0. Result in one paragraph

The pipeline now computes S_k per pre-registration Sec. 6.2 — the last-500-Myr
Cabrera ejecta, placed in Gaia G by the Evans Sec. 2.5 mock-photometry chain and
counted inside the pre-declared whole-lifetime CR90 region R_k — with the
containment ratio and the product-region content reported alongside, a K5 check
that refuses to score a surrogate photometry backend, and a Stage 0 recompute
mode that re-derives only the S_k-dependent outputs (F_I floor and reasons, K7
arm-runnability, `gate_expected`) from the committed `out0` artefacts without
touching the seal or `c_k`. 28 new offline tests pass; the full offline suite is
165 passed. The full read of the 19.4 GB archive is gated to the farm, so **no
Arm C S_k exists yet**; the numbers in Sec. 4–5 come from synthetic ejecta pushed
through the *real* vendored masks and are labelled as such throughout. The
recompute was exercised end to end at the pre-registered 10^5 experiments: it
turns the placeholder's 0-in-sample, not-runnable, PROCEED-at-5.36 state into 57
in-sample clusters, both arms runnable, and PROCEED at 3.19 over the in-sample
set — but every one of those 57 comes from a synthetic dry-run row, so **none of
it is a prediction and none of it may be quoted as a result.**

Two pre-existing defects were found in the region construction and are recorded
in Sec. 3 (SK-2, SK-3) with the measurement that demonstrates them. They are
**ruling material, not fixed here**: they change R_k, a pre-declared quantity,
and `ej/cabrera.py` is outside this item's write paths. Two further defects in
this item's own preview helper (SK-7, SK-8) were found and fixed.

---

## 1. What was built

| Path | What it is |
|---|---|
| `paper/j/pipeline/ej/sk.py` | the S_k module: archive-layout reader, 500 Myr selection + snapshot recorder, NEJECT recorder, Evans mock-photometry chain (MIST-table backend and a labelled surrogate), Gaia detectability cut, R_k construction and integration, containment ratio, product-region content, K5 check, S_k table writer with a `s_k_provenance` column, dry-run driver |
| `paper/j/pipeline/stage0.py` | new `recompute-sk` mode and `recompute_sk()`: reads B_k and c_k from the committed `out0` artefacts, re-derives the S_k-dependent outputs only, asserts the seal and `c_k` are byte-identical |
| `paper/j/tests/test_sk.py` | 28 offline tests (the brief's write path said `paper/j/pipeline/tests/`; the suite actually runs from `paper/j/tests/`, so the tests live there — recorded as SK-6) |
| `paper/j/SK1_REPORT.md` | this report |

CLI (run inside `paper/j/pipeline`):

```
python ej/sk.py regions  --out <dir>                    # PM-mask diagnostics
python ej/sk.py dryrun   --out <dir> [--n-clusters N]    # synthetic, real masks
python ej/sk.py compute  --extract-dir DIR --params CSV --sk-table CSV [--backend table --mist-grid FILE]
python ej/sk.py k5       --sk-table CSV --backend table
python ej/sk.py synth-table --out <dir> [--params dryrun.csv] [--sk-table CSV]
python stage0.py recompute-sk --out0 out0 --out out-sk [--sk-table CSV] [--f-i F] [--gate-n-mc N]
```

---

## 2. Method

### 2.1 The archive layout (read from Cabrera's own release code)

The Zenodo archive `data.tar.gz` holds, per cluster,
`data/mwgcs/<NAME>/output_N-10_ejections.txt` alongside `hp_probs.fits` and
`pm_probs.fits` (confirmed against the D13 listing: all 149 mwgcs directories
carry exactly these three files). The literal `N` is Cabrera's own hard-coded
filename, not a placeholder to be filled in.

The ejecta table is comma-separated with a header row and carries present-day
Galactocentric position (kpc) and velocity (km/s): the release reads it with
`usecols=["X", "Y", "Z", "U", "V", "W"]`. Its `time` column is the ejection time
in Myr since the start of the integration, running 0 → 14000, with **14000 = the
present day**. "Ejecta alive within the last 500 Myr" is therefore
`time >= 13500`, and `ej/sk.py` refuses any table whose times fall outside
`[0, 14000]` rather than silently mis-selecting.

The present-day sky position and proper motion come from the same transform the
release uses to build the published masks —
`SkyCoord(frame=Galactocentric, x=X, y=Y, z=Z, v_x=U, v_y=V, v_z=W)
.transform_to(ICRS)`, then `.pm_ra_cosdec` / `.pm_dec` — so the 500 Myr sample
and R_k are in one frame by construction. The transform's constants are recorded
in the output (`frame_constants()`: astropy version, galcen distance, z_sun,
galcen_v_sun).

### 2.2 The Evans mock-photometry chain (Sec. 2.5)

The recipe is reproduced step by step in `EVANS_RECIPE`, with the verbatim
phrases kept in `EVANS_QUOTES`. Two backends implement it:

* `backend="table"` — the farm backend: `load_mist_grid()` reads a vendored
  `(mass, [Fe/H], age) → (M_G, G-G_RP)` table (the farm-side stand-in for BRUTUS
  over MIST), `absolute_g()` interpolates it in mass at the nearest
  (metallicity, age) node — the same "each star carries its parent cluster's
  metallicity and its CMC timestep's age" structure Evans describe — and
  `apparent_g()` adds the distance modulus and A_G.
* `backend="surrogate"` — an explicitly labelled offline placeholder
  (`SURROGATE_NOTE`): a textbook main-sequence mass–luminosity stand-in with no
  isochrone, no metallicity dependence and no extinction model. **`k5_check`
  refuses to score it**, because a surrogate total is not a test of the Evans
  recipe.

Detectability is recorded in two readings, never conflated. The **magnitude
window** is this pipeline's frozen Sec. 2.1 cut, `13.0 <= G <= 20.7`
(`config.G_MAG_MIN/MAX`). Evans' own Sec. 2.5 criterion is not a hard cut at all
— it is the probabilistic GaiaUnlimited query `P(ast) = P(ast|DR3) * P(DR3)`
with `epsilon_ast <= P(ast)` — so `gaia_detectable()` accepts an `sf_callable`
hook and records `sf_applied`; when no selection function is supplied it says so
in the output rather than substituting one. Evans' colour window
`G - G_RP in [0.3, 0.9]` is available but **off by default**, because Sec. 2.1
states that cut belongs to Evans' feasibility box and not to this selection.

### 2.3 R_k and S_k

R_k is the Sec. 2.4 product region: order-4 CR90 sky tiles × the 50 × 50 CR90
proper-motion cells, both read from the shipped FITS files. S_k is the number of
500 Myr Gaia-detectable ejecta whose (sky tile, PM cell) lies in R_k, which is
the Sec. 6.2 fixed reading (`mu = 1` tests the published rate inside the
pre-declared region). Also reported per cluster:

* the **containment ratio** — the 500 Myr signal inside the whole-lifetime CR90
  region over the same signal inside its own 90 per cent region, the latter built
  by applying the published construction (tile histogram → CR90 tiles; PM
  histogram → CR90 cells) to the 500 Myr sample itself;
* the **product-region containment fraction** — reported both empirically (the
  fraction of the 500 Myr detectable sample that lands in the product region)
  and under the independence assumption (sky marginal content × PM marginal
  content), since Sec. 2.4/8.0(ii) states the product of two 90 per cent
  marginals is not a 90 per cent joint region;
* the **snapshot quantisation** — the distinct ejection times the file actually
  contains, their median spacing and how many fall in the window. Sec. 6.2 states
  the release is 11 snapshots at ~0.35 Gyr; the recorder tests that rather than
  assuming it, and a mismatch is a finding, not a failure;
* the **NEJECT reading** — see 2.4;
* the out-of-domain fraction of the sample's proper motions, which the finite
  50 × 50 domain makes a real loss.

### 2.4 The NEJECT reading (Sec. 6.2's explicit instruction)

Sec. 6.2 (and Sec. 1's Arm C parenthetical) require the pipeline to record which
of the two published NEJECT descriptions the header carries. Both readings are
recovered from the files themselves, not assumed:

* `neject_total` — the NEJECT keyword, whose header comment in the release
  writer is "Total number of ejected objects" (and whose value is literally the
  row count the writer assigns, so it is checked against `n_ejecta_rows` when a
  table is supplied);
* `neject_inside_domain` — NEJECT × COVERAGE, the count inside the stored PM
  domain, COVERAGE being documented by the same writer as "Fraction of objects
  within the histogram domain".

For NGC 7099 the vendored file gives NEJECT 73,864 and COVERAGE 0.999188, i.e.
73,804 inside the domain — the two readings differ by 0.08 per cent, and the
recorded reading is the total.

---

## 3. Findings

**SK-1 — the archive's ejecta layout and time convention were undocumented in
this repo and are now pinned.** The D13 listing proves the file set; the
`time` convention (0 → 14000 Myr, present = 14000) is stated only in a comment in
Cabrera's integrator. `ej/sk.py` refuses a table whose times fall outside that
range, so a convention change fails loudly instead of silently selecting nothing
or everything. No action needed beyond recording it.

**SK-2 — `cabrera.read_pm_prob` reads the wrong HDU, so the PM region in use is
not the published CR90 region.** `read_pm_prob` returns `hdul[1].data`. In the
shipped files HDU 0 is the normalised 2-D PM histogram (its sum equals the
header's COVERAGE: 0.999188 for NGC 7099) and HDUs 1 and 2 are the 50 and 90 per
cent credible-region masks, exactly as the release writes them. So the pipeline
reads the **CR50 mask** and then `regions.cr90_pm_cells` re-ranks it, taking the
top cells until 90 per cent of *that* mask's mass — about 91 per cent of CR50.

Measured over all 149 vendored clusters (`python ej/sk.py regions`):

| quantity | min | median | mean | max |
|---|---|---|---|---|
| published CR90 PM cells (HDU 2) | 2 | 93 | 98.0 | 283 |
| CR50 PM cells (HDU 1) | 1 | 16 | 16.2 | 36 |
| cells the pipeline actually uses (`cr90_pm_cells(CR50)`) | 1 | 15 | 15.0 | 33 |
| mass fraction of HDU 0 inside the HDU-2 CR90 mask | 0.9000 | 0.9021 | 0.900 | 0.9801 |

The pipeline's PM region is smaller than CR90 in **149 of 149** clusters, by a
median factor of 5.4 in cell count. The PM cut is applied on the signal side
only (B_k is a sky-tile quantity), so this biases S_k low — conservatively, but
not as pre-registered.

**SK-3 — `regions.GridPM` indexes the PM mask transposed relative to the shipped
files.** `GridPM.value` reads `mask[j, i]` with `i` the mu_alpha* cell and `j`
the mu_delta cell (regions.py:24-26 states the convention as
`[mu_delta, mu_alpha*]`). The shipped arrays are the other way round: the release
builds them with `np.histogram2d(scej.pm_ra_cosdec.value, scej.pm_dec.value,
bins=[xbinedges, ybinedges])`, and numpy histograms its first argument along axis
0, so axis 0 is mu_alpha*. The measurement is decisive — reading the HDU-2 CR90
mask **as shipped** captures ≥ 90 per cent of the histogram mass in all 149
clusters (median 0.9021), while reading it transposed captures ≤ 0.108 in the
worst case and ≥ 0.5 in **0 of 149** clusters.

`ej/sk.py` therefore carries its own `PMRegion` in the shipped order and records
`cr90_mass_fraction` on every run, so an axis-order change cannot pass unnoticed.
The pipeline's own `GridPM` is left untouched (outside the write paths) and is
pinned by a test, so the two conventions cannot drift silently.

**SK-4 — amendment A2.3's stated premise does not hold for the shipped files.**
A2.3 records that "the shipped pm_prob.fits headers carry no PM-domain bounds,
resolution or COVERAGE keys", which is why K4 check (c) is recorded
`not_available` in `out0/unit_resolution.json`. The shipped **primary** header
does carry them: `PMRCDMIN -30`, `PMRCDMAX 30`, `PMDMIN -45`, `PMDMAX 15`,
`PMNUM 51`, `COVERAGE 0.999188`, `NEJECT 73864` — and the four bounds are exactly
`PM_DOMAIN_PAPER`. The keys are absent only from HDU 1, which is the extension
`read_pm_prob` reads. So K4's unit conclusion (mas/yr) is unchanged and is in
fact *confirmed by the file* rather than inferred from the figure axes, and K4
check (c) is available rather than not-available. This is a correction to a
ratified amendment, so it needs a ruling; no pipeline behaviour is changed here.

**SK-5 — the Stage 0 `gate_expected` block is not a gate over the in-sample
list.** The committed `out0/stage0_outputs.json` reports `n_clusters: 149` in the
gate and PROCEED at median Z_0(H1) = 5.36, while the same file reports
`n_in_arm_c: 0` and `arm_c_runnable: false`. Both come from the S_k = 1.0
placeholder: `sum_S2_over_B` is 3.3e-06, every cluster falls below F_I, and the
gate was nonetheless run over all 149 template clusters with the placeholder
signal. `recompute-sk` therefore reports the gate twice — over all template
clusters (matching the committed convention, for comparison) and over the
in-sample (above-floor) set, which is what Sec. 3 and Sec. 8.2 describe. The
in-sample number is the corrected reading.

**SK-6 — the brief's write path `paper/j/pipeline/tests/` does not exist.** The
suite runs from `paper/j/tests/`; the new tests are there. Recorded so the next
item's brief does not repeat it.

The next two are defects in this item's own code, found while preparing the
report and fixed here. They are listed separately from SK-1…SK-6 because those
are pre-existing conditions in the pipeline that need a ruling; these needed
only a patch.

**SK-7 — `synth-table` replaced a measured `S_k = 0` with a synthetic draw and
then labelled it as measured.** `synth_sk_table` selected the carried-through
value with `base.get(n) or <fallback>`. A legitimate `S_k = 0.0` is falsy, so
the 21 clusters whose dry run produced zero detectable ejecta inside R_k were
silently given log-normal draws, and `pm_region_source` was overwritten with the
string `dryrun` for every row it carried through — a provenance tag written into
a column that means something else entirely (`pm_region_source` says where the
PM part of R_k came from). Net effect on the preview: the full-table total moved
from 13,546.71 to 13,605.94 and 21 fabricated values were indistinguishable from
measured ones. Fixed by testing for absence explicitly (`is None`/`""`), by
carrying the base row's other columns through instead of blanking them, and by
adding a dedicated `s_k_provenance` column. `pm_region_source` now keeps its own
meaning. Four tests pin the behaviour. **The floor and gate preview numbers
below were recomputed after this fix**; the pre-fix numbers were above 57 / below
73 / missing 40 and gate 5.659 — i.e. the fill did not change the verdict, which
is the point of the next finding.

**SK-8 — `sk.py` defined `synthetic_ejections` twice.** The second definition
(identical body) silently shadowed the first, so an edit to the visible copy
would have had no effect. Removed; a test now parses the module and fails on any
duplicated top-level name.

A note on the seal, so a future reader does not read a false mismatch: the
sealed file is **self-describing**. `signal_tiles.sealed.json` carries its own
`sha256` key, and that value — 53dd9947…, also recorded as
`signal_tiles_seal_sha256` in `stage0_outputs.json` — is the hash of
`canonical(signal_tiles)`, *not* the hash of the file. The file's own sha256 is
2ed82312…. Both are reported in Sec. 4.4, and the recompute asserts the file
hash is unchanged (the payload hash follows from it, and
`guard.from_sealed_file` re-verifies the pair on every read).

---

## 4. Offline evidence

### 4.1 Tests

`pytest -q` in `paper/j/tests` on CPython 3.12.14 with the pinned farm
requirements: **165 passed**, of which **28 are new** (`test_sk.py`) — snapshot
selection and its time-convention guard, the snapshot quantisation recorder, the
magnitude window and the optional colour window, selection-function sampling,
MIST-grid interpolation, the surrogate/K5 refusal, the NEJECT recorder, the
PM axis-order guard, `in_region` against a longhand digitise loop, out-of-domain
exclusion, the frame transform round trip, a full `sk_for_cluster` end-to-end
pass, the S_k table round trip, the K5 arithmetic, the Stage 0 recompute with its
seal/`c_k` byte-identity assertion, a table-set mismatch rejection, a no-network
guard, the labelled dry run, and the four provenance tests added with SK-7/SK-8
(a measured `S_k = 0` survives `synth-table`; `pm_region_source` is not
overloaded; the dry-run table tags itself; no duplicated top-level definition).

### 4.2 PM-mask diagnostics over all 149 vendored templates

`python ej/sk.py regions --out <dir>` — the table in SK-2 and SK-3 above. Every
cluster's CR90 mask was verified to hold ≥ 90 per cent of its own histogram mass
(149/149) and to fail that test when transposed (0/149).

### 4.3 Dry run — synthetic ejecta, real masks

`python ej/sk.py dryrun --out <dir> --n-clusters 149`

Ejecta are drawn from the documented generative model of
`synthetic_ejections_for_cluster` (the cluster's real Baumgardt distance and VB21
position/proper motion transformed to Galactocentric, a Gaussian position
scatter, an isotropic 50–400 km/s radial outflow, ejection times on the 350 Myr
grid, uniform masses), then pushed through the real vendored masks by the same
code path the farm run uses. **These are not science numbers.**

* clusters that can be anchored (template + Baumgardt + VB21 all present):
  **98 of 149** — the other 51 template clusters have no Baumgardt distance or no
  VB21 row, which is itself the reason the Stage 0 `in_cabrera` count is 130, not
  149;
* total S_k over those 98 clusters: **13,403**, mean 136.8 per cluster; median 18,
  range 0–342;
* **21 of the 98 come out at exactly S_k = 0** — no synthetic ejecton in the
  500 Myr window lands inside that cluster's R_k. These are real zeroes, not
  missing values, and the table records them as such (SK-7). Note that `S_k = 0`
  is not the same as "no ejecta": 20 of the 21 also have an empty 500 Myr
  detectable set, but NGC 5053 has 91 detectable ejecta and still counts zero
  inside R_k — the two are different quantities and the table keeps them apart;
* every cluster reports `pm_region_source = cr90`, the CR90 mass fraction, the
  snapshot record (41 distinct times, median spacing 350 Myr, 2 in the 500 Myr
  window) and the NEJECT readings. The containment ratio and both product-region
  content columns are populated for 78 of the 98 — they are left empty where the
  500 Myr detectable set is empty, since both are ratios with that count in the
  denominator and are undefined rather than zero;
* every row carries `s_k_provenance = dryrun-synthetic-ejecta`;
* K5 is reported as **not evaluated** with the reason, because the backend is the
  surrogate.

The per-cluster dry-run S_k table is at the end of this report.

### 4.4 The recompute on a synthetic full table

The recompute needs all 149 template clusters; the dry run can anchor 98. For the
plumbing preview the remaining 51 are filled from a documented log-normal draw
(`synth-table`), so the table is **synthetic and explicitly labelled** — it is
not a prediction and must not be presented as one. The table's own
`s_k_provenance` column carries the split: **98 `dryrun-synthetic-ejecta` +
51 `synthetic-fill`**.

`python stage0.py recompute-sk --out0 out0 --out out-sk --sk-table sk_table.full.csv`

| quantity | committed `out0` (S_k = 1.0 placeholder) | recompute on the synthetic table |
|---|---|---|
| F_I floor: above / below / missing | 0 / 130 / 40 | 57 / 73 / 40 |
| `n_in_arm_c` = `n_in_arm_e` | 0 | 57 |
| `arm_c_runnable` (K7) | false | true |
| `total_S_k` | 149 (the placeholder) | 13,546.71 |
| `sum_S2_over_B` | 3.31e-06 | 5.53e-02 |
| gate over all template clusters | PROCEED, median Z_0(H1) 5.36 | PROCEED, median Z_0(H1) 5.26 |
| gate over the in-sample set | — (not reported) | PROCEED, median Z_0(H1) 3.19 |
| seal payload `sha256(canonical(signal_tiles))` | 53dd9947… | **unchanged**, `intact: true` |
| seal file `sha256(signal_tiles.sealed.json)` | 2ed82312… | **unchanged**, `intact: true` |
| `c_k` vector | — | **unchanged**, `intact: true`, n = 149 |

Both gate rows are the **pre-registered 10^5 experiments** (seed 20261012), not a
reduced run: `n_mc: 100000` in both blocks of `sk_recompute.json`. The
all-clusters row uses the committed convention (every template cluster, matching
what `out0` reports) purely so the two columns are comparable; the in-sample row
is the reading Sec. 3 / Sec. 8.2 actually describe (SK-5). A 4,000-experiment
preview run beforehand gave 5.641 and 3.200 — the verdict and the in-sample
number are stable against the experiment count, which is why the 10^5 value is
the one quoted.

Floor sensitivity on the same table (`cl.floor_sensitivity`, exploratory):
F_I = 1e-5 → 67 in-sample; 1e-4 → 57; 1e-3 → 23.

**Where the 57 come from — the fill does not manufacture in-sample clusters.**
This is the one robustness claim the preview supports, and it is worth stating
exactly. Of the 57 above-floor clusters, **57 are `dryrun-synthetic-ejecta` and 0
are `synthetic-fill`**; their `S_k²/B_k` runs 1.13e-04 to 7.68e-04 against the
F_I = 1e-4 threshold. The 32 `synthetic-fill` rows that reach the cluster list
max out at `S_k²/B_k = 2.39e-06`, two orders of magnitude below the floor. So the
51 log-normal values — the arbitrary part of this table — contribute nothing to
the in-sample set, the runnability flags or the in-sample gate. They do inflate
`sum_S2_over_B` and the all-clusters gate, which is a second reason to read the
in-sample row instead. This does **not** make the 57 meaningful: they are still
synthetic ejecta, and the real archive will move them.

Two structural facts the recompute makes visible and that the orchestrator should
have: the S_k table has 149 rows but only 130 of those clusters have a VB21 orbit
row, so 19 template clusters never enter the cluster list at all; and the
committed `cluster_in_out.json` has 170 records while `per_cluster` has 149.
Note also that `_floor_counts` tallies the 170 records, so `above + below = 130`
is the template ∩ VB21 set and `missing = 40` is the VB21 clusters that are not
in the template set — `missing` is not "below" and not a gap in the table.

---

## 5. K5 status — not evaluated, and what it needs

Sec. 6.2 requires the pipeline to reproduce Evans' ~130 Gaia-detectable stars
within 20 per cent (band 104–156) or Kill K5. **That test cannot be run on the
Omen and has not been run.** The raw ejecta snapshots exist only on the MSI
(a 19.4 GB local cache, md5-verified at fetch); the Omen carries
only the vendored mask subset. `k5_check` is implemented, unit-tested on a
synthetic that reproduces 130 by construction, and **refuses to return a verdict
for any backend that is not the Evans backend**, so a surrogate total can never
be mistaken for a K5 result.

The exact inputs the farm run still needs (the brief's "record the exact inputs
tried" clause), none of which exists in the repo today:

1. the archive extract — `data/mwgcs/<NAME>/output_N-10_ejections.txt` per
   cluster, i.e. `extract_cabrera.py` extended to the ejections members (it
   currently extracts only the two FITS files and deliberately skips them);
2. a vendored MIST/BRUTUS `(mass, [Fe/H], age) → (M_G, G-G_RP)` grid for the
   `table` backend (`--mist-grid`); without it `load_mist_grid` raises and the
   farm run cannot start;
3. per-cluster photometry inputs — `dist_kpc`, `feh`, `age_gyr`, `a_g` — as a CSV
   (`--params`). The distance is vendored (Baumgardt). **Metallicity is not**
   (Harris 2010 ships in the archive as `data/harris2010_clean.txt`), and neither
   is the CMC age or the extinction; Evans take extinction from mwdust
   (Bovy et al. 2016) and the age from the matched CMC timestep;
4. the GaiaUnlimited DR3 **astrometric-subsample** selection function
   (`P(ast|DR3)`, Castro-Ginard et al. 2023 App. D) as an `sf_callable`. The
   vendored `gaiaunlimited` maps are per-tile and per-G only; the vendored map is
   a documented approximation (`sf_from_tile_map`) and its use is recorded, not
   assumed.

Until 1–4 exist and the total lands in 104–156, Arm C has no validated
detectability transform, and per the brief the correct action is to STOP and
report the discrepancy — not to tune.

---

## 6. Claims table

| # | claim | id | quote | location |
|---|---|---|---|---|
| 1 | Cabrera's per-cluster ejecta file is named `output_N-10_ejections.txt` | github:tomas-cabrera/hvss-bsco:src/scripts/generate_credible_regions.py | `ej_fname="output_N-10_ejections.txt"` | line 82 |
| 2 | The ejecta table is comma-separated and carries X/Y/Z/U/V/W | github:tomas-cabrera/hvss-bsco:src/scripts/generate_credible_regions.py | `usecols=["X", "Y", "Z", "U", "V", "W"]` | lines 144-147 |
| 3 | The CMC `time` column runs 0 to the present at 14000 Myr | github:tomas-cabrera/hvss-bsco:src/scripts/gc_orbit_ejections.py | "ranges from beginning of universe (time=0) to present (time=t_int)" | lines 74-79 |
| 4 | The integration time is 14000 Myr | github:tomas-cabrera/hvss-bsco:src/scripts/gc_orbit_ejections.py | `t_int = 14000.0` | line 79 |
| 5 | NEJECT's header comment is the total-ejected-objects reading | github:tomas-cabrera/hvss-bsco:src/scripts/generate_credible_regions.py | `("NEJECT", ejdf.df.shape[0], "Total number of ejected objects")` | lines 192, 231 |
| 6 | COVERAGE is the fraction inside the PM domain | github:tomas-cabrera/hvss-bsco:src/scripts/generate_credible_regions.py | "Fraction of objects within the histogram domain" | line 235 |
| 7 | The PM histogram is built with pm_ra_cosdec along axis 0 | github:tomas-cabrera/hvss-bsco:src/scripts/generate_credible_regions.py | `np.histogram2d(scej.pm_ra_cosdec.value, scej.pm_dec.value,` | lines 215-219 |
| 8 | The histogram is the primary HDU; the 50/90 masks are extensions | github:tomas-cabrera/hvss-bsco:src/scripts/generate_credible_regions.py | `probs_hdu = fits.PrimaryHDU(probs, header=probs_header)` | lines 248-250 |
| 9 | The release uses the Galactocentric-to-ICRS transform for the masks | github:tomas-cabrera/hvss-bsco:src/scripts/generate_credible_regions.py | `scej = scej.transform_to(ICRS)` | line 160 |
| 10 | The vendored NGC 7099 pm_prob.fits carries NEJECT 73864 | repo:paper/j/pipeline/data/cabrera_templates/NGC_7099/pm_prob.fits | NEJECT = 73864 | HDU 0 header |
| 11 | Its COVERAGE is 0.999188 | repo:paper/j/pipeline/data/cabrera_templates/NGC_7099/pm_prob.fits | COVERAGE = 0.9991876963067259 | HDU 0 header |
| 12 | The shipped primary header carries the PM domain bounds | repo:paper/j/pipeline/data/cabrera_templates/NGC_7099/pm_prob.fits | PMRCDMIN = -30, PMRCDMAX = 30, PMDMIN = -45, PMDMAX = 15 | HDU 0 header |
| 13 | Those bounds equal the pipeline's domain of record | repo:paper/j/pipeline/ej/cabrera.py | `PM_DOMAIN_PAPER = (-30.0, 30.0, -45.0, 15.0)` | line 37 |
| 14 | HDU 0 of the shipped pm_prob.fits sums to COVERAGE | repo:paper/j/pipeline/data/cabrera_templates/NGC_7099/pm_prob.fits | hdu 0 sum = 0.9991876963067259 | measured, all 149 clusters |
| 15 | The CR90 PM mask holds at least 90 per cent of that mass | repo:paper/j/pipeline/data/cabrera_templates | min mass fraction 0.90003 over 149 clusters | `ej/sk.py regions` |
| 16 | Transposed, that mask never reaches half the mass | repo:paper/j/pipeline/data/cabrera_templates | max transposed mass fraction 0.10782, 0 of 149 above 0.5 | `ej/sk.py regions` |
| 17 | Stage 0 pinned S_k = 1.0 | repo:paper/j/pipeline/stage0.py | `info_rows.append(dict(name=r.cluster, S=1.0, B=b))` | line 107 |
| 18 | The committed Stage 0 run reports 0 in-sample Arm C clusters | repo:paper/j/pipeline/out0/stage0_outputs.json | `"n_in_arm_c": 0` | summary block |
| 19 | The committed gate nevertheless reports PROCEED over 149 clusters | repo:paper/j/pipeline/out0/stage0_outputs.json | `"decision": "PROCEED"`, `"n_clusters": 149` | gate_expected block |
| 20 | The committed sum_S2_over_B is 3.31e-06 | repo:paper/j/pipeline/out0/stage0_outputs.json | `"sum_S2_over_B": 3.3074973415551277e-06` | gate_expected block |
| 21 | The frozen magnitude window is 13.0 to 20.7 | repo:paper/j/pipeline/ej/config.py | `G_MAG_MIN, G_MAG_MAX = 13.0, 20.7` | line 22 |
| 22 | Sec. 6.2 fixes S_k as the 500 Myr distribution integrated over R_k | repo:paper/j/EJ-PREREGISTRATION.md | "integrated over the pre-declared whole-lifetime CR90 region R_k" | Sec. 6.2 |
| 23 | Sec. 6.2 requires reproducing about 130 detectable stars within 20 per cent | repo:paper/j/EJ-PREREGISTRATION.md | "must reproduce that number within 20% as a validation" | Sec. 6.2 |
| 24 | Sec. 2.4 defines R_k from the CR90 sky tiles and CR90 PM cells | repo:paper/j/EJ-PREREGISTRATION.md | "proper-motion cells with the CR90 mask = 1" | Sec. 2.4 |
| 25 | Evans' Arm C cross-check is about 130 Gaia-detectable stars | arXiv:2506.14273 | "Only ~130 stars escaped from GCs within the last 500 Myr are Gaia-detectable" | Sec. VI.3 |
| 26 | Evans take extinction from the Bovy et al. combined dust map | arXiv:2506.14273 | "using the combined dust map of Bovy et al. (2016)" | Sec. II.5 |
| 27 | Evans use BRUTUS over MIST models for the magnitudes | arXiv:2506.14273 | "the Python package BRUTUS, which uses Bayesian inference to generate photometry" | Sec. II.5 |
| 28 | Evans assign each escaped star its parent cluster's metallicity | arXiv:2506.14273 | "we assume all escaped stars share the metallicity of their parent GC" | Sec. II.5 |
| 29 | Evans' detectability is probabilistic, not a hard magnitude cut | arXiv:2506.14273 | "P(ast) = P(ast|DR3) . P(DR3)" | Sec. II.5 |
| 30 | Evans remove stars within 1.5 tidal radii of any GC | arXiv:2506.14273 | "remove all stars which lie within 1.5 x the" | Sec. II.5 |
| 31 | 149 mwgcs directories each carry exactly the three expected files | repo:paper/j/pipeline/out/cabrera_listing.csv | 149 rows matching `data/mwgcs/<NAME>/output_N-10_ejections.txt` | D13 listing, 750 files |
| 32 | The stage0 cluster-list hash for the recompute input set | repo:paper/j/pipeline/out0/stage0_outputs.json | cluster_list_sha256 27bb4342… (committed), recompute list c1c91356… | summary block |
| 33 | The committed baseline floor tally is 0 above / 130 below / 40 missing | repo:paper/j/pipeline/out0/cluster_in_out.json | `{"below": 130, "missing": 40}` over 170 records | `clusters` list |
| 34 | The seal file records the hash of its own tile payload, not of itself | repo:paper/j/pipeline/ej/guard.py | `payload["sha256"] = hashlib.sha256(canonical(payload["signal_tiles"])...)` | `to_sealed_file`, line 58 |
| 35 | The seal's self-recorded payload hash is 53dd9947… | repo:paper/j/pipeline/out0/signal_tiles.sealed.json | `"sha256": "53dd9947…"`; matches `sha256(canonical(signal_tiles))` | recomputed and verified |
| 36 | The seal file's own sha256 is 2ed82312… | repo:paper/j/pipeline/out0/signal_tiles.sealed.json | 2ed82312e0066031b9594f1ead975fe93563734f4086047a14f2a00c26ce25fd | measured |
| 37 | The S_k table carries an explicit per-row provenance column | repo:paper/j/pipeline/ej/sk.py | `s_k_provenance` in `SK_TABLE_COLUMNS`, values `cabrera-archive` / `dryrun-synthetic-ejecta` / `synthetic-fill` | line ~830 |
| 38 | The dry-run table holds 98 dry-run rows and 21 exact zeroes | repo:ej/sk.py dryrun output | total 13403 over 98 clusters, 21 with `S_k = 0`, 78 with a defined containment ratio | `sk_table.dryrun.csv` |
| 39 | All 57 above-floor clusters are dry-run rows, none are filled | repo:stage0.py recompute-sk output | `above` provenance tally `{dryrun-synthetic-ejecta: 57}`; 32 fill rows max out at `S_k²/B_k = 2.39e-06` vs F_I = 1e-4 | `sk_recompute.json` + `cluster_in_out.json` |
| 40 | The recompute runs at the pre-registered 10^5 experiments | repo:stage0.py recompute-sk output | `"n_mc": 100000` in both gate blocks | `sk_recompute.json` |

---

## 7. Per-cluster S_k table (DRY RUN — synthetic ejecta, real masks)

**Not science.** Produced by `python ej/sk.py dryrun --out <dir> --n-clusters 149`
on the seed recorded in `dryrun_summary.json`; the 98 rows below are the clusters
that have both a Baumgardt distance and a VB21 row, so they can be anchored. The
real table is written by the farm run to `paper/j/pipeline/out0/sk_table.csv`
(the path is a parameter, `--sk-table`).

Reading the columns: `n_recent` is the ejecta count inside the 500 Myr window,
`n_det` the Gaia-detectable subset of it, `containment` the Sec. 6.2 ratio,
`sky_tiles` / `pm_cells` the size of R_k, `snap_win` how many of the 41 archive
snapshots fall in the window, and the last two the two NEJECT readings Sec. 6.2
asks for. A dash means the quantity is undefined for that row: 21 rows have
`S_k = 0` (no detectable ejecton inside R_k) and 20 of those have an empty
500 Myr detectable set, so `containment` and the product-region columns have no
denominator. Every row in this table carries
`s_k_provenance = dryrun-synthetic-ejecta`; nothing here is measured from the
Cabrera archive.

| cluster | S_k | n_recent | n_det | containment | sky_tiles | pm_cells | snap_win | NEJECT | NEJECT_in_dom |
|---|---|---|---|---|---|---|---|---|---|
| AM_4 | 0 | 985 | 0 | — | 416 | 5 | 2 | 10,268 | 10,268 |
| Arp_2 | 0 | 973 | 0 | — | 464 | 7 | 2 | 19,081 | 19,080 |
| E_3 | 57 | 958 | 437 | 0.1643 | 1,208 | 95 | 2 | 11,967 | 11,943 |
| Eridanus | 0 | 1,030 | 0 | — | 332 | 3 | 2 | 11,373 | 11,373 |
| IC_1257 | 0 | 948 | 0 | — | 1,296 | 100 | 2 | 15,041 | 15,011 |
| IC_4499 | 47 | 1,027 | 60 | 0.9792 | 1,540 | 27 | 2 | 19,081 | 19,078 |
| Liller_1 | 46 | 926 | 444 | 0.1278 | 4 | 26 | 2 | 1,824 | 1,824 |
| NGC_1261 | 122 | 937 | 125 | 1 | 1,868 | 92 | 2 | 12,668 | 12,661 |
| NGC_1851 | 143 | 990 | 279 | 0.6272 | 2,064 | 99 | 2 | 16,528 | 16,512 |
| NGC_2298 | 23 | 948 | 363 | 0.07718 | 1,564 | 144 | 2 | 18,439 | 18,421 |
| NGC_2419 | 0 | 961 | 0 | — | 1,308 | 4 | 2 | 22,056 | 22,056 |
| NGC_2808 | 297 | 954 | 341 | 1 | 1,708 | 137 | 2 | 16,087 | 16,020 |
| NGC_288 | 154 | 1,014 | 441 | 0.4278 | 1,096 | 132 | 2 | 11,819 | 11,808 |
| NGC_3201 | 27 | 974 | 640 | 0.05163 | 1,620 | 31 | 2 | 24,578 | 24,563 |
| NGC_362 | 225 | 977 | 410 | 0.6737 | 1,284 | 161 | 2 | 13,501 | 13,488 |
| NGC_4147 | 70 | 983 | 72 | 1 | 1,796 | 66 | 2 | 19,411 | 19,394 |
| NGC_4372 | 129 | 952 | 552 | 0.2905 | 320 | 225 | 2 | 21,064 | 20,952 |
| NGC_4833 | 205 | 932 | 489 | 0.51 | 336 | 176 | 2 | 22,138 | 21,971 |
| NGC_5053 | 0 | 984 | 91 | 0 | 884 | 31 | 2 | 19,081 | 19,080 |
| NGC_5286 | 290 | 965 | 312 | 1 | 1,572 | 159 | 2 | 19,062 | 19,029 |
| NGC_5466 | 18 | 1,015 | 146 | 0.15 | 1,584 | 14 | 2 | 19,081 | 19,065 |
| NGC_5634 | 0 | 930 | 0 | — | 1,784 | 85 | 2 | 17,949 | 17,930 |
| NGC_5694 | 0 | 930 | 0 | — | 1,932 | 10 | 2 | 17,200 | 17,195 |
| NGC_5824 | 0 | 1,007 | 0 | — | 1,044 | 11 | 2 | 16,576 | 16,576 |
| NGC_5897 | 243 | 926 | 248 | 1 | 836 | 172 | 2 | 21,064 | 21,027 |
| NGC_5927 | 342 | 987 | 462 | 0.9024 | 204 | 175 | 2 | 4,005 | 3,988 |
| NGC_5946 | 250 | 971 | 367 | 0.8251 | 200 | 132 | 2 | 10,754 | 10,752 |
| NGC_5986 | 306 | 941 | 326 | 1 | 252 | 139 | 2 | 23,186 | 23,185 |
| NGC_6101 | 78 | 1,005 | 169 | 0.5652 | 1,180 | 22 | 2 | 21,064 | 21,064 |
| NGC_6139 | 280 | 982 | 368 | 0.9302 | 132 | 117 | 2 | 14,692 | 14,692 |
| NGC_6144 | 273 | 962 | 431 | 0.7822 | 176 | 89 | 2 | 22,032 | 22,030 |
| NGC_6229 | 0 | 971 | 0 | — | 2,100 | 54 | 2 | 14,002 | 13,994 |
| NGC_6235 | 312 | 974 | 320 | 1 | 976 | 223 | 2 | 13,447 | 13,408 |
| NGC_6256 | 133 | 961 | 486 | 0.3359 | 48 | 76 | 2 | 26,349 | 26,347 |
| NGC_6284 | 185 | 986 | 195 | 1 | 452 | 148 | 2 | 12,500 | 12,499 |
| NGC_6287 | 328 | 969 | 428 | 0.9239 | 400 | 154 | 2 | 15,015 | 15,013 |
| NGC_6293 | 257 | 991 | 405 | 0.7718 | 104 | 93 | 2 | 15,015 | 15,015 |
| NGC_6304 | 135 | 1,018 | 566 | 0.2941 | 60 | 83 | 2 | 1,655 | 1,655 |
| NGC_6316 | 284 | 999 | 338 | 1 | 164 | 116 | 2 | 12,207 | 12,202 |
| NGC_6325 | 94 | 936 | 454 | 0.2554 | 44 | 63 | 2 | 16,870 | 16,870 |
| NGC_6342 | 193 | 939 | 398 | 0.5902 | 48 | 79 | 2 | 16,870 | 16,870 |
| NGC_6352 | 133 | 951 | 538 | 0.3043 | 80 | 112 | 2 | 16,392 | 16,391 |
| NGC_6355 | 236 | 957 | 428 | 0.6743 | 84 | 93 | 2 | 13,315 | 13,315 |
| NGC_6356 | 141 | 996 | 144 | 1 | 976 | 283 | 2 | 4,026 | 4,000 |
| NGC_6362 | 132 | 997 | 477 | 0.3376 | 248 | 148 | 2 | 11,819 | 11,819 |
| NGC_6366 | 95 | 1,009 | 726 | 0.1624 | 200 | 162 | 2 | 11,763 | 11,763 |
| NGC_6380 | 230 | 993 | 399 | 0.7034 | 40 | 68 | 2 | 13,447 | 13,446 |
| NGC_6388 | 251 | 946 | 325 | 0.9401 | 116 | 78 | 2 | 12,971 | 12,971 |
| NGC_6397 | 143 | 1,019 | 815 | 0.2306 | 400 | 201 | 2 | 30,634 | 30,607 |
| NGC_6401 | 144 | 964 | 445 | 0.3934 | 64 | 88 | 2 | 13,006 | 13,006 |
| NGC_6426 | 11 | 933 | 11 | 1 | 1,396 | 154 | 2 | 19,081 | 19,007 |
| NGC_6440 | 143 | 1,019 | 450 | 0.3929 | 28 | 57 | 2 | 4,668 | 4,668 |
| NGC_6441 | 245 | 952 | 259 | 1 | 184 | 138 | 2 | 4,668 | 4,666 |
| NGC_6453 | 251 | 937 | 329 | 0.9296 | 84 | 93 | 2 | 23,481 | 23,481 |
| NGC_6496 | 335 | 957 | 398 | 1 | 340 | 170 | 2 | 4,005 | 4,004 |
| NGC_6517 | 281 | 959 | 415 | 0.8169 | 72 | 93 | 2 | 11,536 | 11,536 |
| NGC_6522 | 122 | 981 | 490 | 0.3081 | 28 | 66 | 2 | 13,006 | 13,006 |
| NGC_6528 | 227 | 946 | 474 | 0.5835 | 32 | 63 | 2 | 3,630 | 3,630 |
| NGC_6535 | 192 | 968 | 546 | 0.4305 | 116 | 87 | 2 | 23,466 | 23,466 |
| NGC_6539 | 269 | 981 | 448 | 0.729 | 148 | 122 | 2 | 13,304 | 13,304 |
| NGC_6540 | 87 | 987 | 559 | 0.1912 | 32 | 60 | 2 | 20,376 | 20,375 |
| NGC_6541 | 317 | 1,004 | 501 | 0.7713 | 196 | 137 | 2 | 14,971 | 14,969 |
| NGC_6544 | 60 | 959 | 767 | 0.09917 | 128 | 118 | 2 | 12,265 | 12,264 |
| NGC_6553 | 75 | 1,020 | 622 | 0.1479 | 60 | 83 | 2 | 3,306 | 3,306 |
| NGC_6558 | 216 | 984 | 493 | 0.5333 | 40 | 75 | 2 | 17,127 | 17,127 |
| NGC_6569 | 280 | 953 | 345 | 0.979 | 80 | 102 | 2 | 13,362 | 13,361 |
| NGC_6584 | 163 | 954 | 237 | 0.8274 | 1,972 | 112 | 2 | 13,770 | 13,757 |
| NGC_6624 | 135 | 983 | 452 | 0.3699 | 24 | 53 | 2 | 1,943 | 1,943 |
| NGC_6638 | 272 | 992 | 375 | 0.8774 | 52 | 83 | 2 | 12,302 | 12,302 |
| NGC_6642 | 125 | 996 | 443 | 0.3463 | 36 | 72 | 2 | 17,127 | 17,127 |
| NGC_6652 | 291 | 1,003 | 390 | 0.9065 | 92 | 92 | 2 | 16,870 | 16,870 |
| NGC_6712 | 205 | 1,004 | 508 | 0.4964 | 188 | 129 | 2 | 15,980 | 15,979 |
| NGC_6717 | 133 | 977 | 480 | 0.3428 | 52 | 87 | 2 | 19,585 | 19,585 |
| NGC_6723 | 222 | 997 | 459 | 0.5952 | 156 | 100 | 2 | 12,511 | 12,511 |
| NGC_6749 | 94 | 987 | 485 | 0.2368 | 56 | 79 | 2 | 21,021 | 21,018 |
| NGC_6752 | 165 | 998 | 674 | 0.3011 | 320 | 204 | 2 | 66,543 | 66,481 |
| NGC_6760 | 237 | 936 | 416 | 0.691 | 140 | 128 | 2 | 3,559 | 3,558 |
| NGC_6934 | 99 | 974 | 142 | 0.8319 | 1,420 | 36 | 2 | 12,091 | 12,076 |
| NGC_7006 | 0 | 1,003 | 0 | — | 1,736 | 15 | 2 | 19,102 | 19,099 |
| NGC_7492 | 0 | 984 | 0 | — | 1,664 | 68 | 2 | 19,081 | 19,078 |
| Pal_1 | 90 | 963 | 321 | 0.3462 | 804 | 27 | 2 | 10,038 | 10,037 |
| Pal_10 | 34 | 937 | 384 | 0.109 | 360 | 86 | 2 | 928 | 907 |
| Pal_11 | 174 | 968 | 205 | 1 | 520 | 140 | 2 | 928 | 920 |
| Pal_12 | 2 | 990 | 71 | 0.03333 | 332 | 12 | 2 | 11,373 | 11,373 |
| Pal_13 | 0 | 977 | 0 | — | 1,568 | 9 | 2 | 19,044 | 19,040 |
| Pal_14 | 0 | 1,050 | 0 | — | 1,708 | 4 | 2 | 15,144 | 15,139 |
| Pal_15 | 0 | 997 | 0 | — | 2,272 | 21 | 2 | 19,081 | 19,069 |
| Pal_2 | 0 | 1,013 | 0 | — | 1,444 | 15 | 2 | 13,793 | 13,773 |
| Pal_3 | 0 | 993 | 0 | — | 356 | 2 | 2 | 19,081 | 19,081 |
| Pal_4 | 0 | 981 | 0 | — | 816 | 3 | 2 | 11,373 | 11,373 |
| Pal_5 | 0 | 1,027 | 0 | — | 860 | 37 | 2 | 11,373 | 11,373 |
| Pal_6 | 166 | 1,020 | 528 | 0.3852 | 52 | 85 | 2 | 15,980 | 15,980 |
| Pal_8 | 268 | 968 | 300 | 1 | 116 | 113 | 2 | 4,005 | 4,005 |
| Pyxis | 0 | 925 | 0 | — | 424 | 3 | 2 | 11,373 | 11,373 |
| Rup_106 | 7 | 964 | 17 | 0.4667 | 1,688 | 19 | 2 | 19,081 | 19,070 |
| Ton_2 | 184 | 976 | 508 | 0.4434 | 108 | 114 | 2 | 16,090 | 16,090 |
| UKS_1 | 175 | 997 | 176 | 1 | 244 | 170 | 2 | 13,770 | 13,596 |
| Whiting_1 | 0 | 1,029 | 0 | — | 416 | 6 | 2 | 10,088 | 10,088 |

---

## 8. Reproducing this

```
cd paper/j/pipeline
python ej/sk.py regions  --out ../.sk-check
python ej/sk.py dryrun   --out ../.sk-check --n-clusters 149
python ej/sk.py synth-table --out ../.sk-check --params ../.sk-check/sk_table.dryrun.csv \
       --sk-table ../.sk-check/sk_table.full.csv
python stage0.py recompute-sk --out0 out0 --out ../.sk-check/recomp \
       --sk-table ../.sk-check/sk_table.full.csv
cd ../tests && python -m pytest -q
```

No network access is used anywhere on this path (there is a test that enforces
it). No Gaia query. No M15 DM value was read. No GPU. Nothing sealed or frozen
was modified: the recompute asserts the `signal_tiles.sealed.json` sha256 and the
`c_k` vector are byte-identical before and after, and a test asserts the whole
`out0` directory is unchanged.

`recompute-sk` defaults to the pre-registered 10^5 experiments; the run above
takes about 4.5 minutes on the Omen (single-threaded numpy), so it is a
background job rather than an interactive one. `--gate-n-mc 4000` gives the same
verdict in seconds if only the plumbing is being checked. The dry run is
deterministic — `seed = config.SEED_STAGE0` — so re-running it reproduces
`total_S_k = 13403` exactly, which is what makes the SK-7 before/after
comparison meaningful.
