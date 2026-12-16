"""Real drift between two co-location campaigns, with no drift injected.

Low-cost units stand next to a reference monitor in a first campaign, are deployed at their
own sites for months with no reference, and stand next to the reference again in a second
campaign. The rules are fixed in ``docs/real_drift_protocol.md`` (version 5):

1. Each unit is calibrated once on the first campaign by least squares on its own signal,
   temperature and humidity, with the Köhler growth term for PM2.5 and the oxidant signal for
   NO2 when the unit has it.
2. At the second campaign the reference shows how far each calibration has moved:
   ``change = sum(calibrated) / sum(reference) - 1`` over hours with a usable reference. A unit
   drifted when ``|change|`` is at least ``tolerance``.
3. Every method watches the deployment, with no reference at the units, and gives each unit a
   corrected value at the second campaign and, if it detects drift, a flag.
4. The case-aware twin (version 5) first decides which kind of drift it faces. With an anchor
   (the median reference of the city's other monitors), it measures how far each unit's level
   has moved against the anchor between the first and the last weeks of the deployment. When
   the median unit moved by at least ``tolerance``, the whole network drifted (case B) and each
   moved unit is corrected by its own move; otherwise the version 4 twin, which compares each
   unit with its neighbours, handles a single drifting unit (case A). Without an anchor
   (case C), the version 4 twin runs, and a unit whose weather has moved away from its
   calibration is flagged as needing recalibration.
5. Errors against the reference in the second campaign, the EU data quality objective, and
   flags against labels are reported for every method.
"""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

import numpy as np
import pandas as pd

from airtwin.config import Config, TargetSpec
from airtwin.experiments import colocation_methods as cm
from airtwin.experiments.metrics import mae, r2, rmse, share_correct
from airtwin.stream.memory_stream import SITE, TIMESTAMP, MemoryStream
from airtwin.twin.engine import TwinEngine
from airtwin.twin.state import SensorKey

WEATHER = cm.WEATHER
UNIT = "unit"
CAL = "calibrated"

# methods that give a corrected value, and methods that flag drift
ESTIMATES = ("one_time", "twin_v4", "twin_v5", "kalman", "consensus", "general", "importance")
FLAGS = ("twin_v4", "twin_v5", "kalman", "consensus", "ks_test", "flag_all", "flag_none")

# EU data quality objective for indicative measurements: limit value, objective, daily means
EU_OBJECTIVES: dict[str, tuple[float, float, bool]] = {
    "no2": (200.0, 0.25, False),
    "pm25": (30.0, 0.50, True),
}


@dataclass(frozen=True)
class ColocationSettings:
    """Fixed rules of the co-location protocol."""

    tolerance: float = 0.20  # the calibration moved by at least 20%
    min_level: float = 5.0  # reference hours below this are left out of the change
    min_pairs: int = 168  # a campaign needs one week of paired hours
    min_coverage: float = 0.5  # a unit must report half of the deployment hours
    training_hours: int = 720  # baseline window; the twin's models train on it
    late_hours: int = 672  # the last four weeks of the deployment
    min_window_hours: int = 48  # a window needs two days of paired hours
    accuracy_relative: float = 0.25
    accuracy_absolute: float = 5.0
    min_anchor_coverage: float = 0.5  # share of deployed unit-hours the anchor must cover
    ks_threshold: float = 0.30  # D'Elia et al. (2024)
    oxidant_share: float = 0.90  # the oxidant joins the NO2 calibration when this present
    importance_bins: int = 20
    weight_low: float = 0.1
    weight_high: float = 10.0
    min_daily_hours: int = 18


@dataclass(frozen=True)
class Campaigns:
    """When one unit stood at the reference, was deployed, and stood at the reference again."""

    first: tuple[pd.Timestamp, pd.Timestamp]
    deployment: tuple[pd.Timestamp, pd.Timestamp]
    second: tuple[pd.Timestamp, pd.Timestamp]


