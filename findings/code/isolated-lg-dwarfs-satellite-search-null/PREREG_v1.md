# PRE-REGISTRATION DRAFT v0: new dwarf galaxies around the isolated Local Group dwarfs and M33 (DESI Legacy Survey DR10)

Status: FROZEN v1, 2026-12-16, user-approved (hosts: all 6 isolated dwarfs; downloads OK). Only coverage/depth statistics examined before freezing (no star maps, no density maps). Later changes go to CHANGES.md.
Scope decisions: M33 outskirts NOT included (user chose the 6 dwarfs). Diffuse-only search beyond 2 Mpc NOT included (not approved). Hunt: `nearby-ultrafaint-resolved-galaxies`.

## 1. Question
Do the isolated Local Group dwarfs (NGC 6822, IC 1613, WLM, Leo A, Sextans A, Pegasus dIrr) and the M33 outskirts have faint companion dwarfs that the existing catalogues miss?
Theory (LCDM) predicts that dwarfs as massive as these should host a few faint satellites of their own. A census here tests "satellites of satellites" at the low-mass end.

## 2. Why this sample (gap evidence: see gap_table.md)
- Skydex resolved-dwarf entries use Euclid DR1 (M81, NGC 7793, NGC 55, NGC 625, NGC 1313, NGC 4236). None covers these hosts (VERIFY the Euclid DR1 footprint).
- ELVES covers massive hosts only. DELVE-DEEP covers NGC 55, NGC 300 and Sextans B. PAndAS covers M33 to ~50 kpc.
- Pisces VII (an amateur discovery in DECaLS) shows that LS imaging can still yield new dwarfs at this distance.

## 3. Data
- LS DR10 Tractor catalogues (g, r, i, z; type PSF / REX / EXP), through the NOIRLab Astro Data Lab TAP (`ls_dr10.tractor`). One query per field, one connection, honest User-Agent.
- LS DR10 coadd cutouts (Legacy Viewer cutout service) for by-eye checks only.
- Gaia DR4 for foreground-star removal. SFD extinction maps. WISE W3 / IRAS 100 um for cirrus.
- Search radius: min(100 kpc, 6 deg) projected: NGC 6822 6.0, IC 1613 6.0, WLM 6.0, Leo A 6.0, Pegasus dIrr 6.0, Sextans A 4.0 deg. The inner 2 x Holmberg radius of each host is masked (host's own stars).
- Extinction: cells with E(B-V) > 0.30 excluded (raised from 0.15 before any star map was made, because SFD E(B-V) at NGC 6822 is 0.23).
- Per-host catalogue and colour, set from coverage statistics only (fraction of PSF sources with depth > 0 within 1.5 deg):
  - NGC 6822: LS DR10 has g 7%, r 0% -> use DELVE DR2 (r, i; r90% 22.65, i90% 22.0); colour r-i.
  - IC 1613: LS DR10 g, r (median r 5-sigma ~25.1).
  - WLM: LS DR10 r only 34% -> g and i (both 99%); colour g-i.
  - Leo A, Sextans A, Pegasus dIrr: LS DR10 g, r (r 5-sigma ~24.2-25.8).

## 4. Frozen detection rules (proposed)
1. **Star selection:** PSF-type sources, from 0.2 mag brighter than the expected TRGB down to the 90% completeness limit of the field (extinction corrected), colour inside a metal-poor RGB box (PARSEC 12 Gyr, [Fe/H] -1.5 to -2.2) shifted to the host distance +/- 0.3 mag. Gaia DR4 sources with parallax > 3 sigma are removed.
2. **Matched filter:** density maps smoothed with Plummer kernels of r_h = 0.5', 1', 2'. Local background from a 10'-30' annulus.
3. **Detection:** Plummer maximum-likelihood TS >= 25 (5 sigma) at any kernel size.
4. **Null vetoes:** the same position must NOT show an excess in (a) an off-RGB colour window (redder and bluer by 0.6 mag; background galaxy clusters show up here), (b) extended (EXP/REX) galaxies at z_phot 0.2-1.0, or (c) a LS DR10 depth or mask edge.
5. **Diffuse light:** a candidate must also show diffuse light at >= 3 sigma in g+r+z coadds, OR an RGB TS >= 36 if no diffuse light is detected.
6. **By-eye check:** mandatory, on fixed-stretch g/r/z cutouts. Classes: dwarf-like, background group, cirrus, bright-star artefact, foreground clump, edge. Graded blind to the TS (random order).

## 5. Controls
- **Positive (blind recovery):** known dwarfs in the same data and depth: Pisces VII / Tri III (M33), Antlia B, Leo P, Pegasus W, Donatiello I, Andromeda dwarfs at 0.7-1 Mpc inside the LS footprint. Pass condition: >= 80% of known dwarfs with M_V < -7 recovered. (VERIFY list in LVDB.)
- **Injection:** 500 artificial dwarfs (M_V -5 to -9, r_h 50-500 pc, at the host distance) injected as catalogue stars into the real fields. This gives completeness vs M_V and r_h.
- **Null:** the same pipeline on 50 random fields at the same latitude and depth, and on each field rotated 90/180/270 deg. False-alarm rate per deg2 is stated.

## 6. Prior-claim gate (any failed lookup = UNCHECKED = no discovery label)
LVDB (Pace), Karachentsev UNGC / LVG, NED, SIMBAD, HyperLEDA, ELVES catalogue, DELVE / MADCASH papers, Skydex llms.txt, OpenAlex + arXiv + Zenodo by position (5') and by every identifier. Each lookup must hit a known control object first.

## 7. Claim labels
- **Candidate:** passes rules 1-6 and the gate. No distance yet; association with the host is an assumption.
- **Not claimed:** anything known, anything that fails a veto, or anything with an UNCHECKED lookup.
- A TRGB distance needs deeper data (HSC, HST); we state that.

## 8. Expected yield (stated in advance)
0-2 candidates. A null with stated completeness (M_V, r_h) is a publishable result.

## 9. Open questions for the user
1. Host list: all six isolated dwarfs plus the M33 outskirts, or start with 2-3?
2. Include a separate diffuse-only (unresolved) LSB search beyond 2 Mpc? (Lower odds; Stellar Stream Legacy Survey and Euclid entries cover much of it.)
3. Downloads: about 1-5 GB of LS DR10 catalogue rows to local storage. OK? (Approved.)
