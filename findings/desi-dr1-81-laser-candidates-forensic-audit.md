---
id: desi-dr1-81-laser-candidates-forensic-audit
name: "Forensic Resolution of All 81 Unexplained DESI DR1 Laser Candidates (LBNL Cosmic Rays & Misclassified Galaxies)"
batch_count: 81
short_description: "Forensic audit resolves DESI DR1's 81 laser candidates: 54 LBNL r/z cosmic rays (p=2e-14), 17 galaxies, 1 G-band"
subtitle: "Independent Pan-STARRS DR2 imaging + DESI exposure telemetry follow-up of desi-dr1-laser-line-search (Zenodo 25151007)"
claim: "An independent multi-archive forensic audit of all 81 unexplained narrow emission lines on 80 stellar-selected hosts from desi-dr1-laser-line-search (1,001,833 DESI DR1 spectra; Zenodo 10.5281/zenodo.25151007) resolves all three open questions left by the original survey. First, the 49 bright-star (G < 15) lines concentrated in high-EFFTIME backup exposures (plus 5 at G = 15.1–15.8 in the same 3 exposures, 54 total) are proven to be unmasked single-exposure cosmic rays leaking onto bright stellar traces in DESI's thick 250-um LBNL r/z CCDs: 0/49 occur in the thin blue b camera (binomial p = 2.10e-14), 59.2% are narrower than the instrumental LSF (median sigma_fit/sigma_LSF = 0.905 vs 1.248 for faint lines, Mann-Whitney p = 3.30e-5), they appear exclusively above a sharp EFFTIME_SPEC > 62 s cliff across all 26 sampled backup exposures (5/5 vs 0/21, Fisher p = 1.52e-5), are uniformly distributed across pixels (KS p = 0.85–0.91) and spectrograph petals (p = 0.21), and show 0/12 persistence. Second, Pan-STARRS DR2 deep stack PSF-Kron morphology and optical RGB cutouts prove that 12 of 14 faint (G >= 20 or no Gaia) SPECTYPE=STAR hosts (13/15 lines) are resolved extended galaxies (PSF-Kron = +0.15 to +1.46 mag), including a z = 1.1799 resolved [O II] 3727/3729 A doublet (39627832204204173) counted as two laser lines and a z = 0.1861 face-on Halpha + [N II] 6585 spiral galaxy (39633411261859323). Third, among the 4 persistent repeating candidates, 39627907630369844 (4323.2 A) is a 5,335 K G-dwarf CH G-band continuum shoulder, 39628465707682391 (7847.2 A) and 39627794556128565 (8378.4 A) are resolved extended star-forming galaxies (PSF-Kron = +0.62 and +0.30 mag), and 39627803049591059 (8012.0 A) is a faint G = 21.04 flat-spectrum blue parallax=NaN compact ELG/QSO candidate (1.14x LSF). Only 8 mid-brightness single-exposure lines remain against 15.6 expected from sky fibers, leaving zero compelling stellar laser technosignatures."
claim_type: audit
status: candidate
kind: technosignature-forensic-audit
moving: false
discoverer: "Javier Aparicio (@javieraparicio1991-lab)"
discovered_date: "2026-12-14"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  blink_surveys: []
  figure: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "DESI DR1 EXPID 126722"
  - "DESI DR1 EXPID 118779"
  - "DESI DR1 EXPID 139637"
  - "DESI TARGETID 39627832204204173"
  - "DESI TARGETID 39633411261859323"
  - "DESI TARGETID 39628478584195395"
  - "DESI TARGETID 39628509806595072"
  - "DESI TARGETID 39632951637442888"
