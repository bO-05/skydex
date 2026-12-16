"""Check the A1 data tables without third-party packages or network access.

This inexpensive check reads the published values. To calculate new orbits and
forecast errors from the observed directions, run refit.py with the JPL kernels.
"""

import csv
import math
from datetime import UTC, date, datetime
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
J2000 = datetime(2000, 1, 1, 12, tzinfo=UTC)
FORECAST_COLUMNS = ("base_arcsec", "with_2004_arcsec", "omit_765426_arcsec")
Row = dict[str, str]


def require(condition: bool, message: str) -> None:
    """Keep checks active under python -O."""
    if not condition:
        raise ValueError(message)


def read_csv(name: str) -> list[Row]:
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def sexagesimal(field: str) -> float:
    """Convert an unsigned hours or degrees field to decimal units."""
    whole, minutes, seconds = map(float, field.split())
    require(0 <= minutes < 60 and 0 <= seconds < 60, f"Invalid angle {field!r}")
    return whole + minutes / 60 + seconds / 3600


def check_mpc(row: Row, line: str, number: int) -> None:
    """Independently decode an 80-column optical record and check the CSV row."""
    label = f"itf.mpc line {number}"
    require(len(line) == 80, f"{label} must have 80 columns")
    require(
        line[:12].strip() == row["tracklet"] and line[77:] == row["station"],
        f"{label} has a different identifier or station",
    )
    year, month, day = line[15:32].split()
    first = date(int(year), int(month), 1)
    jd = 2451544.5 + (first - J2000.date()).days + float(day) - 1
    ra = 15 * sexagesimal(line[32:44])
    require(line[44] in "+-", f"{label} lacks a declination sign")
    dec = (-1 if line[44] == "-" else 1) * sexagesimal(line[45:56])
    for column, decoded in (("jd_utc", jd), ("ra_deg", ra), ("dec_deg", dec)):
        require(abs(decoded - float(row[column])) < 1e-8, f"{label} disagrees on {column}")


def check_positions() -> tuple[list[Row], list[Row]]:
    """Return the MPC and CFHT samples after matching epochs and identifiers."""
    rows = read_csv("positions.csv")
    records = (HERE / "itf.mpc").read_text(encoding="ascii").splitlines()
    stations = {line[:3] for line in (HERE / "stations.txt").read_text().splitlines()}
    require(
        len(rows) == 41 and len({float(r["jd_utc"]) for r in rows}) == 41,
        "Expected 41 distinct observation times",
    )
    require(
        len(stations) == 6 and {r["station"] for r in rows} == stations,
        "Station codes disagree with stations.txt",
    )
    for i, row in enumerate(rows, 2):
        label = f"positions.csv line {i}"
        require(bool(row["tracklet"]) != bool(row["exposure"]), f"{label} needs one source ID")
        utc = datetime.fromisoformat(row["utc"].replace("Z", "+00:00"))
        seconds = (float(row["jd_utc"]) - 2451545.0) * 86400
        # The readable timestamps are rounded to the nearest millisecond.
        require(
            abs((utc - J2000).total_seconds() - seconds) < 0.0006,
            f"{label} has inconsistent UTC and Julian dates",
        )
        for prefix in ("", "peak_") if row["exposure"] else ("",):
            ra, dec = float(row[prefix + "ra_deg"]), float(row[prefix + "dec_deg"])
            require(0 <= ra < 360 and -90 <= dec <= 90, f"{label} has invalid coordinates")

    mpc = [r for r in rows if r["tracklet"]]
    cfht = [r for r in rows if r["exposure"]]
    require(
        len(records) == len(mpc) == 35 and len({r["tracklet"] for r in mpc}) == 10,
        "Expected 35 MPC records in ten tracks",
    )
    for i, (row, line) in enumerate(zip(mpc, records, strict=True), 1):
        check_mpc(row, line, i)
    require(
        len(cfht) == len({r["exposure"] for r in cfht}) == 6
        and all(r["station"] == "T14" for r in cfht),
        "Expected six CFHT exposures",
    )
    for night in ("2004-10-04", "2004-10-13"):
        require(sum(r["utc"].startswith(night) for r in cfht) == 3, f"Check {night}")
    for row in cfht:
        for column in ("itf_prediction_offset_arcsec", "injection_p68_arcsec"):
            value = float(row[column])
            require(
                math.isfinite(value) and value >= 0, f"Invalid {column} for {row['exposure']}"
            )
    return mpc, cfht


def rms(values: list[float]) -> float:
    """Root mean square of radial sky separations, one per exposure."""
    return math.sqrt(math.fsum(v * v for v in values) / len(values))


def check_forecasts(mpc: list[Row]) -> None:
    """Match every held-out row by epoch, tracklet and station before comparing errors."""
    forecasts = read_csv("forecast.csv")
    test = [r for r in mpc if r["utc"][:4] in {"2025", "2026"}]

    def key(row: Row) -> tuple[float, str, str]:
        return float(row["jd_utc"]), row["tracklet"], row["station"]

    require(
        len(test) == 14
        and len({r["utc"][:10] for r in test}) == 4
        and list(map(key, forecasts)) == list(map(key, test)),
        "Forecast rows do not match the four withheld nights",
    )
    series = [[float(r[c]) for r in forecasts] for c in FORECAST_COLUMNS]
    require(
        all(math.isfinite(x) and x >= 0 for errors in series for x in errors),
        "Expected finite, nonnegative angular errors",
    )
    baseline, extended, _ = series
    improved = sum(b < a for a, b in zip(baseline, extended, strict=True))
    values = [rms(errors) for errors in series]
    print("Forecast RMS in arcseconds (baseline, add 2004, omit 765426)", *values)
    print(f"Improved {improved} of {len(test)} predictions")
    print(f"Best baseline {min(baseline):.6f}″, worst extended {max(extended):.6f}″")
    require(
        [round(x, 3) for x in values] == [3.221, 0.155, 0.162],
        "Forecast RMS differs from the report",
    )
    require(
        improved == 14
        and round(min(baseline), 3) == 1.043
        and round(max(extended), 3) == 0.273,
        "Check the reported prediction comparison",
    )


def check_family() -> None:
    """Check coverage of the sensitivity table without repeating the integrations."""
    rows = read_csv("vesta.csv")
    expected = set(
        product(
            (24, 35, 65), (64, 96), ("full", "early", "middle", "late"), ("planet", "fixed")
        )
    )
    keys = {
        (int(r["fit_size"]), int(r["steps_per_year"]), r["window"], r["filter"]) for r in rows
    }
    require(keys == expected and len(rows) == len(keys), "Incomplete or repeated Vesta trials")
    for row in rows:
        require(
            0 <= float(row["nearest_m_per_s"]) <= 35 and int(row["links_at_35_m_per_s"]) > 0,
            "A trial lacks a Vesta family link at 35 m/s",
        )
    print(f"All {len(rows)} related trials have a Vesta family link at 35 m/s")


def main() -> None:
    mpc, cfht = check_positions()
    print("Matched 35 MPC records in ten tracks and identified six CFHT exposures")
    offsets = [float(r["itf_prediction_offset_arcsec"]) for r in cfht]
    print(f"CFHT offsets from the ten-night orbit, RMS {rms(offsets):.6f}″")
    require(max(offsets) < 0.4 and round(rms(offsets), 3) == 0.180, "Check the CFHT offsets")
    check_forecasts(mpc)
    check_family()


if __name__ == "__main__":
    main()
