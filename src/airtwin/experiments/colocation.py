"""Real drift between two co-location campaigns, with no drift injected.

Low-cost units stand next to a reference monitor in a first campaign, are deployed at their
own sites for months with no reference, and stand next to the reference again in a second
campaign. The protocol, fixed before any result was seen:

1. Each unit is calibrated once on the first campaign: ``reference = a*raw + b*T + c*RH + d``
   by least squares on hourly pairs (its own temperature and humidity).
2. The twin watches the calibrated network through the deployment, with no reference. Its
   models train on the first ``training_hours`` of the deployment.
3. At the second campaign the reference shows how far each unit's calibration has moved:
   ``change = sum(calibrated) / sum(reference) - 1`` over hours with a usable reference. A unit
   drifted when ``|change|`` is at least ``tolerance``.
4. The twin flagged a unit when it still applied a correction to it at the end of the
   deployment. Flags against labels give precision, recall, F1 and accuracy.
5. The error against the reference in the second campaign is compared for the one-time
   calibration and for the same calibration with the twin's last correction applied.

The anchor option (v4, 2026-12-15) was added after the first SensEURCity results showed that a
shift shared by the whole network is invisible to a twin that compares neighbours. Its rule was
fixed before it was run: every hour, the anchor of a unit is the median of the reference values
recorded in the same city by monitors other than its own co-located one (units standing at a
monitoring station, or monitor rows with no sensor). When the anchor covers at least
``min_anchor_coverage`` of the deployment hours, the twin predicts each unit from its anchor,
its weather and the time of day instead of from its neighbours; otherwise it runs unchanged.
"""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace

import numpy as np
import pandas as pd

from airtwin.config import Config, TargetSpec
from airtwin.experiments.metrics import mae, r2, rmse, share_correct
from airtwin.stream.memory_stream import SITE, TIMESTAMP, MemoryStream
from airtwin.twin.engine import EventKind, TwinEngine
from airtwin.twin.state import SensorKey

WEATHER = ("temperature", "humidity")
UNIT = "unit"
ANCHOR = "anchor"


@dataclass(frozen=True)
class ColocationSettings:
    """Fixed rules of the co-location protocol."""

    tolerance: float = 0.20  # the calibration moved by at least 20%
    min_level: float = 5.0  # reference hours below this are left out of the change
    min_pairs: int = 168  # a campaign needs one week of paired hours
    min_coverage: float = 0.5  # a unit must report half of the deployment hours
    training_hours: int = 720  # the twin's models train on the first 30 days of deployment
    accuracy_relative: float = 0.25
    accuracy_absolute: float = 5.0
    anchor: bool = False  # predict each unit from the other reference monitors of its city
    min_anchor_coverage: float = 0.5  # share of deployment hours the anchor must cover


@dataclass(frozen=True)
class Campaigns:
    """When one unit stood at the reference, was deployed, and stood at the reference again."""

    first: tuple[pd.Timestamp, pd.Timestamp]
    deployment: tuple[pd.Timestamp, pd.Timestamp]
    second: tuple[pd.Timestamp, pd.Timestamp]


def _parse_times(column: pd.Series) -> pd.Series:
    """UTC times; a three-digit hour such as ``T011:00`` (a typo in the source) reads as 11."""
    text = column.astype("string").str.replace(r"T0(\d\d):", r"T\1:", regex=True)
    return pd.to_datetime(text, utc=True, errors="coerce")


def read_campaigns(dates: pd.DataFrame) -> dict[str, Campaigns]:
    """Campaign dates per unit from a SensEURCity ``metadata_dates`` table."""
    names = {
        "first": ("First_Col_Start", "First_Col_End"),
        "deployment": ("Deployment_Start", "Deployment_End"),
        "second": ("Second_Col_Start", "Second_Col_End"),
    }
    parsed = {
        part: (
            _parse_times(dates[start]),
            _parse_times(dates[end]),
        )
        for part, (start, end) in names.items()
    }
    out: dict[str, Campaigns] = {}
    for i, unit in enumerate(dates["ASEs"].astype(str).str.strip()):
        spans: dict[str, tuple[pd.Timestamp, pd.Timestamp]] = {}
        for part, (starts, ends) in parsed.items():
            a, b = starts.iloc[i], ends.iloc[i]
            if not (pd.notna(a) and pd.notna(b) and b > a):
                break
            spans[part] = (pd.Timestamp(a), pd.Timestamp(b))
        else:
            out[unit] = Campaigns(spans["first"], spans["deployment"], spans["second"])
    return out


def _between(times: pd.Series, span: tuple[pd.Timestamp, pd.Timestamp]) -> pd.Series:
    return (times >= span[0]) & (times <= span[1])