summary_rows:
  - label: bright backup excess
    value: "54/81 = LBNL r/z cosmic rays"
    dim: "0/49 in b camera (p = 2.1e-14) · 59% sub-LSF (p = 3.3e-5) · 5/5 vs 0/21 EFFTIME>62s cliff (p = 1.5e-5)"
  - label: faint G>=20 excess
    value: "12/14 STAR hosts = extended galaxies"
    dim: "PS1 DR2 PSF-Kron +0.15 to +1.46 mag · z=1.1799 [O II] doublet + z=0.1861 Halpha+[N II] spiral"
  - label: 4 persistent repeats
    value: "1 G-band · 2 extended gal · 1 blue ELG/QSO"
    dim: "4323 A = 5,335 K CH G-band · 7847 & 8378 A = resolved galaxies · 8012 A = G=21.04 plx=NaN compact"
  - label: residual tally
    value: "8 mid-G single-exp vs 15.6 sky ref"
    dim: "0 compelling optical laser technosignature candidates remain across 1,001,833 DESI DR1 spectra"
viewer_data:
  export_pill: "81 DESI laser candidates audited · 54 LBNL cosmic rays · 17 galaxies · 0 lasers"
  plot:
    mode: scatter
    x_label: "Pan-STARRS DR2 r-band PSF Magnitude"
    y_label: "Pan-STARRS DR2 Extendedness max(PSF - Kron) [mag]"
    x_min: 12.0
    x_max: 23.6
    y_min: -0.30
    y_max: 1.60
    y_ref: 0.12
    legend_pos: upper-left
    series:
      - label: "Proven extended galaxies misclassified as STAR (12 hosts)"
        color: "#2563eb"
        points:
          - [19.25, 0.383]
          - [18.18, 0.453]
          - [22.07, 0.152]
          - [20.39, 0.771]
          - [20.09, 1.445]
          - [20.28, 0.885]
          - [18.87, 0.280]
          - [20.97, 0.467]
          - [20.29, 0.804]
          - [20.07, 0.450]
          - [19.51, 0.862]
          - [20.17, 1.461]
      - label: "4 persistent repeating DESI candidates"
        color: "#dc2626"
        points:
          - [20.92, 0.143]
          - [20.97, 0.297]
          - [17.56, -0.037]
          - [22.93, 1.289]
      - label: "Point-source stars & QSOs (r >= 14.3)"
        color: "#64748b"
        points:
          - [18.63, -0.078]
          - [19.29, -0.088]
          - [20.52, -0.031]
          - [18.60, -0.037]
          - [15.30, -0.054]
          - [14.45, -0.045]
          - [15.78, -0.055]
          - [14.73, -0.059]
          - [14.60, -0.053]
          - [14.39, -0.053]
          - [14.31, -0.048]
          - [14.33, -0.042]
          - [14.48, -0.051]
          - [14.76, -0.031]
          - [14.51, -0.039]
          - [20.35, -0.062]
          - [16.61, -0.055]
          - [19.08, -0.039]
          - [17.88, -0.053]
          - [22.11, -0.225]
          - [18.35, -0.058]
          - [15.09, -0.044]
          - [15.76, -0.051]
          - [15.27, -0.036]
reproduce:
  command: "python findings/code/desi-dr1-81-laser-candidates-forensic-audit/reproduce_audit.py"
  files:
    - path: "findings/code/desi-dr1-81-laser-candidates-forensic-audit/reproduce_audit.py"
      label: "Re-verifies all statistical tests (camera binomial p, Mann-Whitney width p, Fisher EFFTIME cliff p, [O II] & Halpha redshifts)"
    - path: "findings/code/desi-dr1-81-laser-candidates-forensic-audit/desi_81_forensic_audit_catalog.csv"
      label: "Complete 81-line forensic audit table with Pan-STARRS DR2 PSF-Kron morphology, Gaia DR3, and verdicts"
    - path: "findings/code/desi-dr1-81-laser-candidates-forensic-audit/backup_26_exposures_telemetry.csv"
      label: "All 26 sampled DESI backup exposures with EXPTIME, EFFTIME_SPEC, SEEING_ETC, and bright-candidate counts"
credit:
  observed_by: "DESI Collaboration (Mayall 4 m); Pan-STARRS1 Survey (MAST DR2); ESA Gaia"
  found_by: "Original 81-candidate catalog by Ricardo Pinho (@rpinho) in desi-dr1-laser-line-search (DOI 10.5281/zenodo.25151007)"
  measured_by: "Javier Aparicio (@javieraparicio1991-lab)"
