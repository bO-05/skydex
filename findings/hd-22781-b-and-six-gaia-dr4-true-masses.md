---
id: hd-22781-b-and-six-gaia-dr4-true-masses
name: "HD 22781 b"
batch_count: 7
short_description: "First 3D orbits and true masses for 7 RV exoplanets missed by Gaia DR4 NSS, led by HD 22781 b (14.7 M_Jup)"
claim: "First-time 3D orbital inclinations and true dynamical masses for seven confirmed nearby radial-velocity exoplanets missed by Gaia DR4's blind orbital pipeline (nss_two_body_orbit and gaia_exoplanet_candidates), led by HD 22781 b (14.73 +0.41/-0.39 M_Jup, i = 109.28 +1.44/-1.66 deg) with independent 6.4-sigma Gaia DR4 RVS periastron confirmation."
claim_type: new discovery
kind: exoplanet astrometric orbit
moving: false
hunt: gaia-dr4-known-exoplanet-astrometry

discoverer: "Siam Siraji (@SSJ2024)"
discovered_date: "2026-12-14"

viewer: figure

images:
  cutout: null
  cutout_label: null
  fov_arcsec: 45
  survey: ps1
  blink_surveys: ["dss2", "ps1", "unwise"]
  scale_label: null
  figure: "findings/assets/hd-22781-b-and-six-gaia-dr4-true-masses/figure.webp"
  figure_caption: "A: HD 22781 b Gaia DR4 along-scan orbital signal (46 transits, RMS 0.267 -> 0.053 mas, dBIC = +143.4, unconstrained dw = 0.64 deg). B: Independent Gaia DR4 RVS periastron catch on HD 22781 (13 transits, dchi2 = +40.6, 11.0-sigma opposite-node rejection). C: RV minimum mass (m sin i) vs. Gaia DR4 true mass M_2 across all 7 newly weighed companions. D: Empirical control separation between the 7 discoveries (dBIC = +22.9 to +143.4) and 35 matched sky-field control stars (0/35 pass, max dBIC = -2.1)."

coords:
  ra_deg: 55.206363
  dec_deg: 31.826012
  epoch_mjd: null

identifiers:
  - "HD 22781 b"
  - "HIP 17187 b"
  - "Gaia DR4 217334764042444288"
  - "HD 163607 c"
  - "Gaia DR4 1418519292895059840"
  - "HD 42012 b"
  - "Gaia DR4 3452333199728743936"
  - "HD 331093 b"
  - "Gaia DR4 2033246455795280896"
  - "HD 45350 b"
  - "Gaia DR4 955758320761687680"
  - "HD 27969 b"
  - "Gaia DR4 228532602782156288"
  - "HD 4208 b"
  - "Gaia DR4 2343647384368388608"

summary_rows:
  - label: lead target
    value: "HD 22781 b"
    dim: "P = 528.07 d, e = 0.819"
  - label: lead true mass
    value: "14.73 M_Jup"
    dim: "+0.41 / -0.39 (m sin i = 13.65)"
  - label: lead inclination
    value: "109.28 deg"
    dim: "+1.44 / -1.66 (7.0σ hemisphere lock)"
  - label: lead RVS check
    value: "Δχ² = +40.6 (6.4σ)"
    dim: "11.0σ 180° node lock (13 DR4 RVS)"
  - label: sample size
    value: "7 novel orbits"
    dim: "from 107 pre-registered hosts"
  - label: null controls
    value: "0 / 35 field controls"
    dim: "0 / 3,500 residual permutations"

