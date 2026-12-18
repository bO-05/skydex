#!/usr/bin/env python3
"""Summarize the 13 uncatalogued wide-binary companion candidates."""
import csv
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    rows = list(csv.DictReader((HERE / "companion_candidates.csv").open()))
    clean = [r for r in rows if r["tier"] == "clean"]
    flagged = [r for r in rows if r["tier"] != "clean"]
    print(f"total {len(rows)}: clean {len(clean)}, flagged {len(flagged)}")
    print("clean candidates:")
    for r in clean:
        print(
            f"  {r['origin']:14s} {r['wave']:9s} Gaia DR4 {r['third_sid']} "
            f"G={r['G']} sep={r['sep_AU']} AU vrel/vesc={r['bound_ratio']} "
            f"RUWE={r['ruwe']} AEN={r['aen']}"
        )
    print("flagged candidates:")
    for r in flagged:
        print(
            f"  {r['origin']:28s} {r['wave']:9s} Gaia DR4 {r['third_sid']} "
            f"G={r['G']} sep={r['sep_AU']} AU vrel/vesc={r['bound_ratio']} "
            f"RUWE={r['ruwe']} AEN={r['aen']}"
        )


if __name__ == "__main__":
    main()