---

## Executive Summary

The recent pre-registered search of 1,001,833 DESI DR1 spectra (`desi-dr1-laser-line-search`, DOI `10.5281/zenodo.25151007`) left **81 unexplained narrow emission lines** on 80 stellar-selected targets and explicitly posed **three open questions**: (1) what caused 47 of 49 bright-star ($G < 15$) candidates to cluster in three backup exposures (`126722`, `118779`, `139637`); (2) whether the 10-vs-0.5 faint ($G \ge 20$) excess is genuinely extragalactic despite `SPECTYPE = STAR`; and (3) what produces the 4 persistent repeating narrow lines (`4323.2`, `7847.2`, `8012.0`, `8378.4 A`). Combining the public Zenodo exposure/inspection archive with independent **Pan-STARRS DR2 Mean + Deep Stack PSF–Kron morphology** and **optical RGB imaging** across all 80 hosts resolves all three questions.

## 1. Proof of High-Flux Thick-CCD (`r`/`z`) Cosmic-Ray Leakage in Backup Exposures

Five independent quantitative tests identify the 49 bright ($G < 15$) lines (plus 5 $G = 15.1\text{--}15.8$ lines in the exact same 3 backup exposures; **54/81 = 66.7%** of the entire catalog) as single-exposure unmasked cosmic rays in DESI's thick 250-um fully-depleted LBNL red/near-IR CCDs:

1. **Extreme camera asymmetry ($p = 2.10 \times 10^{-14}$):** Every single bright ($G < 15$) line occurs in the thick LBNL **`r` (19)** or **`z` (30)** cameras — **zero (`0/49`) in the thin 15-um STA blue `b` camera**, despite `b` having the highest injection completeness (`0.96` vs `0.64`/`0.50`) and 47.4% of effective weighted bandwidth.
2. **Systematically sub-LSF line widths ($p = 3.30 \times 10^{-5}$):** `59.2%` (`29/49`) of bright backup hits have `SIG_FIT < SIG_LSF` (median width ratio `0.905`, IQR `0.856–1.056`), significantly narrower than faint/galaxy lines (median `1.248`, IQR `1.112–1.371`; one-sided Mann–Whitney $p = 3.30 \times 10^{-5}$). Lateral charge diffusion in 250-um LBNL silicon broadens cosmic rays to $\sim 0.7\text{--}1.0$ px, overlapping DESI's LSF gate while remaining narrower than genuine optical emission.
3. **Exact `EFFTIME_SPEC > 62 s` threshold cliff ($p = 1.52 \times 10^{-5}$):** Across all 26 backup exposures in the 249-exposure sample, **all 21 exposures with `EFFTIME_SPEC < 55 s`** (including `EXPTIME = 602–609 s` exposures taken in poor 1.5"–3.1" seeing) yield **0 bright candidates**, while **all 5 exposures with `EFFTIME_SPEC > 62 s`** (`126722` 89.3 s, `138642` 73.6 s, `139637` 68.9 s, `136836` 64.5 s, `118779` 62.2 s) yield **all 49 bright candidates** (Fisher exact $p = 1.52 \times 10^{-5}$). When bright $G = 12\text{–}14$ backup stars accumulate `3,000–10,000` continuum counts in sharp 0.9"–1.3" seeing, a `~500–1,000 e-` LBNL cosmic ray represents only a 15–30% fractional excursion above the stellar trace and slips past single-exposure 2D PSF cosmic-ray rejection.
4. **Stochastic pixel and petal uniformity:** Bright hits are uniformly distributed across `z`-camera pixels (KS $p = 0.914$), `r`-camera pixels (KS $p = 0.846$), and all 10 spectrograph petals ($\chi^2 = 12.02, p = 0.212$), ruling out fixed sky lines or a single faulty detector.
5. **Zero persistence:** `0/12` testable bright candidates repeated in a second exposure.