def fit_calibration(part: pd.DataFrame, raw: str, reference: str) -> np.ndarray | None:
    """Least-squares coefficients of ``reference ~ raw + temperature + humidity + 1``."""
    columns = [raw, *WEATHER]
    ok = part[[*columns, reference]].notna().all(axis=1).to_numpy()
    if ok.sum() < 2 * len(columns) + 2:
        return None
    design = np.column_stack([part[columns].to_numpy(float)[ok], np.ones(ok.sum())])
    coefficients, *_ = np.linalg.lstsq(design, part[reference].to_numpy(float)[ok], rcond=None)
    return np.asarray(coefficients)


def apply_calibration(part: pd.DataFrame, raw: str, coefficients: np.ndarray) -> np.ndarray:
    """Calibrated values of one unit; missing where any input is missing."""
    design = np.column_stack([part[[raw, *WEATHER]].to_numpy(float), np.ones(len(part))])
    return np.asarray(design @ coefficients, dtype=float)


def calibration_change(estimate: np.ndarray, reference: np.ndarray, min_level: float) -> float:
    """``sum(estimate) / sum(reference) - 1`` over hours with a usable reference."""
    ok = np.isfinite(estimate) & np.isfinite(reference) & (reference >= min_level)
    total = float(reference[ok].sum())
    return float(estimate[ok].sum()) / total - 1.0 if ok.any() and total > 0 else math.nan


def confusion(flags: Sequence[bool], labels: Sequence[bool]) -> dict[str, float]:
    """Counts and precision, recall, F1 and accuracy of unit flags against drift labels."""
    f, y = np.asarray(flags, bool), np.asarray(labels, bool)
    tp, fp = int((f & y).sum()), int((f & ~y).sum())
    fn, tn = int((~f & y).sum()), int((~f & ~y).sum())
    precision = tp / (tp + fp) if tp + fp else math.nan
    recall = tp / (tp + fn) if tp + fn else math.nan
    f1 = 2 * tp / (2 * tp + fp + fn) if tp + fp + fn else math.nan
    accuracy = (tp + tn) / len(f) if len(f) else math.nan
    return {
        "units": len(f),
        "drifted": int(y.sum()),
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tn": tn,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "accuracy": accuracy,
    }


def anchor_values(hourly: pd.DataFrame, reference: str, units: Sequence[str]) -> pd.DataFrame:
    """Per hour and unit: the median reference of the city's other monitors.

    Rows are hours (UTC without zone), columns are units. A unit's own co-located reference is
    left out, so a unit standing at a monitoring station is not anchored on itself.
    """
    recorded = hourly.loc[hourly[reference].notna(), [TIMESTAMP, UNIT, reference]]
    sources = pd.DataFrame(
        {
            TIMESTAMP: pd.to_datetime(recorded[TIMESTAMP], utc=True)
            .dt.tz_localize(None)
            .astype("datetime64[ns]"),
            UNIT: recorded[UNIT].astype(str),
            reference: recorded[reference].astype(float),
        }
    ).pivot_table(index=TIMESTAMP, columns=UNIT, values=reference, aggfunc="mean")
    return pd.DataFrame(
        {u: sources.drop(columns=u, errors="ignore").median(axis=1) for u in units},
        index=sources.index,
    )


def _add_anchor(
    long: pd.DataFrame, anchors: pd.DataFrame, pollutant: str, min_coverage: float
) -> pd.DataFrame | None:
    """``long`` with an ``anchor`` column, or None when the anchor covers too few unit-hours."""
    melted = anchors.rename_axis(TIMESTAMP).reset_index()
    melted = melted.melt(id_vars=TIMESTAMP, var_name=SITE, value_name=ANCHOR)
    key = long[TIMESTAMP].astype("datetime64[ns]")
    joined = long.assign(_key=key).merge(
        melted.rename(columns={TIMESTAMP: "_key"}), on=["_key", SITE], how="left"
    )
    deployed = joined[pollutant].notna()
    if not deployed.any() or joined.loc[deployed, ANCHOR].notna().mean() < min_coverage:
        return None
    return joined.drop(columns="_key")


