"""Cut the AirHeritage archives down to hourly tables in the layout of the co-location test.

Usage: ``python prepare_airheritage.py FIXED_ZIP STATIONS_ZIP OUT_DIR``.

The seven fixed AirHeritage units (AQ101-AQ107, Portici, Italy) stood next to the ARPAC mobile
laboratory (LM02) three times and were deployed at their own sites in between. That gives two
before/after pairs per unit, written as two "cities":

- ``Portici1``: first campaign Feb-Mar 2021, deployment Apr-Jul 2021, second campaign Jul-Sep
  2021 (the laboratory was away from 27 Jul to 23 Aug, so those hours have no reference);
- ``Portici2``: first campaign Jul-Sep 2021, deployment Oct 2021-Mar 2022, second campaign
  Mar-Apr 2022. Units are written as ``AQ101-2`` and so on, so each pair has its own dates.

Sensor signals: NO2 is the working minus the auxiliary electrode (mV), PM2.5 the unit's own
reading; temperature and humidity come from the unit. The laboratory's values are merged into
a unit's rows only while the unit stood next to it. The fixed ARPAC stations NA09 and Portici
are added as monitor rows with no sensor values; the co-location test may use them as the
anchor. The Portici station's 2021 file is left out, because ARPAC marks an NO2 error in it.
Every choice here was fixed before any AirHeritage result was seen.
"""

from __future__ import annotations

import datetime
import io
import re
import sys
import zipfile
from pathlib import Path

import pandas as pd

MIN_RECORDS = 5  # an hour of a unit needs at least five records
MIN_MINUTES = 30  # an hour of the laboratory needs at least half of its minutes
LAB_FILE = "LM02_UTC+1_PM_fixed.csv"
LAB = {"NO2": "ref_no2", "PM2.5": "ref_pm25"}

# hours when the units stood next to the laboratory and it was there (UTC, end excluded)
COLOCATED = [
    ("2021-02-12", "2021-03-24"),
    ("2021-07-11", "2021-07-27"),
    ("2021-08-23", "2021-09-30"),
    ("2022-03-04", "2022-04-12"),
]
PAIRS = {
    "Portici1": (
        "",
        ("2021-02-12", "2021-03-24"),
        ("2021-04-23", "2021-07-10"),
        ("2021-07-11", "2021-09-30"),
    ),
    "Portici2": (
        "-2",
        ("2021-07-11", "2021-09-30"),
        ("2021-10-01", "2022-03-03"),
        ("2022-03-04", "2022-04-12"),
    ),
}
STATIONS = {"NA09": "ARPAC_NA09", "Portici": "ARPAC_Portici"}
SKIPPED_STATION_FILES = {"2021_Portici_RilevatoErroreNO2.xls"}
NO2_PPB_TO_UG = 1.91  # µg/m³ per ppb at 20 °C and 1013 hPa (EU reporting conditions)


def unit_hourly(raw: bytes) -> pd.DataFrame:
    """Hourly means of one fixed unit's NO2 and PM2.5 signals, temperature and humidity."""
    columns = [
        "utc",
        "station",
        "NO2_WE_mV",
        "NO2_AE_mV",
        "pm2_5_mg_m3",
        "temp_celsius",
        "humRelPercent",
    ]
    frame = pd.read_csv(io.BytesIO(raw), usecols=columns, low_memory=False)
    frame["timestamp"] = pd.to_datetime(frame["utc"], utc=True, errors="coerce").dt.floor("h")
    values = pd.DataFrame(
        {
            "timestamp": frame["timestamp"],
            "no2": frame["NO2_WE_mV"] - frame["NO2_AE_mV"],
            "pm25": frame["pm2_5_mg_m3"],
            "temperature": frame["temp_celsius"],
            "humidity": frame["humRelPercent"],
        }
    ).dropna(subset=["timestamp"])
    grouped = values.groupby("timestamp")
    means = grouped.mean()
    counts = grouped.count()
    return means.where(counts >= MIN_RECORDS).reset_index()


def lab_hourly(raw: bytes) -> pd.DataFrame:
    """Hourly means of the mobile laboratory's NO2 and PM2.5, in UTC."""
    frame = pd.read_csv(io.BytesIO(raw))
    frame["timestamp"] = pd.to_datetime(frame["DateTime"], utc=True, errors="coerce").dt.floor("h")
    values = frame.dropna(subset=["timestamp"])[["timestamp", *LAB]].rename(columns=LAB)
    grouped = values.groupby("timestamp")
    return grouped.mean().where(grouped.count() >= MIN_MINUTES).reset_index()


def _colocated(times: pd.Series) -> pd.Series:
    """True for hours when the units stood next to the laboratory."""
    inside = pd.Series(False, index=times.index)
    for start, end in COLOCATED:
        inside |= (times >= pd.Timestamp(start, tz="UTC")) & (times < pd.Timestamp(end, tz="UTC"))
    return inside


def _find_header(sheet: pd.DataFrame) -> int | None:
    """The first row with a cell naming NO2, taken as the header row."""
    for i in range(min(len(sheet), 40)):
        if any(re.search(r"NO2|NO 2|biossido", str(v), re.IGNORECASE) for v in sheet.iloc[i]):
            return i
    return None


def _as_duration(value: object) -> object:
    """An hour cell as something ``pd.to_timedelta`` reads: a duration, or text such as 01:00:00."""
    if isinstance(value, (pd.Timedelta, datetime.timedelta)):
        return value
    return str(value).strip()