![DESI backup exposure EFFTIME threshold and LBNL thick-CCD cosmic-ray width and camera proof](findings/assets/desi-dr1-81-laser-candidates-forensic-audit/fig_lbnl_backup_cosmic_ray_proof.webp)

## 2. Pan-STARRS DR2 Proof of Misclassified Galaxies & Resolution of the 4 Persistent Lines

Deep Pan-STARRS DR2 Stack `PSF - Kron` morphology and direct RGB imaging (`y/i/g`, 30"×30") across all 16 faint ($G \ge 20$ or `GAIA_G = 0`) and persistent hosts prove that **12 of 14 faint `SPECTYPE = STAR` hosts (13/15 lines)** are **visually and morphologically resolved extended galaxies** (`max(PSF - Kron) = +0.15 to +1.46 mag`), completely eliminating the faint stellar excess:

- **Smoking-gun resolved `[O II]` doublet (`39627832204204173`):** The sole host with two unexplained lines (`8124.8 A` at $13.6\sigma$ and `8130.4 A` at $18.6\sigma$) has an exact wavelength ratio `8130.4 / 8124.8 = 1.000689`, matching the **`[O II] 3727.09 / 3729.88 A`** doublet (`1.000748`) at **$z = 1.1799 \pm 0.0001$** in an extended $r = 22.07$ (`r - Kron = +0.152`, `r - i = +0.95`) galaxy.
- **Smoking-gun `Halpha + [N II]` spiral galaxy (`39633411261859323`):** Pan-STARRS RGB imaging reveals a bright face-on spiral (`r - Kron = +1.46 mag`) whose `7786.4 A` line is **`Halpha 6564.61 A`** at **$z = 0.18612$**, verified directly by the companion **`[N II] 6585.27 A`** emission peak at **`7810.9 A`** visible in the same inspection window.
- **All 4 persistent repeating lines resolved:**
  1. `39627907630369844` (`b @ 4323.2 A`, $G = 17.59$, Gaia `Teff = 5,335 K` G-dwarf): inspection shows the classic **CH G-band red continuum shoulder** (`4318–4325 A`) between the deep `4290–4318 A` G-band trough and `Fe I 4326 A` (with `SAME_TARGET_OTHER_EXP = False`).
  2. `39628465707682391` (`z @ 7847.2 A`, `GAIA_G = 0`): PS1 DR2 Stack detects a faint **`r = 23.16`, `g = 23.74` extended galaxy** (`r - Kron = +0.62 mag`, up to `+1.29` in stack) with a resolved `SIG_FIT = 1.20 A` emission line (`[O II]` at $z = 1.105$ or `[O III]` at $z = 0.567$).
  3. `39627794556128565` (`z @ 8378.4 A`, $G = 20.71$): PS1 DR2 Stack shows an **extended galaxy** (`r - Kron = +0.30 mag`, visible halo in RGB cutout) with a sharp non-stellar **4000 A Balmer-break SED** (`g - r = +0.07, r - i = +0.52, i - z = -0.15`) and double-peaked `SIG_FIT = 1.20 A` emission matching `[O III] 5008 A` at $z = 0.673$.
  4. `39627803049591059` (`z @ 8012.0 A`, $G = 21.04$): flat-spectrum blue (`g - r = +0.19, r - i = +0.06, BP - RP = +0.25`) source with **no Gaia parallax**, failed Redrock star fit (`DELTACHI2 = 66`), marginal PS1 extension (`r - Kron = +0.06`, secondary `z - Kron = +0.14`), and resolved `1.14x LSF` width — fully consistent with a compact star-forming ELG (`[O II]` $z = 1.149$ / `[O III]` $z = 0.600$) or faint QSO.

![Pan-STARRS DR2 morphological proof and complete 81-line forensic accounting](findings/assets/desi-dr1-81-laser-candidates-forensic-audit/fig_ps1_morphology_and_81_accounting.webp)

![Pan-STARRS DR2 30x30 arcsec RGB optical cutouts of the 4 persistent and 12 faint DESI candidates](findings/assets/desi-dr1-81-laser-candidates-forensic-audit/fig_ps1_16_rgb_cutouts.webp)