reproduce:
  command: "python3 -I findings/code/hd-22781-b-and-six-gaia-dr4-true-masses/verify.py"
  files:
    - path: "findings/code/hd-22781-b-and-six-gaia-dr4-true-masses/verify.py"
      label: "Offline stdlib-only verification of all 7 orbits and HD 22781 Gaia DR4 RVS"
    - path: "findings/code/hd-22781-b-and-six-gaia-dr4-true-masses/catalog.csv"
      label: "Machine-readable catalog of the 7 newly weighed RV companions"
    - path: "findings/code/hd-22781-b-and-six-gaia-dr4-true-masses/transit_astrometry.csv"
      label: "Transit-level Gaia DR4 along-scan astrometry for all 7 host stars"
    - path: "findings/code/hd-22781-b-and-six-gaia-dr4-true-masses/hd22781_gaia_dr4_rvs.csv"
      label: "13 Gaia DR4 EPOCH_PARAMETERS_RVS_SINGLE velocities for HD 22781"
    - path: "findings/code/hd-22781-b-and-six-gaia-dr4-true-masses/benchmarks_nss.csv"
      label: "Blind validation recovery on 6 known Gaia DR4 NSS orbital exoplanets"
    - path: "findings/code/hd-22781-b-and-six-gaia-dr4-true-masses/independent_confirmations_2026.csv"
      label: "3 independent Gaia DR4 confirmations of Nov/Dec 2026 preprints (HD 20782 b, HD 210277 b, HD 92788 b)"
  repo: null
  data_inputs: "ESA Gaia DR4 public TAP (gaiadr4.gaia_source, nss_two_body_orbit, nss_two_body_orbit_supp, nss_acceleration_astro, nss_masses, gaia_exoplanet_candidates) and DataLink EPOCH_ASTROMETRY + EPOCH_PARAMETERS_RVS_SINGLE; NASA Exoplanet Archive `ps` and `pscomppars` TAP tables (accessed 2026-12-14)."

credit:
  observed_by: "ESA Gaia mission (DR4 astrometry & RVS); ground-based radial-velocity discovery teams (SOPHIE/Díaz et al. 2012; Keck-HIRES/Lick/APF/Vogt et al. 2002; Wittenmyer et al. 2007; Giguere et al. 2012; Rosenthal et al. 2021; SOPHIE/Dalal et al. 2021; HARPS/SOPHIE/Demangeon et al. 2021; Moutou et al. 2014)."
  measured_by: "Siam Siraji (@SSJ2024)"
  found_by: "Siam Siraji (@SSJ2024)"

data:
  survey: "ESA Gaia DR4 + NASA Exoplanet Archive published RV orbits"
  release: "Gaia DR4 (2026); NASA Exoplanet Archive (2026-12-14)"
  usage_rules: "Public ESA Gaia DR4 and NASA Exoplanet Archive open-access data."

known_check:
  date: "2026-12-14"
  sources:
    - "ESA Gaia DR4 gaiadr4.nss_two_body_orbit & nss_two_body_orbit_supp"
    - "ESA Gaia DR4 gaiadr4.nss_masses & gaiadr4.gaia_exoplanet_candidates"
    - "NASA Exoplanet Archive `ps` (all published parameter rows, not only default_flag=1)"
    - "Skydex llms.txt (1,036 published findings)"
    - "arXiv 2026 astrometry catalogs: 2611.31419, 2612.06266 (CLS-Gaia II), 2612.15394, 2612.10883, 2612.06296, 2612.06171, 2612.15481"
    - "arXiv API title/abstract search, OpenAlex, and Open Exoplanet Catalogue"
  result: "None of the 7 Tier-1 companions has a published orbital inclination or astrometric true mass in any of the checked catalogs or preprints as of 2026-12-14. Three additional Tier-1 passing companions (HD 20782 b, HD 210277 b, HD 92788 b) were found in Nov/Dec 2026 preprints (arXiv:2611.31419 and 2612.06266) and are separated into independent_confirmations_2026.csv rather than counted as novel."

reported_to: "not yet"
---

## Evidence

