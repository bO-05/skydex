# Frozen rules: timing of hot subdwarf binaries

Written 2026-12-15 before any timing was measured for this sample.

The rules are those of `pn-binaries/etv/PREREGISTRATION_ETV.md`, unchanged
(same code: `e03_timing.py`, `e04_models.py`), with two differences fixed now:

- Sample: all 382 hot subdwarf candidates that passed the two-survey frequency
  match (catalogued or not), at the Gaia frequency of that match.
- Data: Gaia DR4 G and ZTF g, r only. TESS is not downloaded for this sample.

Detection rule, shuffle test, split-sample check and the cyclic search are as
written there. With about 300 systems analysed, the expected number of false
period-change detections at p < 1e-3 is about 0.3; a detection is only claimed
after the per-survey consistency checks.