@dataclass(frozen=True)
class _Unit:
    """One usable unit: its campaigns, calibration and deployment series."""

    first: pd.DataFrame
    second: pd.DataFrame
    terms: tuple[str, ...]
    coefficients: np.ndarray
    deployed: pd.DataFrame  # naive UTC hours: calibrated, raw, temperature, humidity
    base: np.ndarray  # rows of ``deployed`` in the baseline window
    late: np.ndarray  # rows of ``deployed`` in the late window


def _parse_times(column: pd.Series) -> pd.Series:
    """UTC times; a three-digit hour such as ``T011:00`` (a typo in the source) reads as 11."""
    text = column.astype("string").str.replace(r"T0(\d\d):", r"T\1:", regex=True)
    return pd.to_datetime(text, utc=True, errors="coerce")


def read_campaigns(dates: pd.DataFrame) -> dict[str, Campaigns]:
    """Campaign dates per unit from a ``metadata_dates`` table."""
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


def _naive(times: pd.Series) -> pd.DatetimeIndex:
    """UTC hours without a zone, in nanoseconds, so that every table joins on the same key."""
    index = pd.DatetimeIndex(pd.to_datetime(times, utc=True)).tz_localize(None)
    return index.as_unit("ns")


def _naive_time(stamp: pd.Timestamp) -> pd.Timestamp:
    return pd.Timestamp(stamp).tz_convert("UTC").tz_localize(None)


def anchor_values(hourly: pd.DataFrame, reference: str, units: Sequence[str]) -> pd.DataFrame:
    """Per hour and unit: the median reference of the city's other monitors.

    Rows are hours (UTC without zone), columns are units. A unit's own co-located reference is
    left out, so a unit standing at a monitoring station is not anchored on itself.
    """
    recorded = hourly.loc[hourly[reference].notna(), [TIMESTAMP, UNIT, reference]]
    sources = pd.DataFrame(
        {
            TIMESTAMP: _naive(recorded[TIMESTAMP]),
            UNIT: recorded[UNIT].astype(str).to_numpy(),
            reference: recorded[reference].to_numpy(float),
        }
    ).pivot_table(index=TIMESTAMP, columns=UNIT, values=reference, aggfunc="mean")
    return pd.DataFrame(
        {u: sources.drop(columns=u, errors="ignore").median(axis=1) for u in units},
        index=sources.index,
    )


def _prepare_unit(
    part: pd.DataFrame,
    dates: Campaigns,
    pollutant: str,
    reference: str,
    settings: ColocationSettings,
) -> _Unit | None:
    """Calibrate one unit and lay out its deployment, or None if it misses a rule."""
    part = part.sort_values(TIMESTAMP)
    first = part[_between(part[TIMESTAMP], dates.first)]
    second = part[_between(part[TIMESTAMP], dates.second)]
    deployed = part[_between(part[TIMESTAMP], dates.deployment)]
    pairs = [int(p[[pollutant, reference]].notna().all(axis=1).sum()) for p in (first, second)]
    span_hours = (dates.deployment[1] - dates.deployment[0]) / pd.Timedelta(hours=1)
    coverage = deployed[pollutant].notna().sum() / max(span_hours, 1.0)
    if min(pairs) < settings.min_pairs or coverage < settings.min_coverage:
        return None
    terms = cm.calibration_terms(pollutant, first, deployed, settings.oxidant_share)
    coefficients = cm.fit_inputs(
        cm.term_frame(first, pollutant, terms), first[reference].to_numpy(float)
    )
    if coefficients is None:
        return None
    layout = pd.DataFrame(
        {
            CAL: cm.apply_inputs(cm.term_frame(deployed, pollutant, terms), coefficients),
            cm.RAW: deployed[pollutant].to_numpy(float),
            **{w: deployed[w].to_numpy(float) for w in WEATHER},
        },
        index=_naive(deployed[TIMESTAMP]),
    )
    layout = layout[~layout.index.duplicated()]
    start, end = (_naive_time(t) for t in dates.deployment)
    hours = layout.index
    base = np.asarray(hours < start + pd.Timedelta(hours=settings.training_hours))
    late = np.asarray(hours > end - pd.Timedelta(hours=settings.late_hours))
    return _Unit(first, second, terms, coefficients, layout, base, late)