- **Pre-registered sweep design (known trials factor).** Cross-matching `811` confirmed radial-velocity exoplanets (`d < 150 pc`, `P` in `20–10,000 d`) from NASA Exoplanet Archive `ps` (`default_flag = 1`) against Gaia DR4 via exact 64-bit `source_id` strings matched `626/634` unique hosts (`98.7%`). Filtering to `m sin i`-only planets absent from both `gaiadr4.nss_two_body_orbit` (main + supplemental) and `gaiadr4.gaia_exoplanet_candidates`, with `P` in `40–6,000 d`, `G >= 6.0`, non-blended/reliable DR4 astrometry, complete RV ephemeris, and either `alpha_min >= 0.04 mas`, `RUWE >= 1.25`, or a Gaia DR4 acceleration flag yielded a frozen sweep of `107` planet–star pairs (`N_transits >= 25`).
- **Conservative transit-level likelihood.** Raw CCD-level `EPOCH_ASTROMETRY` (`used_by_agis_al == true`, excluding any transit flagged `blended` or `multipeak`) was collapsed by inverse-variance weighting to one independent datum per field-of-view transit, with an additive transit-level jitter `sigma_jit` analytically profiled in every model (`5p` single-star null, `7p` acceleration, `9p` jerk, `scan9p` 2ψ/3ψ scan-law harmonics, unconstrained `4-TI` orbital model at fixed RV `(P, e, T_p)`, and physically coupled `2-param` `(i, Omega)` model enforcing `a0 sin i = alpha_min` and RV `omega_*`).
- **Blind benchmark recovery (`6/6` Gaia DR4 NSS + `8/8` HGCA).** Before sweeping unmodeled hosts, the exact pipeline blindly recovered `6/6` known Gaia DR4 `nss_two_body_orbit` exoplanet/substellar systems (`HD 16760 b`, `HD 217786 b`, `HD 141937 b`, `HD 111232 b`, `GJ 9066 c`, `HD 23596 b`) to `0.1–1%` in `a0` and true mass (e.g., `HD 23596 b`: `a0 = 0.5338 ± 0.0127 mas` vs. NSS `0.5312 mas`, `M_2 = 12.20` vs. `12.11 M_Jup`; `HD 16760 b`: `6.6584` vs. `6.6626 mas`). Inside the sweep itself, `8` hosts whose non-default NEA rows contained prior Hipparcos–Gaia (`HGCA`) masses (Xiao et al. 2023; An et al. 2025) were also recovered blindly at matching true masses (e.g., `HD 117207 b`: `2.13` vs. `2.11 M_Jup`; `HD 32963 b`: `2.20` vs. `2.07 M_Jup`; `GJ 179 b`: `0.99` vs. `0.95 M_Jup`).
- **Independent zero-prior period recovery and geometric `omega` lock.** Without supplying RV periods, blind circular astrometric periodograms peak within `2–6%` of the published RV period for all `6` moderate/low-eccentricity targets (`HD 22781 b`: `516` vs. `528.1 d`; `HD 163607 c`: `1300` vs. `1272 d`; `HD 42012 b`: `807` vs. `857.5 d`; `HD 331093 b`: `650` vs. `621.6 d`; `HD 27969 b`: `622` vs. `654.5 d`; `HD 4208 b`: `784` vs. `833.0 d`) and within `10%` for `HD 45350 b` (`1062` vs. `963.6/978.2 d`). Unconstrained 4-TI fits independently recover the RV argument of periastron `omega_* (mod 180 deg)` to `0.64 deg` (`HD 22781 b`), `0.39 deg` (`HD 163607 c`), `4.81 deg` (`HD 331093 b`), `7.21 deg` (`HD 42012 b`), and `11.70 deg` (`HD 27969 b`); for `HD 45350 b`, adopting the updated Rosenthal et al. (2021) period `P = 978.19 d` improves `dBIC_5p(4TI)` from `+30.2` to `+35.6` and tightens `dw` from `62.5 deg` to `3.4 deg`.
- **Independent second-channel confirmation of lead target `HD 22781 b` in Gaia DR4 RVS.** The `13` public Gaia DR4 `EPOCH_PARAMETERS_RVS_SINGLE` velocities for `HD 22781` catch its `e = 0.819` periastron passage (`phase = 0.966 -> 0.997`, jumping from `7.43 ± 0.30` to `9.52 ± 0.27 km/s`), cutting `chi2` from `54.73` (flat null, `dof = 12`) to `14.09` (`dchi2 = +40.64`, `6.4 sigma`) and rejecting the opposite `Omega + 180 deg` node at `chi2 = 135.71` (`dchi2 = +121.62`, `11.0 sigma`).
- **Empirical null controls (`0/35` sky-field controls, `0/3,500` residual permutations).** Every one of the `7` discoveries beats `5p`, `7p`, and `scan9p` (`dBIC_5p = +22.9` to `+143.4`, `dBIC_7p = +16.2` to `+148.9`, `dBIC_scan9p = +32.2` to `+132.1`), survives odd/even transit splits, survives dropping the 2 worst `5p` residuals (`drop2 dBIC = +19.9` to `+137.2`) and every single-transit jackknife (`LOTO_min = +10.4` to `+130.7`), exceeds `500/500` empirical transit-residual permutations (`p_perm = 0.0020` each), exceeds the maximum off-period `2dlnL` across `40` real-data test periods away from `P` and `1/0.5 yr`, has `0` Gaia DR4 neighbors within `1.5"`, and cleanly separates from `5` matched nearby non-NSS sky-field control stars per target (`0/35` controls pass; highest control `dBIC_5p = -2.06`, median `-13.6`). For `HD 42012` (which has a `5.9 mag` fainter neighbor at `1.81"`), simultaneously fitting `2ψ/3ψ/4ψ` scan-angle harmonics leaves the orbit intact (`dBIC = +19.9`, `a0 = 0.1001` vs. `0.0994 mas`).

