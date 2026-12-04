"""Cut the transfer network out of the US EPA hourly PM2.5 files (done once; the result is kept).

The US Environmental Protection Agency publishes every hourly PM2.5 reading of its monitors
(parameter 88101) as one zip per year at https://aqs.epa.gov/aqsweb/airdata/. The agency
rebuilds these files from time to time, so their checksums change; the small network cut from
them is therefore kept in the repository (``data/transfer``) with its own SHA-256, and this
script records exactly how it was made.

Steps:

1. read only the columns needed, one chunk at a time (the yearly files are large);
2. keep the monitors of the chosen counties;
3. per site keep one instrument (the one with the most hours) and only sites that report at
   least ``min_coverage`` of all hours;
4. write one row per hour and site, in UTC, so daylight-saving changes do not create gaps.

Usage::

    python -m airtwin.data.transfer_network OUT.csv STATE COUNTY[,COUNTY...] YEAR_ZIP...
"""

from __future__ import annotations

import sys
from collections.abc import Sequence
from pathlib import Path

import pandas as pd

COLUMNS = ["State Code", "County Code", "Site Num", "POC", "Date GMT", "Time GMT"]
VALUE = "Sample Measurement"
CHUNK_ROWS = 500_000


def read_area(zips: Sequence[Path], state: str, counties: Sequence[str]) -> pd.DataFrame:
    """Every hourly reading of the chosen counties: site, instrument, time (UTC) and value."""
    parts = []
    for path in zips:
        for chunk in pd.read_csv(path, usecols=[*COLUMNS, VALUE], dtype=str, chunksize=CHUNK_ROWS):
            chunk = chunk[(chunk["State Code"] == state) & chunk["County Code"].isin(counties)]
            if chunk.empty:
                continue
            parts.append(
                pd.DataFrame(
                    {
                        "site": chunk["State Code"]
                        + "-"
                        + chunk["County Code"]
                        + "-"
                        + chunk["Site Num"],
                        "poc": chunk["POC"],
                        "timestamp": pd.to_datetime(chunk["Date GMT"] + " " + chunk["Time GMT"]),
                        "pm25": pd.to_numeric(chunk[VALUE], errors="coerce"),
                    }
                )
            )
    return pd.concat(parts, ignore_index=True)


def network(readings: pd.DataFrame, min_coverage: float) -> pd.DataFrame:
    """One instrument per site, well-covered sites only, on a full hourly grid."""
    counts = readings.groupby(["site", "poc"]).size().reset_index(name="hours")
    best = counts.sort_values(["site", "hours", "poc"]).groupby("site").tail(1)
    keep = readings.merge(best[["site", "poc"]], on=["site", "poc"])
    hours = pd.date_range(keep.timestamp.min(), keep.timestamp.max(), freq="h")
    coverage = keep.groupby("site").size() / len(hours)
    sites = sorted(coverage[coverage >= min_coverage].index)
    keep = keep[keep.site.isin(sites)].drop_duplicates(["site", "timestamp"])
    grid = pd.MultiIndex.from_product([hours, sites], names=["timestamp", "site"])
    out = keep.set_index(["timestamp", "site"])["pm25"].reindex(grid).reset_index()
    return out.sort_values(["timestamp", "site"], ignore_index=True)


def main(argv: Sequence[str]) -> int:
    """Command-line entry: write the network of one state's counties to a CSV file."""
    if len(argv) < 4:
        print(__doc__)
        return 2
    out, state, counties, *zips = argv
    readings = read_area([Path(z) for z in zips], state, counties.split(","))
    frame = network(readings, min_coverage=0.85)
    frame.to_csv(out, index=False, float_format="%.1f")
    print(f"{out}: {frame.site.nunique()} sites, {frame.timestamp.nunique()} hours")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