def _run_twin(
    cfg: Config, usable: Mapping[str, _Unit], pollutant: str, settings: ColocationSettings
) -> TwinEngine:
    """Stream the calibrated network through the version 4 twin (neighbours, weather, time)."""
    units = sorted(usable)
    frames = [
        pd.DataFrame(
            {
                TIMESTAMP: usable[u].deployed.index,
                SITE: u,
                pollutant: usable[u].deployed[CAL].to_numpy(float),
                **{w: usable[u].deployed[w].to_numpy(float) for w in WEATHER},
            }
        )
        for u in units
    ]
    long = pd.concat(frames, ignore_index=True)
    grid = pd.MultiIndex.from_product(
        [pd.date_range(long[TIMESTAMP].min(), long[TIMESTAMP].max(), freq="h"), units],
        names=[TIMESTAMP, SITE],
    )
    long = long.set_index([TIMESTAMP, SITE]).reindex(grid).reset_index()
    target = TargetSpec(settings.training_hours, (pollutant,), WEATHER, (), True, True, False, True)
    engine = TwinEngine(cfg.twin, target, units)
    for tick in MemoryStream(long, [pollutant, *WEATHER]):
        engine.step(tick)
    return engine


def _general_model(
    usable: Mapping[str, _Unit], pollutant: str, reference: str
) -> tuple[tuple[str, ...], np.ndarray | None]:
    """D'Elia et al.: one calibration fitted on the hourly medians of the co-located units."""
    every = list(usable.values())
    shared = [t for t in every[0].terms if all(t in u.terms for u in every)]
    frames = []
    for unit in usable.values():
        inputs = cm.term_frame(unit.first, pollutant, shared)
        inputs[reference] = unit.first[reference].to_numpy(float)
        inputs[TIMESTAMP] = _naive(unit.first[TIMESTAMP]).to_numpy()
        frames.append(inputs)
    medians = pd.concat(frames, ignore_index=True).groupby(TIMESTAMP).median()
    terms = tuple(shared)
    return terms, cm.fit_inputs(medians[list(terms)], medians[reference].to_numpy(float))


def _anchor_available(
    usable: Mapping[str, _Unit], anchors: pd.DataFrame, settings: ColocationSettings
) -> bool:
    """True when the anchor covers enough deployed unit-hours in both windows."""
    for window in ("base", "late"):
        present = covered = 0
        for unit, data in usable.items():
            rows = getattr(data, window) & data.deployed[CAL].notna().to_numpy()
            if unit not in anchors:
                present += int(rows.sum())
                continue
            anchor = anchors[unit].reindex(data.deployed.index).to_numpy(float)
            present += int(rows.sum())
            covered += int((rows & np.isfinite(anchor)).sum())
        if present == 0 or covered / present < settings.min_anchor_coverage:
            return False
    return True


def _evaluate(
    estimate: np.ndarray,
    second: pd.DataFrame,
    truth: np.ndarray,
    pollutant: str,
    s: ColocationSettings,
) -> dict[str, float]:
    """Error, agreement and EU objective of one method on one unit at the second campaign."""
    out = {
        "rmse": rmse(estimate, truth),
        "mae": mae(estimate, truth),
        "r2": r2(estimate, truth),
        "correct": share_correct(estimate, truth, s.accuracy_relative, s.accuracy_absolute),
    }
    limit, objective, daily = EU_OBJECTIVES.get(pollutant, (math.nan, math.nan, False))
    if daily:
        estimate, truth = cm.daily_means(second[TIMESTAMP], estimate, truth, s.min_daily_hours)
    reu = cm.expanded_uncertainty(estimate, truth, limit) if math.isfinite(limit) else math.nan
    out["reu"] = reu
    out["meets"] = float(reu <= objective) if math.isfinite(reu) else math.nan
    return out