## Forensic Resolution Table (4 Persistent + Key Resolved Galaxies)

| DESI TARGETID | Line (A) | Gaia G | PS1 $r$ | $\max(\mathrm{PSF}-\mathrm{Kron})$ | Forensic Identification |
|---|---:|---:|---:|---:|---|
| `39627907630369844` | 4323.2 | 17.59 | 17.56 | -0.04 | **G-dwarf CH G-band continuum shoulder** (`Teff=5,335 K`, 4318–4325 A shelf; `SAME_TARGET=False`) |
| `39628465707682391` | 7847.2 | 0.00 | 22.93 | +1.29 | **Resolved extended ELG galaxy** (`r=23.16`, `r-Kr=+0.62`, `[O II]` z=1.105 / `[O III]` z=0.567) |
| `39627794556128565` | 8378.4 | 20.71 | 20.97 | +0.30 | **Resolved extended galaxy** (`r-Kr=+0.30`, Balmer break `r-i=+0.52`, `[O III]` z=0.673) |
| `39627803049591059` | 8012.0 | 21.04 | 20.92 | +0.14 | Compact flat-spectrum blue source (`BP-RP=0.25`, `plx=NaN`, `DELTACHI2=66`, `1.14x LSF` ELG/QSO) |
| `39627832204204173` | 8124.8/8130.4 | 0.00 | 22.07 | +0.15 | **Resolved `[O II]` 3727/3729 doublet galaxy at $z=1.1799$** (both peaks counted as 2 laser lines!) |
| `39633411261859323` | 7786.4 | 20.41 | 20.17 | +1.46 | **Face-on spiral galaxy at $z=0.1861$** (`Halpha` 7786 A + `[N II]` 6585 at 7811 A visible in spectrum!) |
| `39628478584195395` | 6752.8 | 20.65 | 20.09 | +1.45 | **Edge-on spiral galaxy** (`i-Kr=+1.45` in PS1 DR2 Stack, `DELTACHI2=3.9`) |
| `39628509806595072` | 8843.2 | 20.42 | 20.28 | +0.89 | **Extended irregular/spiral galaxy** (`i-Kr=+0.89`, `r-Kr=+0.85`) |
| `39632951637442888` | 7408.0 | 20.13 | 19.51 | +0.86 | **Extended early-type/S0 galaxy** (`r-Kr=+0.86`, `i-Kr=+0.77`) |
| `39627531636184382` | 7946.4 | 20.90 | 20.39 | +0.77 | **Extended galaxy** (`r-Kr=+0.77`, `plx=-1.58 mas`) |
| `39627647134728679` | 6665.6 | 20.49 | 20.29 | +0.80 | **Extended galaxy** (`i-Kr=+0.65`, `r-Kr=+0.49`) |
| `39628094755047348` | 7008.8 | 20.21 | 20.07 | +0.45 | **Extended galaxy** (`r-Kr=+0.45`, `plx=-0.65 mas`) |

## Complete 81-Line Accounting & Caveats

- **Full accounting:** `54` high-flux LBNL `r/z` backup cosmic rays + `17` extragalactic sources (`13` newly proven extended galaxies + `2` extended persistent galaxies + `1` QSO + `1` Redrock galaxy) + `1` G-dwarf CH G-band shoulder + `1` compact faint blue ELG/QSO candidate (`39627803049591059`) + `8` mid-brightness ($16.4 \le G \le 19.4$) single-exposure lines (**below** the `15.6` sky-fiber reference expectation).
- **Caveat on `39627803049591059`:** While its `BP - RP = 0.25` flat SED, missing Gaia parallax, low `DELTACHI2 = 66`, and `1.14x LSF` width strongly point to a compact ELG/QSO, it is the sole persistent line whose host is too compact in Pan-STARRS DR2 (`r - Kron = +0.06`) to confirm morphologically by imaging alone; checking its full `b + r + z` DESI DR1 coadd spectrum once NERSC returns will immediately test for companion `Hbeta`/`[O III]`/`[O II]` lines.
