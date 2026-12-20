---
id: galah-dr4-gaia-dr4-multipotential-cluster-hvs-null
name: "Multi-Potential GALAH DR4 x Gaia DR4 Cluster & Sgr A* Ejection Benchmark, Symmetric +t Null & flag_red HVS Audit"
batch_count: null
short_description: "GALAH DR4 × Gaia DR4 multi-potential cluster/Sgr A* null: 1:1 +t chance background & 7/7 flag_red false HVS"
claim: "Across 19,457 clean high-velocity GALAH DR4 stars (from 917,588 total; 490,052 with flag_red = 0) traced across 165 Milky Way globular clusters (-150 vs +150 Myr), 1,168 Hunt & Reffert (2024) open clusters (14,934 stars, -25 vs +25 Myr), Sgr A*, and the LMC in three gravitational potentials (P1 static MW, P2 time-dependent MW+1.4e11 M_sun LMC+reflex, P3 rotating bar Omega_b = 40 km/s/kpc), past (-t) and future (+t) chance crossings are statistically indistinguishable in every kinematic and chemical regime (GC P1 d<30 pc & |dFeH|<=0.15: 25 past vs 26 future, p=0.61; P1+P2+P3: 2 past vs 4 future, p=0.89, FC 95% UL < 3.10 stars; OC d<5 pc: 98 vs 109; Sgr A* r<0.5 kpc: 25 vs 23). Including the rotating bar shifts static-potential GC closest approaches by median 421 pc (96.8% collapse). All 7/7 apparent 686-1,184 km/s unbound GALAH DR4 stars passing flag_sp = 0 carry flag_red >= 28672 (confirmed by Gaia DR4 5699283308152583296: GALAH -950.5 vs Gaia DR4 +82.3 km/s), leaving 0/490,052 clean unbound stars (FC 95% UL < 3.08, fraction < 6.3e-6)."
claim_type: null-result
status: candidate
kind: hypervelocity-star-origin-null
hunt: galactic-centre-cluster-hvs
moving: false
known_host: false
discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-18"
uat:
  - "Hypervelocity stars"
  - "Globular star clusters"
  - "Open star clusters"
  - "Galactic bar"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  figure: "findings/assets/galah-dr4-gaia-dr4-multipotential-cluster-hvs-null/figure.webp"
  figure_caption: "Four-panel multi-potential GALAH DR4 x Gaia DR4 benchmark: (A) symmetric -t past vs +t future crossing counts across GC, OC, Sgr A*, and unbound cuts; (B) held-out |Delta[Fe/H]| CDF for blind geometric GC crossings (d < 30 pc, |t| <= 50 Myr); (C) GALAH-horizon synthetic injection completeness and rotating-bar (P3) collapse; (D) GALAH DR4 rv_comp_1 vs live Gaia DR4 radial_velocity exposing the 7/7 flag_red >= 28672 false-HVS systematic."
coords:
  ra_deg: 266.41683
  dec_deg: -29.00781
  epoch_mjd: null
identifiers:
  - "GALAH DR4"
  - "Gaia DR4 5699283308152583296"
  - "Gaia DR4 5413048408161298432"
  - "Gaia DR4 3606691747365455616"
summary_rows:
  - label: "unbound clean GALAH DR4"
    value: "0 / 490,052 (flag_red = 0)"
    dim: "7/7 apparent 686-1,184 km/s hits have flag_red >= 28672; FC 95% UL < 3.08"
  - label: "GC -t vs +t (ALL3 + FeH)"
    value: "2 past vs 4 future (p = 0.89)"
    dim: "P1 < 30 pc collapses 96.8% in rotating bar P3 (med |Delta d| = 421 pc)"
  - label: "OC -t vs +t (1,168 OCs)"
    value: "98 past vs 109 future (d < 5 pc)"
    dim: "Ultra-tight d < 2 pc, |t| < 5 Myr, v >= 80: 3 past vs 4 future"
  - label: "held-out GC |Delta[Fe/H]|"
    value: "0.696 past vs 0.562 future dex"
    dim: "d < 30 pc, |t| <= 50 Myr; zero held-out chemical excess"
reproduce:
  command: "python3 findings/code/galah-dr4-gaia-dr4-multipotential-cluster-hvs-null/reproduce.py"
  files:
    - path: "findings/code/galah-dr4-gaia-dr4-multipotential-cluster-hvs-null/reproduce.py"
      label: "Pure-stdlib offline verifier checking all -t/+t p-values, Feldman-Cousins 95% CL bounds, P1/P2/P3 shifts, and flag_red audit"
    - path: "findings/code/galah-dr4-gaia-dr4-multipotential-cluster-hvs-null/benchmark_summary.json"
      label: "Frozen positive controls (S5-HVS1, HVS3, 40/40 mock GCs), injection completeness curves, and Feldman-Cousins 95% CL bounds"
    - path: "findings/code/galah-dr4-gaia-dr4-multipotential-cluster-hvs-null/flag_red_audit.csv"
      label: "All 105 flag_sp = 0, |rv_comp_1| >= 400 km/s GALAH DR4 stars cross-matched with live Gaia DR4 RVS"
    - path: "findings/code/galah-dr4-gaia-dr4-multipotential-cluster-hvs-null/multipotential_gc_sample.csv"
      label: "All 253 past and 243 future tight GC crossings (d_P1 < 30 pc, v_ej >= 80 km/s) integrated across P1, P2, and P3"
  data_inputs: "GALAH DR4 mainstartable & vacdynamicstable (Data Central TAP); ESA Gaia DR4 TAP (gaia_source, all_source_rvs, ap_xp, nss_two_body_orbit); Baumgardt & Vasiliev (2021) 165 Milky Way GCs + Harris (2010); Hunt & Reffert (2024) J/A+A/686/A42 Open Clusters (CfA VizieR)"