def run_city(
    cfg: Config,
    hourly: pd.DataFrame,
    campaigns: Mapping[str, Campaigns],
    pollutant: str,
    settings: ColocationSettings,
) -> pd.DataFrame:
    """One row per usable unit of one city and pollutant: label, case, flags and errors.

    ``hourly`` has one row per unit and hour: ``timestamp``, ``unit``, the raw ``pollutant``
    signal, ``temperature``, ``humidity``, the co-located reference ``ref_<pollutant>`` and,
    for NO2, the oxidant signal ``ox`` when the unit has one.
    """
    reference = f"ref_{pollutant}"
    if reference not in hourly or pollutant not in hourly:
        return pd.DataFrame()
    hourly = hourly.assign(timestamp=pd.to_datetime(hourly[TIMESTAMP], utc=True))
    usable: dict[str, _Unit] = {}
    for unit, part in hourly.groupby(UNIT):
        dates = campaigns.get(str(unit))
        if dates is not None:
            prepared = _prepare_unit(part, dates, pollutant, reference, settings)
            if prepared is not None:
                usable[str(unit)] = prepared
    if len(usable) < 3:
        return pd.DataFrame()
    units = sorted(usable)
    engine = _run_twin(cfg, usable, pollutant, settings)
    wide = pd.DataFrame({u: usable[u].deployed[CAL] for u in units})
    anchors = anchor_values(hourly, reference, units)
    anchored = _anchor_available(usable, anchors, settings)
    general_terms, general = _general_model(usable, pollutant, reference)
    q = cfg.experiments.baselines.kalman_q
    r_scale = cfg.experiments.baselines.kalman_r_scale

    moves: dict[str, float] = {}
    for unit in units:
        data = usable[unit]
        values = data.deployed[CAL].to_numpy(float)
        anchor = (
            anchors[unit].reindex(data.deployed.index).to_numpy(float)
            if unit in anchors
            else np.full(len(values), math.nan)
        )
        moves[unit] = cm.level_change(
            values, anchor, data.base, data.late, settings.min_window_hours
        )
    finite = [m for m in moves.values() if math.isfinite(m)]
    network_move = float(np.median(finite)) if anchored and finite else math.nan
    anchored = anchored and bool(finite)
    case = "C" if not anchored else ("B" if abs(network_move) >= settings.tolerance else "A")

    rows = []
    for unit in units:
        data = usable[unit]
        second = data.second
        truth = second[reference].to_numpy(float)
        one_time = cm.apply_inputs(cm.term_frame(second, pollutant, data.terms), data.coefficients)
        change = calibration_change(one_time, truth, settings.min_level)
        tol = settings.tolerance

        correction = engine.correction(SensorKey(unit, pollutant))
        twin_v4 = (one_time - correction.offset) / correction.gain
        flag_v4 = not correction.is_identity

        first_rows = data.first
        late_rows = data.deployed[data.late]
        conditions = max(
            (
                cm.ks_statistic(first_rows[w].to_numpy(float), late_rows[w].to_numpy(float))
                for w in WEATHER
            ),
            key=lambda v: -1.0 if math.isnan(v) else v,
        )
        twin_v5, flag_v5 = twin_v4, flag_v4
        move = moves[unit]
        if case == "B":
            moved = math.isfinite(move) and abs(move) >= tol and 1.0 + move > 0
            twin_v5 = one_time / (1.0 + move) if moved else one_time
            flag_v5 = moved
        elif case == "C":
            shifted = math.isfinite(conditions) and conditions >= settings.ks_threshold
            flag_v5 = flag_v4 or shifted

        values = data.deployed[CAL].to_numpy(float)
        others = wide.drop(columns=unit).median(axis=1).reindex(data.deployed.index)
        expected = others.to_numpy(float)
        after = np.flatnonzero(~data.base)
        start = int(after[0]) if len(after) else len(values)
        gain = cm.kalman_final_gain(values, expected, data.base, start, q, r_scale)
        gain = gain if math.isfinite(gain) and gain > 0 else 1.0
        kalman = one_time / gain

        consensus_move = cm.ratio_change(
            values, expected, data.base, data.late, settings.min_window_hours
        )
        consensus_ok = math.isfinite(consensus_move) and 1.0 + consensus_move > 0
        consensus = one_time / (1.0 + consensus_move) if consensus_ok else one_time

        general_estimate = (
            cm.apply_inputs(cm.term_frame(second, pollutant, general_terms), general)
            if general is not None
            else np.full(len(second), math.nan)
        )

        weights = cm.importance_weights(
            first_rows[reference].to_numpy(float),
            values[data.late],
            settings.importance_bins,
            settings.weight_low,
            settings.weight_high,
        )
        weighted = cm.fit_inputs(
            cm.term_frame(first_rows, pollutant, data.terms),
            first_rows[reference].to_numpy(float),
            weights,
        )
        importance = (
            cm.apply_inputs(cm.term_frame(second, pollutant, data.terms), weighted)
            if weighted is not None
            else one_time
        )

        raw_shift = cm.ks_statistic(
            first_rows[pollutant].to_numpy(float), late_rows[cm.RAW].to_numpy(float)
        )
        temperature_shift = cm.ks_statistic(
            first_rows[cm.TEMPERATURE].to_numpy(float), late_rows[cm.TEMPERATURE].to_numpy(float)
        )
        shifts = [v for v in (raw_shift, temperature_shift) if math.isfinite(v)]
        ks_flag = bool(shifts) and max(shifts) >= settings.ks_threshold

        row: dict[str, object] = {
            UNIT: unit,
            "pollutant": pollutant,
            "change": change,
            "drifted": bool(math.isfinite(change) and abs(change) >= tol),
            "case": case,
            "network_move": network_move,
            "move": move,
            "conditions_shift": conditions,
            "oxidant": cm.OXIDANT in data.terms,
            "hours": int((np.isfinite(one_time) & np.isfinite(truth)).sum()),
            "flag_twin_v4": flag_v4,
            "flag_twin_v5": bool(flag_v5),
            "flag_kalman": bool(abs(gain - 1.0) >= tol),
            "flag_consensus": bool(consensus_ok and abs(consensus_move) >= tol),
            "flag_ks_test": bool(ks_flag),
            "flag_flag_all": True,
            "flag_flag_none": False,
        }
        estimates = {
            "one_time": one_time,
            "twin_v4": twin_v4,
            "twin_v5": twin_v5,
            "kalman": kalman,
            "consensus": consensus,
            "general": general_estimate,
            "importance": importance,
        }
        for method, estimate in estimates.items():
            scores = _evaluate(estimate, second, truth, pollutant, settings)
            for measure, value in scores.items():
                row[f"{measure}_{method}"] = value
        rows.append(row)
    return pd.DataFrame(rows)