## Measured

Transit-level Gaia DR4 astrometric fits for the `7` novel Tier-1 companions (all absent from `gaiadr4.nss_two_body_orbit`, `nss_two_body_orbit_supp`, `nss_masses`, and `gaia_exoplanet_candidates`). Uncertainties on `a0`, `i`, and `Omega` are 16th–84th percentile parametric bootstrap intervals (`100` draws) at the fixed NASA Exoplanet Archive default RV ephemeris; `M_2` total uncertainties propagate both astrometric bootstrap and published host-star mass + Gaia DR4 parallax uncertainties (`2,000` Monte Carlo draws).

| Planet | Gaia DR4 `source_id` | `N_tr` | `P` (d) | `e` | `m sin i` (`M_J`) | `a0` (mas) | `i` (deg) | `Omega` (deg) | True `M_2` (`M_J`) | `dBIC_5p` | `dBIC_7p` | `dBIC_scan` | `hemi 2dlnL` | `ctrl max` (`N=5`) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **HD 22781 b** | `217334764042444288` | 46 | 528.07 | 0.819 | 13.65 | `0.6566 +0.0060/-0.0063` | `109.28 +1.44/-1.66` | `126.0 +2.4/-2.1` | `14.73 +0.41/-0.39` | `+143.4` | `+148.9` | `+132.1` | `49.3` (`7.0σ`) | `-117.0` |
| **HD 163607 c** | `1418519292895059840` | 63 | 1272.0 | 0.080 | 2.20 | `0.0854 +0.0075/-0.0072` | `50.42 +6.85/-5.30` | `155.3 +6.1/-5.2` | `2.86 +0.28/-0.27` | `+38.2` | `+32.0` | `+53.6` | `19.5` (`4.4σ`) | `-13.1` |
| **HD 42012 b** | `3452333199728743936` | 62 | 857.5 | 0.200 | 1.60 | `0.1073 +0.0096/-0.0100` | `130.39 +5.26/-7.55` | `308.8 +6.3/-5.6` | `2.08 +0.24/-0.23` | `+29.4` | `+33.5` | `+39.9` | `14.2` (`3.8σ`) | `-2.2` |
| **HD 331093 b** | `2033246455795280896` | 103 | 621.62 | 0.590 | 1.50 | `0.0513 +0.0072/-0.0038` | `128.72 +8.12/-6.06` | `303.0 +7.2/-9.1` | `1.94 +0.23/-0.22` | `+26.0` | `+34.3` | `+41.6` | `10.1` (`3.2σ`) | `-7.8` |
| **HD 45350 b** | `955758320761687680` | 40 | 963.6* | 0.778 | 1.79 | `0.1387 +0.0152/-0.0135` | `150.27 +3.18/-3.59` | `272.3 +7.5/-7.0` | `3.53 +0.49/-0.49` | `+25.5` | `+31.2` | `+39.4` | `24.6` (`5.0σ`) | `-2.1` |
| **HD 27969 b** | `228532602782156288` | 64 | 654.5 | 0.182 | 4.80 | `0.0914 +0.0040/-0.0012` | `80.28 +9.01/-9.42` | `125.7 +15.0/-16.0` | `4.87 +0.24/-0.24` | `+24.2` | `+32.1` | `+37.3` | `0.8` (`0.9σ`) | `-9.0` |
| **HD 4208 b** | `2343647384368388608` | 67 | 832.97 | 0.042 | 0.81 | `0.0882 +0.0110/-0.0124` | `151.18 +3.52/-5.24` | `225.3 +8.4/-10.1` | `1.68 +0.23/-0.22` | `+22.9` | `+16.2` | `+32.2` | `22.8` (`4.8σ`) | `-8.4` |