credit:
  observed_by: "GALAH Survey (AAT/HERMES DR4); ESA Gaia (DR4)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
data:
  survey: "GALAH DR4; Gaia DR4"
  release: "GALAH DR4; Gaia DR4 (2026-12-02); Baumgardt/VB21; Hunt & Reffert 2024"
  usage_rules: "Public archival data only"
known_check:
  date: "2026-12-18"
  sources:
    - "All 11 existing macrogrants/skydex galactic-centre-cluster-hvs submissions checked and 67 Gaia source IDs explicitly excluded"
    - "ESA Gaia DR4 TAP (gaia_source, all_source_rvs, ap_xp, nss_two_body_orbit)"
    - "Data Central GALAH DR4 TAP (mainstartable, vacdynamicstable)"
    - "Baumgardt & Vasiliev (2021) 165-GC orbits, Baumgardt & Hilker (2018), Harris (2010), and Hunt & Reffert (2024) via CfA VizieR"
    - "Disclosure: CfA SIMBAD TAP timed out on cone joins during this run; NOIRLab Data Lab DESI DR1 TAP timed out, so scope is explicitly bounded to GALAH DR4 x Gaia DR4."
  result: "First multi-potential (static MW, time-dependent MW+LMC+reflex, rotating bar) symmetric -t vs +t cluster/Sgr A* traceback benchmark and flag_red false-HVS systematic audit in GALAH DR4 x Gaia DR4; zero overlap with all 11 prior hunt submissions."
reported_to: "not yet"
---

## Evidence

We audited the public **GALAH DR4** spectroscopic catalog (`917,588` stars; `565,092` clean under `flag_sp = 0, RUWE < 1.4, plx/e_plx >= 5, SNR_CCD2 >= 15, e_RV < 5 km/s`; `490,052` with `flag_red = 0`) paired with live **ESA Gaia DR4** astrometry/RVS across `165` Milky Way globular clusters (Baumgardt & Vasiliev 2021), `1,168` Hunt & Reffert (2024) open clusters (`CST >= 5, n_RV >= 3, e_RV <= 4 km/s`), Sgr A*, and the LMC using a float64 RK4 integrator in three potentials: `P1` static MW (`v_circ = 231.5`, `v_esc = 559.2 km/s`, `max |ΔE/E| = 1.71e-8`), `P2` time-dependent MW + `1.4e11 M_sun` LMC + MW reflex, and `P3` triaxial rotating bar (Long & Murali 1992, `M = 1e10 M_sun`, `Ω_b = 40 km/s/kpc`, force check `2.81e-10`).

- **Positive controls (live Gaia DR4):** `S5-HVS1` (`6513109241989477504`) reaches `r_GC = 36/36/35 pc` at `-4.80 Myr` (`P1/P2/P3`); `HVS3` (`4777328613382967040`) reaches `d_LMC = 2.65 kpc` at `-22.6 Myr` in `P2` (vs `min r_GC = 37.2 kpc`); `40/40` noiseless mock `P2` GC escapers recover within `5.0 pc`.
- **`flag_red >= 28672` false-HVS systematic:** Across all `105` `flag_sp = 0` clean stars with `|rv_comp_1| >= 400 km/s`, `78/78` (`100%`) with `flag_red = 0` agree with Gaia DR4 RVS (`max +604.3` vs `+605.4 km/s`), whereas `7/7` apparent `686–1,184 km/s` unbound stars carry `flag_red >= 28672` — proven on `Gaia DR4 5699283308152583296` (GALAH `-950.5` vs Gaia DR4 `+82.3 km/s`, `ΔRV = 1,032.8 km/s`, `flag_red = 32768`). Clean unbound count: `0 / 490,052` (`max v_GC = 529.1 < v_esc`).
- **Symmetric `-t` vs `+t` and held-out chemical null:** Tracing `19,457` high-velocity stars across `165` GCs (`±150 Myr`, `627` current members excluded) and `14,934` stars across `1,168` OCs (`±25 Myr`) shows `~1:1` past/future symmetry in every cut (even sub-pc OC crossings: `6480455735213565568 -> UPK 12` at `0.80 pc, -2.99 Myr` vs future `4060257645555191936 -> NGC 6416` at `0.69 pc, +2.52 Myr`). Unblinding `[Fe/H]` on geometric GC crossings (`d < 30 pc, |t| <= 50 Myr`) gives `median |Δ[Fe/H]| = 0.696 dex` (`10.1% <= 0.15`, `N = 79`) at `-t` vs `0.562 dex` (`13.3% <= 0.15`, `N = 98`) at `+t`.
- **Rotating-bar collapse:** Across all `253` past (`243` future) `d_P1 < 30 pc, v_ej >= 80` GC crossings, `P2` shifts `d_min` by median `6.2 pc` (`147/253` survive), while `P3` shifts `d_min` by median `421.1 pc`, collapsing `253 -> 8` (`96.8%`; future `243 -> 20`). Requiring `P1+P2+P3 < 30 pc` + `|Δ[Fe/H]| <= 0.15` leaves `2` past (`5413048408161298432 -> NGC 3201`, `3606691747365455616 -> NGC 6121`; field-like `[Na/Fe] = -0.10, +0.03`; DR4 MC `P(<r_t) = 53.4%, 38.0%`) vs `4` future (`p = 0.891`).

