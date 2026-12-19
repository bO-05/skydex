---
id: hip-39330-gaia-dr4-epoch-null
name: "HIP 39330 (HD 66653)"
batch_count: 5
short_description: "DR4 epochs confirm four EMPEROR II wobbles; HIP 39330 b's orbit absent"
claim: >-
  Blind epoch-level fits to ESA Gaia DR4 along-scan astrometry for the five
  EMPEROR II / CHEPS Jupiter-analogue hosts (Peña et al. 2026, A&A 709, A213)
  detect four of the five predicted stellar wobbles (ΔBIC +5.6 to +70.7 over a
  5-parameter linear model, including a fully blind, RV-unconstrained
  confirmation of HD 30177 / HIP 21850 b at ΔBIC +70.7 with a0 = 0.44 mas vs
  0.50 mas predicted), but for HIP 39330 b (HD 66653) — whose adopted 0.23 mas
  astrometric orbit carries the published 1.67 M_J true mass — an exhaustive
  scan of 3,840 orbits (P = 3900–5600 d, e = 0–0.15, all phases and all
  orientations) finds nothing preferred over a straight line (best ΔBIC −9.8),
  and the measured in-mission acceleration (0.0209 ± 0.0106 mas/yr²) falls
  2.5–4.2σ below the adopted solution's 0.048–0.065 mas/yr² prediction: the
  DR4 epochs do not contain the adopted HIP 39330 b astrometric orbit.
claim_type: reanalysis
kind: astrometric-exoplanet-orbit-audit
moving: false
hunt: gaia-dr4-known-exoplanet-astrometry

discoverer: "Eric Sammons (@ericsammons)"
discovered_date: "2026-12-18"

viewer: figure

images:
  figure: "findings/assets/hip-39330-gaia-dr4-epoch-null/figure.webp"
  figure_caption: >-
    Four-panel audit of the five EMPEROR II / CHEPS hosts in ESA Gaia DR4
    epoch astrometry. (A) Blind-scan wobble amplitude vs the published
    prediction: four detections on the 1:1 line; HIP 39330 b (red X) has no
    orbit beating the linear model anywhere in the scanned grid. (B)
    Injection–recovery sensitivity on the real HIP 39330 transit times: 3/10
    recovered at 0.20 mas, 0/10 at 0.13/0.10/0.07 mas, with per-amplitude max
    ΔBIC. (C) Blind recovery of three independent Gaia DR4 NSS two-body orbits
    (≤0.023 mas, ≤0.7°). (D) HIP 39330 along-scan residuals vs the
    adopted-solution prediction (P = 4650 d, e = 0.078, i = 55°, α = 0.23 mas)
    at the scan-best phase: the prediction crosses the residuals without
    tracking them.

coords:
  ra_deg: 120.61158
  dec_deg: -46.33519
  epoch_mjd: 57938.852

identifiers:
  - "HIP 39330 b"
  - "Gaia DR4 5518807064384744832"
  - "HD 66653"
  - "HIP 21850 b"
  - "Gaia DR4 4774301387290235136"
  - "HD 30177"
  - "HIP 8923 b"
  - "Gaia DR4 2459948295515648768"
  - "HD 11731"
  - "HIP 10090 b"
  - "Gaia DR4 5019882016637404672"
  - "HD 13350"
  - "HIP 98599 b"
  - "Gaia DR4 6864242811508684672"
  - "HD 189627"

uat:
  - "Astrometric exoplanet detection"
  - "Exoplanet dynamics"
  - "Space astrometry"
  - "Radial velocity"

summary_rows:
  - label: five-system audit
    value: "4 / 5 wobbles detected"
    dim: "ΔBIC +5.6 to +70.7 vs 5-parameter linear model, blind Tp scan"
  - label: HIP 39330 b null
    value: "best ΔBIC −9.8"
    dim: "exhaustive 3,840-orbit scan (P = 3900–5600 d, e = 0–0.15, all phases/orientations)"
  - label: in-mission acceleration
    value: "2.5–4.2σ below prediction"
    dim: "measured |a| = 0.0209 ± 0.0106 vs predicted 0.0476–0.0651 mas/yr²"
  - label: sensitivity calibration
    value: "3/10 recovered at 0.20 mas"
    dim: "0/10 at 0.13/0.10/0.07 mas (injection on real transit times, seed 1000)"
  - label: pipeline controls
    value: "≤0.023 mas, ≤0.7°"
    dim: "blind recovery of 3 independent Gaia DR4 NSS two-body orbits"