*\*Note on `HD 45350 b`: the table uses the NASA Exoplanet Archive default Wittenmyer et al. (2007) ephemeris (`P = 963.6 d`); adopting the California Legacy Survey update (Rosenthal et al. 2021, `P = 978.19 d, e = 0.794`) raises `dBIC_5p(4TI)` from `+30.2` to `+35.6` and tightens unconstrained `dw` to `3.4 deg` (`a0 = 0.179 mas`, `i = 129.8 deg`).*

### Independent Gaia DR4 Confirmations of Nov/Dec 2026 Preprints (Not Counted in `batch_count: 7`)

Three additional Tier-1 passing planets from our sweep were independently published in preprints posted 1–3 weeks prior to this check (`arXiv:2611.31419` via Hipparcos–Gaia EDR3 HGCA; `arXiv:2612.06266` CLS-Gaia II) and are reported separately for cross-validation:
- **HD 20782 b** (`Gaia DR4 5060104351007433472`, `e = 0.950`, `N = 175` transits): `dBIC_5p = +124.7`, `dBIC_7p = +131.3`, `odd/even = +44.2/+78.2`, `0/5` controls (`max = -13.8`), `i = 30.46 +1.93/-2.37 deg`, `M_2 = 3.10 +0.31/-0.32 M_Jup` (survives simultaneous `2ψ/3ψ/4ψ` harmonics at `dBIC = +125.5`; provides independent Gaia DR4 epoch-astrometry confirmation of `arXiv:2611.31419`).
- **HD 210277 b** (`Gaia DR4 2619706544757416192`, `N = 45`): `dBIC_5p = +27.0`, `dBIC_7p = +32.3`, `0/5` controls (`max = -5.8`), `i = 124.38 +4.20/-6.41 deg`, `M_2 = 1.56 ± 0.11 M_Jup` (independent Gaia DR4 epoch-astrometry confirmation of `arXiv:2611.31419`).
- **HD 92788 b** (`Gaia DR4 3802549437248150656`, `N = 48`): `dBIC_5p = +26.4`, `dBIC_7p = +20.6`, `0/5` controls (`max = -12.8`), `i = 128.09 +7.44/-8.12 deg`, `M_2 = 4.80 +0.55/-0.57 M_Jup` (consistent with `4.4 M_Jup` in `arXiv:2612.06266`).

## Inferred

- **HD 22781 b is a locked, retrograde low-mass brown dwarf (`14.73 +0.41/-0.39 M_Jup`) on an extreme `e = 0.819` orbit around a metal-poor (`[Fe/H] = -0.37`) K1 dwarf.** Because Gaia DR4's blind orbital pipeline only filed a `7p` acceleration despite `HD 22781 b` completing `3.8` full orbits inside DR4 (`0.267 -> 0.053 mas` RMS collapse, `dBIC_5p = +143.4`, `dBIC_7p = +148.9`), its true mass remained unmeasured for 14 years. Both astrometry (`7.0σ` hemisphere lock) and Gaia DR4 RVS (`11.0σ` node lock) firmly place it above the `13 M_Jup` deuterium-burning boundary, well below any stellar-mass impostor.
- **Six additional RV planets (`HD 163607 c`, `HD 42012 b`, `HD 331093 b`, `HD 45350 b`, `HD 27969 b`, `HD 4208 b`) are confirmed as true planetary-mass gas giants (`1.68–4.87 M_Jup`), ruling out face-on brown-dwarf or M-dwarf impostors.** Both `HD 45350 b` (`1.79 -> 3.53 M_Jup`, `i = 150.3 deg`) and `HD 4208 b` (`0.81 -> 1.68 M_Jup`, `i = 151.2 deg`) have true masses roughly double their RV minimum masses due to moderately face-on inclinations (`~29–30 deg` from face-on), while `HD 27969 b` (`4.80 -> 4.87 M_Jup`, `i = 80.3 deg`) is nearly edge-on.
- **Assumptions:** True masses assume dark companions (`F_2 / F_1 ≈ 0`, valid for `< 15 M_Jup` objects orbiting G/K dwarfs) and adopt NASA Exoplanet Archive host-star masses and published RV semi-amplitudes; RV ephemeris uncertainties on `(P, e, T_p, omega)` are not jointly refitted against raw ground-based RV time series in this astrometry-fixed likelihood, so full joint RV + Gaia DR4 MCMC fits may modestly broaden `i` and `M_2` posteriors where RV ephemerides are older (notably `HD 45350 b`).

