# Frozen gates — Tidal28-new16 SED blue-excess impostor test (2026-12-17)
Written before any SED/photometry fetch for these 16. Nothing opened/submitted/pushed/contacted.
Sample: the 16 HEADLINE_CANDIDATE systems in results/hunt_tidal3/ledger.csv (ranks 41-80); combined with tidal12 = 28
(fresh pool B, Gaia DR4 NSS SB1 giants, TESS SAP ellipsoidal phase-locked).
No additions/substitutions after seeing SEDs. Candidates, never BH/NS claims.

## Reconciliation with prior 7 (results/hunt_tidal_sed, same day)
Identical test, no thresholds moved: same control locus file
(hunt_tidal_sed/locus.csv, 583 field giants, bins J-Ks 0.5-1.0, MAD sigma
0.068-0.140), same metrics, same verdict rules, same contamination rule,
same applicability corrections (hot primary Teff>6500 => INCONCLUSIVE_PRIMARY_HOT;
J-Ks outside 0.5-1.0 locus span => M1 not-done, verdict capped INCONCLUSIVE
unless UV flag fires uncontaminated). Prior-7 verdicts are NOT regraded;
they are carried as controls: stripped-impostor positive controls
6708608113131558912 / 353594628733465728 did NOT pass frozen flag, so
control rule carries over: no DARK_CONSISTENT / OPTICAL_ONLY_NO_EXCESS
headline claim from this test either; such rows downgrade to
INCONCLUSIVE_CONTROL_UNPROVEN. IMPOSTOR_FLAG kills remain valid (flag
threshold is absolute, prior canary 5262470153293287040 flagged via UV).
Overlap check: none of the 16 is in prior 7 or tidal12 (asserted).

## Photometry (positional cone only; DR4 source_id never queried in DR3)
Gaia DR3 G/BP/RP cone 10 arcsec (neighbour check), 2MASS J/H/Ks 3 arcsec,
AllWISE W1/W2 6 arcsec, GALEX AIS (ESA external.galex_ais) field cone
0.2 deg, match 6 arcsec, limit95 = 95th pct NUV in field. PS1 attempt
recorded, M3 not-done (no PS1 control locus, as prior). GALEX MIS not-done.
Dead/missing layer = not-done, never absence.
Contamination: any Gaia neighbour 3-10 arcsec with G < target G+5 flags
WISE/GALEX bands suspect; UV flag excluded if contaminated.

## Metrics / verdicts (frozen, verbatim from hunt_tidal_sed)
M1 resid_BP-RP = (BP-RP) - locus_median(J-Ks), interp in locus bins.
M2 NUV-G, GALEX SNR>=5 equiv e_nuv<=0.217 stated; lone giant NUV-G >~8.
IMPOSTOR_FLAG: resid<=-0.25 AND |z|>=4, OR NUV-G<=6.5 uncontaminated.
DARK_CONSISTENT (pre-control-rule): no flag, resid>-0.15, and
(NUV-G>8 detected OR field limit95-G>7.0 with no detection), uncontaminated.
OPTICAL_ONLY_NO_EXCESS: resid>-0.15, no NUV detection/limit.
Else INCONCLUSIVE (+ suffixes above).

## Essential bar
YES-as-kill if >=1 of 16 IMPOSTOR_FLAG (removes it from candidate list).
Dark-consistent strengthening cannot headline (control rule unproven).
Otherwise NO, flip = nearest system + exact gate + data that flips it
(one UV measurement per inconclusive system at NUV-G sensitivity >7).
No PR without Gilang lift + 1h spacing. Novelty already done in hunt_tidal2;
this test adds SED measurement only.
