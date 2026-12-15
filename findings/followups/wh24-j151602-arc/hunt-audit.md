---
parent: wh24-j151602-arc
id: hunt-audit
title: "Hunt Audit: Real Uncataloged Feature in Cluster WH24 J151602, but Weak Lens Candidate Likely Tidal or Disturbed Disk"
kind: follow-up
author: "Joshua Wolk (@WoshuaJolk)"
date: "2026-12-14"
summary: "Audit confirms the 5.07\" blue ridge in WH24 J151602.0+394427 has no prior lens claim, HST, or Euclid coverage, but its curvature center sits 2.3\" off the galaxy and away from the BCG with no counterimage, favoring a cluster-member tidal/disk impostor."
evidence:
  - label: "Prior art (lenses)"
    value: "CLEAR for ridge: 0 hits in lenscat (60\"), Euclid Q1 SLDE, or Euclid DR1 ECLIPSE; SIMBAD lists host cluster [BSG2015] ClG-J151601.9+394426 (z=0.725) at 19.1\""
  - label: "Space & spec archives"
    value: "0 HST/JWST/HLA in MAST Mashup & CADC ObsCore (Roman WFI + TESS only); 0 Euclid Q1/DR1 MER sources; 0 SDSS DR18 spectra; 0 Gaia DR4 sources (6\")"
  - label: "Physics & geometry"
    value: "r = 5.5\" at z_L = 0.664-0.730 requires M_E = 0.94-1.19e13 Msun (sigma = 568-651 km/s), yet curvature center is 2.32\" S of E galaxy and curves away from W BCG; 0 counterimages"
  - label: "Hunt fit & verdict"
    value: "Weak fit to strong-lenses-roman: real Roman feature with honest caveats, but poor lensing geometry and likely tidal/disk impostor (Tier C)"
---

## Findings

**Prior art & archive coverage:** Independent live queries confirm the host cluster is cataloged while the specific blue ridge has no prior strong-lens claim or pre-Roman space imaging:
- **SIMBAD TAP (30"):** Lists only the host cluster `[BSG2015] ClG-J151601.9+394426` ($z = 0.725$) at `19.1"`.
- **Strong-lens catalogs (60"):** 0 hits in `lenscat` (32,838 entries), 0 hits in Euclid Q1 SLDE (`Zenodo 15025832`), and 0 hits in Euclid DR1 ECLIPSE (`Zenodo 19654904`).
- **Space & spectroscopic archives:** 0 HST, JWST, HLA, or Euclid observations in MAST Mashup API and CADC ObsCore (MAST CAOM confirms Roman WFI Programs 1020/1022 and TESS only); 0 Euclid Q1/DR1 MER sources; 0 SDSS DR18 spectra; 0 Gaia DR4 sources within 6".

**Physics & morphology audit:**
- Independent flat $\Lambda$CDM ($H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_m = 0.3$) calculations confirm the author's scale check: an Einstein radius of $\theta_E = 5.5''$ at $z_L = 0.6644$ ($z_{\rm cl} = 0.7304$) corresponds to $R_E = 38.47\text{ kpc}$ ($39.96\text{ kpc}$), requiring $\sigma_{\rm SIE} = 596.2\text{ km s}^{-1}$ ($618.0\text{ km s}^{-1}$) and $M_E = 1.00 \times 10^{13}\,M_\odot$ ($1.11 \times 10^{13}\,M_\odot$) for $z_S = 2.0$. Such a deflection strictly requires a massive galaxy-cluster potential rather than an isolated galaxy.
- **Major morphological problems for a strong-lens interpretation:**
  1. **Misaligned curvature:** In `cutout.webp`, the cluster BCG sits to the west, whereas the $5.07''$ blue ridge curves *concave-north* around a point $2.32''$ south of the eastern elliptical (best-fit circle radius $3.60''$ vs mean separation $5.48''$) — i.e., curving away from the main cluster mass center.
  2. **No counterimage & likely cluster-member origin:** Neither Roman program (1020 or 1022) shows a plausible counterimage. Moreover, the ridge sits directly adjacent to a southern galaxy (`cutout.webp`) and coincides within $0.52''$ with a cataloged Legacy DR9 source whose photometric redshift ($z_{\rm phot} = 0.78 \pm 0.30$) is fully consistent with the cluster redshift ($z \approx 0.73$). A star-forming tidal tail, ram-pressure-stripped stream, or disturbed edge-on spiral arm in a cluster member is at least as plausible as strong lensing.

**Hunt fit & verdict:** While the author deserves credit for disciplined, honest caveats (explicitly withholding a lens identification), `strong-lenses-roman` targets *"clean multi-image and Einstein-arc candidates"*. An unmodeled, single-sided, offset-curvature ridge with no counterimage is a weak hunt candidate. **Verdict: Real uncataloged Roman feature, but weak strong-lens candidate with strong tidal/cluster-member impostor degeneracy (Tier C).**