## Measured

| Symmetric `-t` vs `+t` Regime | Past | Future | 1-Sided `p` | FC 95% UL |
|---|---:|---:|---:|---:|
| Unbound clean (`flag_red = 0`, `v_GC > v_esc`) | `0` | `0` | `1.000` | `< 3.08` (`< 6.3e-6`) |
| GC `P1 < 30 pc`, `v_ej >= 80`, `|Δ[Fe/H]| <= 0.15` | `25` | `26` | `0.610` | `< 10.36` |
| GC `P1+P2+P3 < 30 pc`, `v_ej >= 80`, `|Δ[Fe/H]| <= 0.15` | `2` | `4` | `0.891` | `< 3.10` |
| GC short-flight (`|t| <= 15 Myr`, `d < 20 pc`, `|Δ[Fe/H]| <= 0.15`) | `4` | `1` | `0.188` | `< 8.76` |
| GC 2G (`[Al/Fe]` or `[Na/Fe] >= +0.3`, `d < 50 pc`, `|Δ[Fe/H]| <= 0.2`) | `15` | `13` | `0.425` | `< 11.30` |
| OC `P1 < 5 pc` (`1,168` OCs, `|t| < 25 Myr`, `v_ej >= 40`) | `98` | `109` | `0.798` | `< 11.88` |
| OC ultra-tight (`d < 2 pc`, `|t| < 5 Myr`, `v_ej >= 80`) | `3` | `4` | `0.773` | `< 4.34` |
| Sgr A* (`r_min < 0.5 kpc`, `v_GC >= 350`) / LMC (`d < 6 kpc`) | `25 / 0` | `23 / 0` | `0.443 / 1.00` | `< 13.32 / < 3.08` |

**GALAH-horizon completeness** (`P2` injections; `3%` GC / `1%` OC DR4 noise): GC (`d <= 6 kpc`) `P2 < 2 r_t` recovers `63.5%–69.9%` (`-5` to `-30 Myr`) and `40.7%` (`-100 Myr`); `ALL3 < 2 r_t` recovers `62.5%` (`-5 Myr`) and `57.5%` (`-15 Myr`), dropping to `21.1%` (`-30 Myr`) and `7.4%` (`-100 Myr`), bounding bright `|t| <= 15 Myr` GC escapers to **`< 5.4` stars**. OC (`d <= 2 kpc`) `P2 < 5 pc` (`< 10 pc`) recovers `50.5%` (`81.5%`) at `-2 Myr` and `36.0%` (`76.0%`) at `-5 Myr`, bounding bright `|t| <= 5 Myr` fast OC runaways to **`< 23–33` stars**. Full tables live in `findings/code/galah-dr4-gaia-dr4-multipotential-cluster-hvs-null/`.

## Inferred

- Single-direction field-survey tracebacks (`GALAH`, `APOGEE`, `DESI`) are dominated by `1:1` chance crossings without a symmetric `+t` control.
- Static axisymmetric potentials (`P1`) overstate multi-10-Myr GC locks by `~30×`; the rotating bar (`P3`) disrupts `96.8%` of `d_P1 < 30 pc` matches.
- GALAH DR4 HVS searches must require `flag_red = 0` (not only `flag_sp = 0`) to reject `100%` (`7/7`) of false `> 650 km/s` RV artifacts.

## Confidence & Open Questions

High confidence in all counts, `flag_red` diagnostics, `P1/P2/P3` shifts, and Feldman-Cousins bounds (verified offline via `python3 findings/code/galah-dr4-gaia-dr4-multipotential-cluster-hvs-null/reproduce.py`). Bounds apply strictly to bright (`V < 14`) GALAH DR4 F/G/K/giant stars (`490,052` clean `flag_red = 0`); deeper `DESI`/`4MOST` or hot OB (`Teff > 10,000 K`) samples — or a clean `flag_red = 0`, `|t| < 10 Myr` multi-potential lock with confirmed 2G chemistry (`[Al/Fe] > +0.5`, `[Na/Fe] > +0.4`, `[Mg/Fe] < +0.1`) — would break this null.