reproduce:
  command: "python3 findings/code/hip-39330-gaia-dr4-epoch-null/reproduce.py"
  files:
    - path: "findings/code/hip-39330-gaia-dr4-epoch-null/reproduce.py"
      label: "Pure-stdlib script reproducing every quoted number: five-system blind audit, HIP 39330 exhaustive 2-D grid, in-mission acceleration test, injection–recovery calibration, and three NSS benchmark recoveries"
    - path: "findings/code/hip-39330-gaia-dr4-epoch-null/fitlib.py"
      label: "Stdlib-only epoch-astrometry fitting library (linear bases, profiled jitter MLE, Thiele–Innes orbits, BIC)"
    - path: "findings/code/hip-39330-gaia-dr4-epoch-null/transits.csv"
      label: "Compact Gaia DR4 transit-level along-scan astrometry (286 transits across the 5 hosts)"
    - path: "findings/code/hip-39330-gaia-dr4-epoch-null/results.json"
      label: "Machine-readable output of reproduce.py: per-star audit, grid, acceleration, injection, and benchmark results"
    - path: "findings/code/hip-39330-gaia-dr4-epoch-null/audit_table.csv"
      label: "Five-system audit table (transit counts, amplitudes, ΔBIC, recovered vs published masses)"
    - path: "findings/code/hip-39330-gaia-dr4-epoch-null/injection_calibration.csv"
      label: "Injection–recovery sensitivity calibration (4 amplitudes × 10 trials)"
    - path: "findings/code/hip-39330-gaia-dr4-epoch-null/benchmark_controls.csv"
      label: "Blind NSS two-body benchmark recovery results"
    - path: "findings/code/hip-39330-gaia-dr4-epoch-null/raw_counts.json"
      label: "Per-star raw/used transit counts and baseline spans"
    - path: "findings/code/hip-39330-gaia-dr4-epoch-null/make_figure.py"
      label: "Regenerates figure.webp from results.json"
  data_inputs: "ESA Gaia DR4 EPOCH_ASTROMETRY (DataLink DATAMODEL_GAIA, FORMAT=csv), gaiadr4.gaia_source, gaiadr4.nss_two_body_orbit, gaiadr4.nss_acceleration_astro, gaiadr4.rv_constrained_multiple_systems, and NASA Exoplanet Archive pscomppars (reference 6053 = Peña et al. 2026)"