def summarise(units: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Detection, errors and cases per city and pollutant, and over everything, per method."""
    pairs = units[["city", "pollutant"]].drop_duplicates().itertuples(index=False)
    groups: list[tuple[str, str, pd.DataFrame]] = [
        (str(city), str(pollutant), units[(units.city == city) & (units.pollutant == pollutant)])
        for city, pollutant in pairs
    ]
    groups.append(("all", "all", units))
    detection: list[dict[str, object]] = []
    errors: list[dict[str, object]] = []
    for city, pollutant, group in groups:
        for method in FLAGS:
            detection.append(
                {
                    "city": city,
                    "pollutant": pollutant,
                    "method": method,
                    **confusion(group[f"flag_{method}"].tolist(), group.drifted.tolist()),
                }
            )
        for scope, part in (("all", group), ("drifted", group[group.drifted])):
            for method in ESTIMATES:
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
                        "reu_median": float(part[f"reu_{method}"].median()),
                        "meets_eu": float(part[f"meets_{method}"].mean()),
                    }
                )
    cases = (
        units.groupby(["city", "pollutant", "case"])
        .agg(
            units=(UNIT, "size"),
            drifted=("drifted", "sum"),
            network_move=("network_move", "first"),
        )
        .reset_index()
    )
    return {"detection": pd.DataFrame(detection), "errors": pd.DataFrame(errors), "cases": cases}