def run_city(
    cfg: Config,
    hourly: pd.DataFrame,
    campaigns: Mapping[str, Campaigns],
    pollutant: str,
    settings: ColocationSettings,
) -> pd.DataFrame:
    """One row per usable unit of one city and pollutant, with its label, flag and errors.

    ``hourly`` has one row per unit and hour: ``timestamp``, ``unit``, the raw ``pollutant``
    signal, ``temperature``, ``humidity`` and the co-located reference ``ref_<pollutant>``.
    """
    reference = f"ref_{pollutant}"
    hourly = hourly.assign(timestamp=pd.to_datetime(hourly["timestamp"], utc=True))
    usable: dict[str, tuple[np.ndarray, pd.DataFrame, pd.DataFrame]] = {}
    for unit, part in hourly.groupby(UNIT):
        dates = campaigns.get(str(unit))
        if dates is None or reference not in part or pollutant not in part:
            continue
        part = part.sort_values(TIMESTAMP)
        first = part[_between(part[TIMESTAMP], dates.first)]
        second = part[_between(part[TIMESTAMP], dates.second)]
        deployed = part[_between(part[TIMESTAMP], dates.deployment)]
        pairs = [int(p[[pollutant, reference]].notna().all(axis=1).sum()) for p in (first, second)]
        span_hours = (dates.deployment[1] - dates.deployment[0]) / pd.Timedelta(hours=1)
        coverage = deployed[pollutant].notna().sum() / max(span_hours, 1.0)
        if min(pairs) < settings.min_pairs or coverage < settings.min_coverage:
            continue
        coefficients = fit_calibration(first, pollutant, reference)
        if coefficients is None:
            continue
        usable[str(unit)] = (coefficients, deployed, second)
    if len(usable) < 3:
        return pd.DataFrame()
    units = sorted(usable)
    frames = []
    for unit in units:
        coefficients, deployed, _ = usable[unit]
        frames.append(
            pd.DataFrame(
                {
                    TIMESTAMP: deployed[TIMESTAMP].dt.tz_localize(None).to_numpy(),
                    SITE: unit,
                    pollutant: apply_calibration(deployed, pollutant, coefficients),
                    "temperature": deployed["temperature"].to_numpy(float),
                    "humidity": deployed["humidity"].to_numpy(float),
                }
            )
        )
    long = pd.concat(frames, ignore_index=True).drop_duplicates([TIMESTAMP, SITE])
    grid = pd.MultiIndex.from_product(
        [pd.date_range(long[TIMESTAMP].min(), long[TIMESTAMP].max(), freq="h"), units],
        names=[TIMESTAMP, SITE],
    )
    long = long.set_index([TIMESTAMP, SITE]).reindex(grid).reset_index()
    columns = [pollutant, *WEATHER]
    target = TargetSpec(settings.training_hours, (pollutant,), WEATHER, (), True, True, False, True)
    anchored = None
    if settings.anchor:
        anchors = anchor_values(hourly, reference, units)
        anchored = _add_anchor(long, anchors, pollutant, settings.min_anchor_coverage)
    if anchored is not None:
        # the neighbours share a drift of the whole network, so the anchor replaces them
        long, columns = anchored, [*columns, ANCHOR]
        target = replace(target, reference=(ANCHOR,), use_neighbours=False, use_reference=True)
    engine = TwinEngine(cfg.twin, target, units)
    heals = dict.fromkeys(units, 0)
    for tick in MemoryStream(long, columns):
        for event in engine.step(tick).events:
            if event.kind is EventKind.HEAL and event.key is not None:
                heals[event.key.site] += 1
    rows = []
    for unit in units:
        coefficients, _, second = usable[unit]
        truth = second[reference].to_numpy(float)
        one_time = apply_calibration(second, pollutant, coefficients)
        correction = engine.correction(SensorKey(unit, pollutant))
        selfheal = (one_time - correction.offset) / correction.gain
        change = calibration_change(one_time, truth, settings.min_level)
        row: dict[str, object] = {
            UNIT: unit,
            "pollutant": pollutant,
            "change": change,
            "drifted": bool(abs(change) >= settings.tolerance),
            "flagged": not correction.is_identity,
            "anchored": anchored is not None,
            "heals": heals[unit],
            "gain": correction.gain,
            "offset": correction.offset,
            "hours": int((np.isfinite(one_time) & np.isfinite(truth)).sum()),
        }
        for method, estimate in (("one_time", one_time), ("selfheal", selfheal)):
            row[f"rmse_{method}"] = rmse(estimate, truth)
            row[f"mae_{method}"] = mae(estimate, truth)
            row[f"r2_{method}"] = r2(estimate, truth)
            row[f"correct_{method}"] = share_correct(
                estimate, truth, settings.accuracy_relative, settings.accuracy_absolute
            )
        rows.append(row)
    return pd.DataFrame(rows)


def summarise(units: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Detection scores and mean errors per city and pollutant, and over everything."""
    pairs = units[["city", "pollutant"]].drop_duplicates().itertuples(index=False)
    groups: list[tuple[str, str, pd.DataFrame]] = [
        (str(city), str(pollutant), units[(units.city == city) & (units.pollutant == pollutant)])
        for city, pollutant in pairs
    ]
    groups.append(("all", "all", units))
    detection: list[dict[str, object]] = []
    errors: list[dict[str, object]] = []
    for city, pollutant, group in groups:
        detection.append(
            {
                "city": city,
                "pollutant": pollutant,
                **confusion(group.flagged.tolist(), group.drifted.tolist()),
            }
        )
        for scope, part in (("all", group), ("drifted", group[group.drifted])):
            for method in ("one_time", "selfheal"):
                errors.append(
                    {
                        "city": city,
                        "pollutant": pollutant,
                        "scope": scope,
                        "method": method,
                        "units": len(part),
                        "rmse": float(part[f"rmse_{method}"].mean()),
                        "mae": float(part[f"mae_{method}"].mean()),
                        "r2": float(part[f"r2_{method}"].mean()),
                        "correct": float(part[f"correct_{method}"].mean()),
                    }
                )
    return {"detection": pd.DataFrame(detection), "errors": pd.DataFrame(errors)}