## Confidence

High confidence across all `7` Tier-1 systems (computed statistics, not judgment calls): every target passes `dBIC_5p >= +22.9`, `dBIC_7p >= +16.2`, `dBIC_scan9p >= +32.2`, `p_perm <= 0.002` (`0/500` residual permutations), `obs > offP_max`, `0/5` matched sky-field controls (`0/35` aggregate), and `0` Gaia DR4 visual neighbors within `1.5"`. `HD 22781 b` is independently confirmed across two separate Gaia DR4 instruments (`EPOCH_ASTROMETRY` + `EPOCH_PARAMETERS_RVS_SINGLE`). Note that `HD 27969 b` (`i = 80.3 deg`) is close to edge-on, so its prograde vs. retrograde inclination hemisphere (`80 deg` vs. `100 deg`) is not significantly separated (`hemi 2dlnL = 0.8`), though its true mass (`4.87 ± 0.24 M_Jup`) is tightly bounded regardless of hemisphere.

## Left out

Seven additional pre-registered sweep hits with no prior NEA mass were **excluded** from the `batch_count: 7` catalog because they failed one or more strict multi-cycle/control criteria:
- **HD 79498 b** (`P = 1807 d`, `dBIC_5p = +35.3`): failed real-data off-period control (`offP_max = 93.1 >> obs = 47.9`, blind periodogram peaks at `4500 d`), consistent with outer binary contamination (`sy_snum = 2`).
- **HD 156846 b** (`P = 359.51 d = 0.984 yr`, `dBIC_5p = +37.7`): excluded due to proximity to the `1.00 yr` parallax period, minimal RMS reduction (`0.239 -> 0.235 mas`), and a `5.4"` M4V stellar companion (`G = 12.24`).
- **GJ 328 b** (`P = 3771 d`), **HD 67087 c** (`P = 2374 d`), **HD 1605 c** (`P = 2149 d`), **BD-11 4672 b** (`P = 1634 d`), and **HD 159868 b** (`P = 1184 d`, two-planet system with `HD 159868 c` at `352 d`): each showed strong `5p` astrometric signal (`dBIC_5p = +18.6` to `+129.4`) and `0/5` control stars, but failed our strict `obs > offP_max` criterion (`offP_max` exceeded `obs` by `2.5–4.5` in `2dlnL`) because orbital periods `>= 1600 d` span less than ~1.2 Gaia DR4 cycles (or require joint 2-planet modeling for `HD 159868`). They are retained as provisional partial-arc candidates rather than Tier-1 discoveries.
- **Bright stars (`G < 6.0`)** and **blended/multipeak transits** were excluded a priori before fitting.

## Open questions

- **Joint MCMC refits with raw public ground-based RVs:** Simultaneously fitting raw SOPHIE/HIRES/HARPS radial velocities with Gaia DR4 epoch astrometry (and Hipparcos–Gaia EDR3 HGCA for long-baseline leverage) will refine `(P, T_p, e, omega)` and true-mass uncertainties — especially for `HD 45350 b` (where Gaia DR4 already favors Rosenthal et al. 2021's `P = 978.19 d` over Wittenmyer et al. 2007's `963.6 d`) and multi-planet `HD 163607` (enabling a future mutual-inclination test once inner planet `b` at `75.2 d` is constrained).
- **What would refute or revise these measurements:** Gaia DR5 epoch astrometry (`10.5 yr` baseline) showing an inconsistent `a0` or `i`, or high-contrast imaging / precision RVs revealing an unmodeled outer massive companion perturbing the `5p` baseline of any host.

## Corrections

- 2026-12-14: Initial vetted discovery bundle for `HD 22781 b + 6` (`7` novel first-time 3D orbits and true masses from Gaia DR4 `EPOCH_ASTROMETRY`, with `HD 22781 b` independently confirmed in Gaia DR4 RVS, and `3` additional Nov/Dec 2026 preprint confirmations separated cleanly into `independent_confirmations_2026.csv`).