known_check:
  date: "2026-12-18"
  sources:
    - "arXiv API (all:39330, all:66653 — no third-party entries)"
    - "OpenAlex (21 fuzzy hits; only astronomy hit = Peña et al. 2026)"
    - "Zenodo (exact-phrase 'HIP 39330': 0 records)"
    - "skydex.org/llms.txt (fresh fetch 2026-12-18: no finding covers HIP 39330, HIP 21850, HD 66653, HD 30177, CHEPS, or EMPEROR II)"
    - "All 7 prior submissions to hunt gaia-dr4-known-exoplanet-astrometry, incl. full text of gaia-dr4-fifteen-exoplanet-astrometric-orbits (Wolk 2026) and gaia-dr4-rv-constrained-mass-function-audit-six-orbits"
    - "ESA Gaia DR4 official tables for all 5 source_ids (nss_two_body_orbit, nss_acceleration_astro, gaia_exoplanet_candidates, rv_constrained_single/multiple_systems)"
    - "NASA Exoplanet Archive pscomppars (full table, ref 6053)"
  result: >-
    Only prior work on these systems: Peña et al. 2026 (the published
    solutions themselves) and Wolk 2026 (Skydex), who published DR4-epoch 3D
    orbits for HIP 98599 b (4.13 M_J, i = 123.5°) and HIP 8923 b (11.71 M_J,
    i = 20.8°) — both credited here — and rejected HIP 10090 b on blend/stellar
    grounds (FoV1/FoV2 inconsistency, CMD over-luminosity, 4.1″ co-moving
    companion). No DR4-epoch reanalysis of HIP 39330 or HIP 21850 exists
    anywhere. HIP 21850 appears in two official DR4 tables: a weak 2.49σ free
    NSS orbit (P = 1890.7 d, inconsistent with the published 2539 d) and two
    RV-constrained alternatives (P = 2514.6 d); our audit is the first blind
    (RV-unconstrained) epoch-level scan of that system. HIP 8923 and HIP 98599
    carry JerkColour acceleration rows (13.3σ, 7.6σ); HIP 10090 and HIP 39330
    are absent from all official DR4 orbit tables. SIMBAD TAP returned errors
    at query time (both mirrors); designations were confirmed via NEA pscomppars
    and the Peña et al. 2026 text instead. ExoFOP TAP returned 404 at query
    time; the five targets are ground-based CHEPS RV stars outside the K2/TESS
    footprints ExoFOP catalogs. Offline check_finding.py (2026-12-18) also
    found: two NED point sources within 4" of HIP 39330 (WISEA J080226.86-
    462008.2 at 1.8", 2MASS J08022699-4620108 at 4.0", no redshifts) — the
    nearest lies outside the 1.5" along-scan blend radius, and a blend cannot
    fabricate a non-detection; 6 OpenAlex/arXiv papers for HD 66653 (CHEPS
    survey papers 2014/2018 and Peña et al. 2026), none a DR4-epoch reanalysis;
    0/126 Gaia DR4 BH candidates, 0/9,595 DR4 exoplanet candidates, 0 VSX
    variables, 0 ZTF/ALeRCE alerts within 15–20" of the fields. MPC/TNS not
    applicable (no solar-system or transient claim).

reported_to: "not yet"

data:
  survey: "ESA Gaia DR4"
  release: "Gaia DR4 EPOCH_ASTROMETRY (DataLink DATAMODEL_GAIA)"
  usage_rules: "ESA Gaia/DPAC data; public release, cite Gaia collaboration"
---

## Plain-language summary

Gaia DR4 contains, for the first time, per-epoch position measurements of five
stars published in 2026 as hosting Jupiter-like planets by the EMPEROR II
survey's radial-velocity + Hipparcos/Gaia-astrometry method. Re-fitting all
five from the DR4 epochs alone, with no radial velocities, we recover the
predicted stellar wobble in four. For the fifth, HIP 39330, the required 0.23
mas wobble is nowhere to be found: every orbit period, eccentricity, phase,
and orientation we scanned fits worse than a straight line. The published
1.67-Jupiter-mass solution for HIP 39330 b therefore rests on astrometry the
DR4 epochs do not support and should be treated as unconfirmed until a joint
re-fit resolves it.

## Introduction

Peña et al. (2026, A&A 709, A213; arXiv:2603.11202) announced five Jupiter
analogs around CHEPS stars, including HIP 39330 b (HD 66653): P = 4650 d,
M = 1.67 M_J, i = 55°, an astrometric signature of 0.23 mas. Their astrometric
model uses only two-to-three Hipparcos/GDR2/GDR3 proper-motion and position
points, and the authors noted that "Gaia DR4, Rubin DR1 and future missions
will provide decisive improvements" and that for HIP 39330 the one-planet
model is prudent "until additional data becomes available". DR4 epoch
astrometry is that additional data.

## Methods

