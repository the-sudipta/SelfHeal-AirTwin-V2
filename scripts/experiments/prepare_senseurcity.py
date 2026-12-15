"""Cut the SensEURCity archive down to hourly tables of the columns the real-drift test uses.

Usage: ``python prepare_senseurcity.py ARCHIVE OUT_DIR``. For every AirSensEUR unit, the minute
records are averaged per hour: the low-cost PM2.5, NO2, O3 and NO signals, temperature and
humidity, the unit's location, and the co-located reference values that the dataset merges
into each record while the unit stands at a monitoring station. Writes one gzipped CSV per
city, the metadata files unchanged, and a per-unit summary of where the unit stood and how
many hours have a reference.
"""

from __future__ import annotations

import io
import sys
import zipfile
from pathlib import Path

import pandas as pd

SENSOR = {
    "OPCN3PM25": "pm25",
    "NO2_B43F_P1": "no2",
    "OX_A431_P1": "ox",
    "NO_B4_P1": "no",
    "SHT31TE": "temperature",
    "SHT31HE": "humidity",
}
REFERENCE = {"Ref.PM2.5": "ref_pm25", "Ref.NO2": "ref_no2", "Ref.O3": "ref_o3", "Ref.NO": "ref_no"}
FLAGS = {
    "OPCN3PM25_flag": "pm25_flag",
    "NO2_B43F_P1_flag": "no2_flag",
    "OX_A431_P1_flag": "ox_flag",
}
MIN_MINUTES = 30  # an hour needs at least half of its minutes


def _most_frequent(values: pd.Series) -> str:
    """The most frequent non-missing value, or an empty string."""
    modes = values.dropna().mode()
    return str(modes.iat[0]) if len(modes) else ""


def hourly(raw: bytes, unit: str, city: str) -> pd.DataFrame:
    """Hourly means of one unit's minute records, with its most frequent location."""
    head = pd.read_csv(io.BytesIO(raw), nrows=0).columns
    wanted = ["date", "Location.ID", *SENSOR, *REFERENCE, *FLAGS]
    frame = pd.read_csv(
        io.BytesIO(raw),
        usecols=[c for c in wanted if c in head],
        low_memory=False,
    )
    frame["date"] = pd.to_datetime(frame["date"], utc=True, errors="coerce")
    frame = frame.dropna(subset=["date"])
    frame["hour"] = frame["date"].dt.floor("h")
    values = [c for c in [*SENSOR, *REFERENCE, *FLAGS] if c in frame]
    for column in values:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")
    grouped = frame.groupby("hour")
    out = grouped[values].mean()
    counts = grouped[values].count()
    for column in [*SENSOR, *REFERENCE]:
        if column in out:
            out.loc[counts[column] < MIN_MINUTES, column] = float("nan")
    out["location"] = grouped["Location.ID"].agg(_most_frequent)
    out = out.rename(columns={**SENSOR, **REFERENCE, **FLAGS})
    out.insert(0, "unit", unit)
    out.insert(0, "city", city)
    return out.reset_index().rename(columns={"hour": "timestamp"})


def main(archive: Path, out: Path) -> int:
    """Write the hourly tables, the metadata and the per-unit summary."""
    out.mkdir(parents=True, exist_ok=True)
    tables: dict[str, list[pd.DataFrame]] = {}
    with zipfile.ZipFile(archive) as zf:
        for info in zf.infolist():
            name = info.filename
            if name.startswith("metadata/") and name.endswith(".csv"):
                (out / Path(name).name).write_bytes(zf.read(info))
                continue
            stem = Path(name).stem
            if not name.startswith("dataset/") or "_REF_" in stem or "_" not in stem:
                continue
            city, unit = stem.split("_", 1)
            table = hourly(zf.read(info), unit, city)
            tables.setdefault(city, []).append(table)
            print(f"{city} {unit}: {len(table)} hours", flush=True)
    rows = []
    for city, parts in tables.items():
        frame = pd.concat(parts, ignore_index=True)
        frame.to_csv(out / f"senseurcity_hourly_{city}.csv.gz", index=False)
        for (unit, location), part in frame.groupby(["unit", "location"]):
            rows.append(
                {
                    "city": city,
                    "unit": unit,
                    "location": location,
                    "first": part.timestamp.min(),
                    "last": part.timestamp.max(),
                    "hours": len(part),
                    **{
                        f"{name}_hours": int(part[name].notna().sum()) if name in part else 0
                        for name in ("pm25", "no2", "ref_pm25", "ref_no2", "ref_o3")
                    },
                }
            )
    summary = pd.DataFrame(rows).sort_values(["city", "unit", "first"])
    summary.to_csv(out / "unit_locations.csv", index=False)
    print(summary.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2])))
