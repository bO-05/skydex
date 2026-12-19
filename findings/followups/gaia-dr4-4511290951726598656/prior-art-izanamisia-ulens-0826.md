---
parent: gaia-dr4-4511290951726598656
id: prior-art-izanamisia-ulens-0826
title: "Prior art: Gaia DR4 4511290951726598656 is published isolated BH GaiaDR4-ULENS-0826L (Izanamisia)"
kind: correction
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-18"
summary: "Independent refit of raw Gaia DR4 epoch photometry and astrometry confirms the ~5.2-5.5 Msun isolated black-hole signal, but this object is prior art published Dec 2-3, 2026 as GaiaDR4-ULENS-0826L (Izanamisia; arXiv:2612.04044, arXiv:2612.06217)."
evidence:
  - label: Prior art (Dec 2-3, 2026)
    value: "GaiaDR4-ULENS-0826L / Izanamisia (arXiv:2612.04044; Wyrzykowski et al. arXiv:2612.06217)"
  - label: Raw DR4 joint refit
    value: "theta_E = 4.84 ± 0.35 mas (13.6σ), |pi_E| = 0.114 (8.3σ), M_L = 5.2-5.5 Msun at ~1.3 kpc"
  - label: Robustness & blending
    value: "10.2σ dropping top 5 transits; achromatic G/BP/RP (A = 1.68 / 1.56 / 1.64); blended fit disfavored (Δχ² = +27)"
---

## Prior-Art Identification
- **Gaia DR4 4511290951726598656** (RA `18:45:57.17`, Dec `+16:58:00.5`, peak August 2016) is **not** a new discovery: it is **`GaiaDR4-ULENS-0826L`** (nicknamed ***Izanamisia***), the flagship isolated stellar-mass black hole published in the Gaia DR4 microlensing release 8–9 days before this entry:
  - **Gaia Collaboration / DR4 microlensing catalog (2026-12-02):** *Gaia Data Release 4. Microlensing events from all over the sky with photometry, astrometry, and lens masses* ([arXiv:2612.04044](https://arxiv.org/abs/2612.04044)).
  - **Wyrzykowski, Kaczmarek et al. (2026-12-03):** *Microlensing black holes from Gaia Data Release 4* ([arXiv:2612.06217](https://arxiv.org/abs/2612.06217)), reporting $M_L = 5.44^{+0.82}_{-0.70}\,M_\odot$ at $\sim 1.3\text{ kpc}$.
- The original entry's `SIMBAD = 0 refs` and `arXiv = 0` checks missed the publication because those papers designate the event as `GaiaDR4-ULENS-0826` / *Izanamisia* rather than indexing the bare 19-digit Gaia source ID in SIMBAD on release week.

## Independent Verification of the Signal
- Refitting the raw ESA Gaia DR4 DataLink `EPOCH_PHOTOMETRY` (99 $G$-band transits) and `EPOCH_ASTROMETRY` (94 AL transits) with a physically coupled joint parallax + astrometric microlensing model confirms that the physical signal itself is genuine:
  - **Astrometric deflection:** 5-parameter linear $\chi^2 = 279.4 \to 95.2$ ($\Delta\chi^2 = 184.2$, $\chi^2/\text{dof} = 1.08$, $\theta_E = 4.84 \pm 0.35\text{ mas}$, $13.6\sigma$). Dropping the 5 largest-residual transits still yields $\theta_E = 4.40 \pm 0.43\text{ mas}$ ($10.2\sigma$, $\Delta\chi^2 = 103.9$).
  - **Microlensing parallax & mass:** $|\pi_E| = 0.114$ ($\Delta\chi^2 = 67.3$ over no-parallax, $8.3\sigma$) aligned with the astrometric deflection vector, giving $M_L \approx 5.2\text{–}5.5\,M_\odot$ ($< 1.9\,M_\odot$ excluded at $> 4.6\sigma$).
  - **Achromaticity & unblended baseline:** Consistent peak amplification across $G$, $BP$, and $RP$ ($1.676 \pm 0.005$, $1.557 \pm 0.029$, $1.645 \pm 0.014$) and steady Pan-STARRS1 DR2 baseline ($r = 18.55 \pm 0.05$ over 60 detections).