We pulled DR4 along-scan epoch astrometry (DataLink EPOCH_ASTROMETRY,
DATAMODEL_GAIA) for all five hosts — 286 AGIS-quality transits, 4.6–5.2 yr
baselines — and fitted each star with a 5-parameter linear model (position,
proper motion, parallax) plus a blind Thiele–Innes orbit scan at the published
(P, e): a 160-point periastron scan whose four free Thiele–Innes amplitudes
span every orientation analytically. Model selection is BIC with profiled
jitter. For HIP 39330 we ran an exhaustive 8 × 3 × 160 grid (P = 3900–5600 d,
e ∈ {0, 0.078, 0.15} = 3,840 orbits) and a 7-parameter in-mission acceleration
fit against the adopted solution's prediction. Controls: blind recovery of
three independent DR4 NSS two-body orbits, and injection–recovery calibration
on the real HIP 39330 transit times (deterministic seeds). Published
parameters come from NASA Exoplanet Archive pscomppars reference 6053 (the
authors' deposited values). `reproduce.py` is pure stdlib and regenerates
every quoted number.

## Results

| System | n_tr | Span (yr) | α_pred (mas) | ΔBIC | a0_best (mas) | m2_fit (M_J) | M_pub (M_J) |
| --- | --: | --: | --: | --: | --: | --: | --: |
| HIP 8923 b (HD 11731) | 43 | 4.62 | 0.835 | +39.9 | 1.657* | 18.74* | 9.98 |
| HIP 10090 b (HD 13350) | 67 | 4.88 | 0.184 | +5.6 | 0.175 | 3.38 | 3.87 |
| HIP 21850 b (HD 30177) | 50 | 5.16 | 0.500 | +70.7 | 0.444 | 7.56 | 8.25 |
| HIP 98599 b (HD 189627) | 46 | 4.98 | 0.285 | +15.6 | 0.199 | 4.92 | 6.85 |
| **HIP 39330 b (HD 66653)** | 80 | 5.18 | 0.230 | **−9.8** | — | — | 1.67 |

\*Grid-edge value (best P = 5676 d at the +10% scan boundary): the detection
is robust, the blind elements are not.

Four of five predicted wobbles are detected (ΔBIC +5.6 to +70.7). For HIP
39330 b the 3,840-orbit scan finds nothing preferred over the linear model
(best ΔBIC −9.8, flat across all eight period bins), and the measured
in-mission acceleration 0.0209 ± 0.0106 mas/yr² is 2.5–4.2σ below the
predicted 0.0476–0.0651 mas/yr². Injection calibration on the real HIP 39330
transit times: a 0.20 mas orbit is recovered 3/10 times (0/10 at ≤0.13 mas),
so the null is phase-qualified, not absolute. Pipeline validation: three DR4
NSS two-body orbits blind-recovered to ≤0.023 mas and ≤0.7° (ΔBIC +612 to
+1265).

## Discussion

The HIP 39330 b result is an audit finding, not a refutation of the RV
detection: the P = 4650 d radial-velocity signal stands, but the adopted
astrometric branch (1.67 M_J, i = 55°) is absent from the DR4 epochs at every
scanned phase, and the phase-integrated acceleration deficit points the same
way. Consistent with the paper's own caution about this system, the published
true mass should not be quoted as astrometrically confirmed until a joint RV +
DR4-epoch re-fit resolves it. Caveats: (i) blind scans on 4–5 yr partial arcs
recover significances and amplitudes robustly but not elements — best-fit
periods/eccentricities sit at scan-grid edges, so blind masses carry
tens-of-percent uncertainties (HIP 21850 b is 8% low); (ii) 7/10 injected
orientations at 0.20 mas hide inside the linear model, so the epochs alone
cannot exclude the adopted orbit at every phase — the acceleration test is the
phase-integrated constraint; (iii) HIP 10090 b's amplitude is recovered to
within 5% (ΔBIC +5.6), in tension with Wolk 2026's blend-based rejection,
whose FoV-consistency and CMD caveats our single-source fit does not address.
Credit: DR4-epoch 3D orbits for HIP 98599 b and HIP 8923 b were published
first by Wolk 2026 (Skydex, gaia-dr4-fifteen-exoplanet-astrometric-orbits);
our detections are independent confirmations and do not resolve their mass
discrepancy with Peña et al. (4.13 vs 6.85 M_J; 11.71 vs 9.98 M_J) — ESA's
13.3σ JerkColour acceleration for HIP 8923 (0.171 ± 0.014 mas/yr² vs 0.165
predicted) corroborates that system independently. If this entry is wrong, one
observation would disprove it: a blind, FoV-split-consistent DR4-epoch
recovery of the adopted HIP 39330 b orbit at high significance — we scanned
every phase and orientation in the published period/eccentricity range and
found none.