def station_hourly(raw: bytes, name: str, log: list[str]) -> pd.DataFrame:
    """Hourly NO2 of one ARPAC station-year file in µg/m³ and UTC.

    ARPAC's "Dati" sheet has the day in the first column, the hour ending at that time
    ("01:00:00" to "24:00:00", local standard time, UTC+1) in the second, a row naming each
    pollutant and, two rows below, its unit. NO2 in ppb is converted with the EU factor at
    20 °C. The layout of every sheet goes to the log, so the parsing can be checked.
    """
    sheets = pd.read_excel(io.BytesIO(raw), sheet_name=None, header=None)
    found = []
    for sheet_name, sheet in sheets.items():
        log.append(f"## {name} / sheet {sheet_name}: {sheet.shape}")
        log.append(sheet.head(14).to_string(max_colwidth=24))
        header = _find_header(sheet)
        if header is None:
            continue
        names = [str(v).strip() for v in sheet.iloc[header]]
        no2 = next((i for i, v in enumerate(names) if v.upper() == "NO2"), None)
        if no2 is None:
            continue
        unit = str(sheet.iat[header + 2, no2]) if header + 2 < len(sheet) else ""
        factor = NO2_PPB_TO_UG if "ppb" in unit.lower() else 1.0
        body = sheet.iloc[header + 3 :]
        days = pd.to_datetime(body.iloc[:, 0], errors="coerce")
        ending = pd.to_timedelta(body.iloc[:, 1].map(_as_duration), errors="coerce")
        # a midnight read as 00:00 closes the day, like 24:00
        ending = ending.where(ending > pd.Timedelta(0), pd.Timedelta(hours=24))
        local_start = days + ending - pd.Timedelta(hours=1)
        times = (local_start - pd.Timedelta(hours=1)).dt.tz_localize("UTC")
        value = pd.to_numeric(body.iloc[:, no2], errors="coerce") * factor
        frame = pd.DataFrame({"timestamp": times, "ref_no2": value}).dropna()
        found.append(frame)
        log.append(
            f"parsed {name} / {sheet_name}: NO2 in {unit.strip()!r} (x{factor}), "
            f"{len(frame)} hours, {frame['timestamp'].min()} to {frame['timestamp'].max()}"
        )
    if not found:
        return pd.DataFrame(columns=["timestamp", "ref_no2"])
    return pd.concat(found).groupby("timestamp", as_index=False).mean()


def main(fixed_zip: Path, stations_zip: Path, out: Path) -> int:
    """Write the hourly tables, the campaign dates and a log of the station files."""
    out.mkdir(parents=True, exist_ok=True)
    log: list[str] = []
    with zipfile.ZipFile(stations_zip) as archive:
        lab_name = next(n for n in archive.namelist() if n.endswith(LAB_FILE))
        lab = lab_hourly(archive.read(lab_name))
        monitors = []
        for member in sorted(archive.namelist()):
            parts = member.split("/")
            if not member.endswith(".xls") or len(parts) < 3 or parts[-3] not in STATIONS:
                continue
            if parts[-1] in SKIPPED_STATION_FILES or parts[-1][:4] not in {"2021", "2022"}:
                log.append(f"skipped {member}")
                continue
            try:
                hourly = station_hourly(archive.read(member), member, log)
            except (ImportError, ValueError) as error:
                log.append(f"could not read {member}: {error}")
                print(f"could not read {member}: {error}", flush=True)
                continue
            monitors.append(hourly.assign(unit=STATIONS[parts[-3]]))
    stations = pd.concat(monitors, ignore_index=True) if monitors else pd.DataFrame()
    units = []
    with zipfile.ZipFile(fixed_zip) as archive:
        for member in sorted(archive.namelist()):
            match = re.search(r"(AQ10\d)_merged\.csv$", member)
            if match:
                units.append(unit_hourly(archive.read(member)).assign(unit=match.group(1)))
                print(f"{match.group(1)}: {len(units[-1])} hours", flush=True)
    sensors = pd.concat(units, ignore_index=True).merge(lab, on="timestamp", how="left")
    sensors.loc[~_colocated(sensors["timestamp"]), list(LAB.values())] = float("nan")
    dates = []
    for city, (suffix, first, deployment, second) in PAIRS.items():
        frame = pd.concat(
            [sensors.assign(unit=sensors["unit"] + suffix), stations], ignore_index=True
        )
        frame["city"] = city
        frame.sort_values(["unit", "timestamp"]).to_csv(
            out / f"airheritage_hourly_{city}.csv.gz", index=False
        )
        for unit in sorted(sensors["unit"].unique()):
            dates.append(
                {
                    "ASEs": unit + suffix,
                    "City": city,
                    "First_Col_Start": f"{first[0]}T00:00:00Z",
                    "First_Col_End": f"{first[1]}T00:00:00Z",
                    "Deployment_Start": f"{deployment[0]}T00:00:00Z",
                    "Deployment_End": f"{deployment[1]}T00:00:00Z",
                    "Second_Col_Start": f"{second[0]}T00:00:00Z",
                    "Second_Col_End": f"{second[1]}T00:00:00Z",
                }
            )
    pd.DataFrame(dates).to_csv(out / "metadata_dates.csv", index=False)
    (out / "stations_layout.txt").write_text("\n".join(log), encoding="utf-8")
    paired = sensors.dropna(subset=["ref_no2"]).groupby("unit").size()
    print("hours with a laboratory NO2 value per unit:", paired.to_dict())
    per_station = stations.groupby("unit").size().to_dict() if not stations.empty else {}
    print("hours per ARPAC station:", per_station)
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__, file=sys.stderr)
        raise SystemExit(2)
    raise SystemExit(main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])))
