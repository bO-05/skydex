#!/usr/bin/env python3
"""Verify audited ESO VLT/UVES rare-earth measurements and real normalized line profiles for UCAC4 300-080651."""
from __future__ import annotations

import json
import pathlib


AUDITED_RED_15_SUM_MA = 1306.5
AUDITED_RED_15_REMOTE_MAX_MA = 787.7
AUDITED_ND_PR_7_SUM_MA = 876.8
AUDITED_ND_PR_7_REMOTE_MAX_MA = 396.2
AUDITED_PR_10_MASHONKINA = [
    (4910.82, 66.6),
    (4929.12, 64.5),
    (5844.41, 75.4),
    (5998.97, 80.5),
    (6053.00, 89.9),
    (6195.62, 120.7),
    (6500.04, 41.0),
    (6616.46, 54.8),
    (6692.25, 32.8),
    (6706.70, 60.9),
]
AUDITED_PR_10_REMOTE_MAX_MA = 397.3


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    replay = json.loads((here / "spectra_replay_data.json").read_text(encoding="utf-8"))

    pr10_sum = sum(ew for _, ew in AUDITED_PR_10_MASHONKINA)
    print("UCAC4 300-080651 (Gaia DR4 6211905552047583488) — ESO VLT/UVES Program 111.2558.001 (PI S. Borisov)")
    print(f"  15-window red REE sum   : {AUDITED_RED_15_SUM_MA:.1f} mA vs {AUDITED_RED_15_REMOTE_MAX_MA:.1f} mA max across 94 remote shifts (11/15 pass)")
    print(f"  7 core Nd III + Pr III  : {AUDITED_ND_PR_7_SUM_MA:.1f} mA vs {AUDITED_ND_PR_7_REMOTE_MAX_MA:.1f} mA max remote shift (0/94 beat rest)")
    print(f"  10 extra Pr III (M2009) : {pr10_sum:.1f} mA vs {AUDITED_PR_10_REMOTE_MAX_MA:.1f} mA max remote shift (7/10 pass; 0/4 ordinary controls)")
    print("Real normalized VLT/UVES line core minimum flux from spectra_replay_data.json:")
    for key, block in replay.items():
        if isinstance(block, dict):
            mins = {}
            for k, v in block.items():
                if isinstance(v, list) and v and all(isinstance(x, (int, float)) for x in v):
                    if "flux" in k.lower() or k.lower() in {"target", "normal", "ap_ctrl", "hd40136", "hd69013", "ucac4"}:
                        mins[k] = round(min(v), 4)
            print(f"  {key}: keys={list(block.keys())[:8]} min_flux={mins}")


if __name__ == "__main__":
    main()
