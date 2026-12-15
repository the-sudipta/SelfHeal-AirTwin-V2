"""Real drift: label drift episodes from co-located reference monitors and score the twin on them.

No drift is injected here. Low-cost sensors drift on their own, and a reference monitor next to
a sensor shows when and by how much. The labels come only from the reference and are never
shown to the twin, which sees the low-cost readings alone.

A sensor's *gain* is its total reading over the reference total on the same hours. The gain of
the training period is the sensor's normal gain, because the expected-value models learn the
sensor as it was then. Each day, the gain of the trailing ``window_days`` is compared with it;
a day is *drifted* when the relative change is at least ``tolerance``. A run of at least
``min_days`` drifted days is one drift episode. Its onset is the first hour of the trailing
window of its first drifted day, because the change was already inside that window; it ends
at the end of its last drifted day.

Scoring follows the injected-drift experiments: an episode is detected by the first correction
on its sensor inside it; a correction on a labelled sensor outside every episode is a false
alarm; later corrections inside an episode already detected are not counted. Sensors without
a reference have no labels and are not scored.
"""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from dataclasses import asdict, dataclass
from datetime import datetime

import numpy as np
import pandas as pd

from airtwin.config import Config, TargetSpec
from airtwin.experiments.metrics import mae, r2, rmse, share_correct
from airtwin.stream.memory_stream import SITE, TIMESTAMP, MemoryStream
from airtwin.twin.engine import EventKind, TwinEngine
from airtwin.twin.state import SensorKey


@dataclass(frozen=True)
class Episode:
    """One labelled drift episode of one sensor."""

    key: SensorKey
    onset: datetime
    end: datetime
    change: float  # median relative change of the gain over the episode (+0.3: reads 30% high)


@dataclass(frozen=True)
class RealDriftScore:
    """Detection quality on labelled real drift."""

    episodes: int
    detected: int
    false_alarms: int
    precision: float
    recall: float
    f1: float
    false_alarms_per_1000h: float
    median_delay_h: float


def daily_gain_change(
    sensor: pd.Series,
    reference: pd.Series,
    baseline: tuple[datetime, datetime],
    window_days: int,
    min_level: float,
    min_pairs: int,
) -> pd.Series:
    """Relative change of the trailing-window gain from the baseline gain, one value per day.

    ``sensor`` and ``reference`` are hourly series on the same time index. Hours where either is
    missing, or where the reference is below ``min_level`` (ratios are unstable in clean air),
    are left out. Days whose window holds fewer than ``min_pairs`` usable hours are NaN.
    """
    usable = sensor.notna() & reference.notna() & (reference >= min_level)
    s = sensor.where(usable)
    r = reference.where(usable)
    base = (s.index >= baseline[0]) & (s.index < baseline[1])
    if usable[base].sum() < min_pairs or r[base].sum() <= 0:
        return pd.Series(dtype="float64")
    gain0 = s[base].sum() / r[base].sum()
    days = pd.DataFrame({"s": s, "r": r, "n": usable.astype(float)}).resample("1D").sum()
    trailing = days.rolling(window_days, min_periods=1).sum()
    gain = trailing.s / trailing.r.where(trailing.r > 0)
    return (gain / gain0 - 1).where(trailing.n >= min_pairs)


def label_episodes(
    key: SensorKey,
    change: pd.Series,
    tolerance: float,
    min_days: int,
    window_days: int,
) -> list[Episode]:
    """Runs of at least ``min_days`` consecutive drifted days (missing days break a run)."""
    drifted = (change.abs() >= tolerance).fillna(False).to_numpy()
    episodes: list[Episode] = []
    start = None
    for i, flag in enumerate([*drifted, False]):
        if flag and start is None:
            start = i
        elif not flag and start is not None:
            if i - start >= min_days:
                first, last = pd.Timestamp(change.index[start]), pd.Timestamp(change.index[i - 1])
                onset = first - pd.Timedelta(days=window_days - 1)
                end = last + pd.Timedelta(days=1) - pd.Timedelta(hours=1)
                size = float(np.median(change.iloc[start:i]))
                episodes.append(Episode(key, onset.to_pydatetime(), end.to_pydatetime(), size))
            start = None
    return episodes


def score_real_drift(
    alarms: Sequence[tuple[SensorKey, datetime]],
    episodes: Sequence[Episode],
    labelled: Sequence[SensorKey],
    window: tuple[datetime, datetime],
) -> RealDriftScore:
    """Score corrections on labelled sensors inside ``window`` against the episodes."""
    by_key: dict[SensorKey, list[Episode]] = {k: [] for k in labelled}
    for episode in episodes:
        by_key.setdefault(episode.key, []).append(episode)
    first: dict[Episode, datetime] = {}
    false_alarms = 0
    for key, when in sorted(alarms, key=lambda a: (a[1], a[0])):
        if key not in by_key or not window[0] <= when <= window[1]:
            continue
        inside = [e for e in by_key[key] if e.onset <= when <= e.end]
        if inside:
            first.setdefault(inside[0], when)
        else:
            false_alarms += 1
    scored = [e for e in episodes if e.end >= window[0] and e.onset <= window[1]]
    detected = sum(1 for e in scored if e in first)
    delays = [(first[e] - max(e.onset, window[0])).total_seconds() / 3600 for e in first]
    precision = detected / (detected + false_alarms) if detected + false_alarms else math.nan
    recall = detected / len(scored) if scored else math.nan
    f1 = (
        2 * precision * recall / (precision + recall)
        if not (math.isnan(precision) or math.isnan(recall)) and precision + recall > 0
        else 0.0
    )
    hours = (window[1] - window[0]).total_seconds() / 3600
    per_1000h = 1000 * false_alarms / (hours * len(by_key)) if hours > 0 and by_key else math.nan
    delay = float(np.median(delays)) if delays else math.nan
    return RealDriftScore(
        len(scored), detected, false_alarms, precision, recall, f1, per_1000h, delay
    )


def label_network(
    sensors: Mapping[SensorKey, pd.Series],
    references: Mapping[SensorKey, pd.Series],
    baseline: tuple[datetime, datetime],
    tolerance: float,
    min_days: int,
    window_days: int,
    min_level: float,
    min_pairs: int,
) -> tuple[list[Episode], list[SensorKey]]:
    """Episodes of every sensor that has a reference, and the list of those sensors."""
    episodes: list[Episode] = []
    labelled: list[SensorKey] = []
    for key, reference in references.items():
        change = daily_gain_change(
            sensors[key], reference, baseline, window_days, min_level, min_pairs
        )
        if change.empty:
            continue
        labelled.append(key)
        episodes += label_episodes(key, change, tolerance, min_days, window_days)
    return episodes, labelled


@dataclass(frozen=True)
class LabelSettings:
    """How drift episodes are read from the reference, and when an hour counts as correct."""

    tolerance: float = 0.20  # the gain changed by at least 20%, the smallest injected drift
    min_days: int = 7  # for at least a week
    window_days: int = 7  # gain over the trailing week
    min_level: float = 5.0  # reference hours below this are left out of the gain
    min_pairs: int = 72  # at least three days of usable hours in a window
    accuracy_relative: float = 0.25  # an hour is correct within 25% of the reference ...
    accuracy_absolute: float = 5.0  # ... or within this many units in clean air


def _one_time(raw: pd.Series, reference: pd.Series, calibration: pd.Series) -> pd.Series:
    """Calibrate once on the training period: ``reference = a * raw + b`` by least squares."""
    ok = calibration & raw.notna() & reference.notna()
    if ok.sum() < 2:
        return pd.Series(np.nan, index=raw.index)
    a, b = np.polyfit(raw[ok].to_numpy(), reference[ok].to_numpy(), 1)
    return pd.Series(float(a) * raw.to_numpy(dtype=float) + float(b), index=raw.index)


def run_real_network(
    cfg: Config,
    frame: pd.DataFrame,
    target: TargetSpec,
    references: Mapping[str, pd.Series],
    evaluation_start: datetime,
    labels: LabelSettings,
) -> dict[str, pd.DataFrame]:
    """Run the twin once over a real low-cost network and score it against its references.

    ``frame`` is the network in long layout (timestamp, site, the target variable and any
    weather columns), on a complete hourly grid. ``references`` maps a site to its co-located
    reference series on the same grid. The first ``target.calibration_hours`` train the
    expected-value models; their period also gives each sensor's normal gain and the one-time
    calibration of every method, so all methods start from the same calibration.
    """
    variable = target.variables[0]
    columns = [variable, *target.weather] if target.use_weather else [variable]
    sites = sorted(frame[SITE].unique())
    engine = TwinEngine(cfg.twin, target, sites)
    keys = [SensorKey(s, variable) for s in sites]
    times = pd.DatetimeIndex(sorted(frame[TIMESTAMP].unique()))
    published = {k: np.full(len(times), np.nan) for k in keys}
    alarms: list[tuple[SensorKey, datetime]] = []
    for hour, tick in enumerate(MemoryStream(frame, columns)):
        result = engine.step(tick)
        for key in keys:
            published[key][hour] = result.snapshot.sensors[key].corrected
        alarms += [
            (e.key, tick.timestamp) for e in result.events if e.kind is EventKind.HEAL and e.key
        ]
    table = frame.pivot(index=TIMESTAMP, columns=SITE, values=variable).reindex(times)
    train_end = times[0] + pd.Timedelta(hours=target.calibration_hours)
    calibration = pd.Series(times < train_end, index=times)
    raw = {SensorKey(s, variable): table[s] for s in sites}
    refs = {SensorKey(s, variable): r.reindex(times) for s, r in references.items()}
    episodes, labelled = label_network(
        raw,
        refs,
        (times[0].to_pydatetime(), train_end.to_pydatetime()),
        labels.tolerance,
        labels.min_days,
        labels.window_days,
        labels.min_level,
        labels.min_pairs,
    )
    window = (evaluation_start, times[-1].to_pydatetime())
    score = score_real_drift(alarms, episodes, labelled, window)
    scored = times >= pd.Timestamp(evaluation_start)
    rows = []
    for key in labelled:
        twin = pd.Series(published[key], index=times)
        truth = refs[key]
        drifting = pd.Series(False, index=times)
        for e in episodes:
            if e.key == key:
                drifting |= (times >= pd.Timestamp(e.onset)) & (times <= pd.Timestamp(e.end))
        methods = {
            "raw": raw[key],
            "one_time": _one_time(raw[key], truth, calibration),
            "selfheal": _one_time(twin, truth, calibration),
        }
        for scope, mask in (("all", scored), ("drifting", scored & drifting.to_numpy())):
            for method, estimate in methods.items():
                est, ref = estimate[mask].to_numpy(), truth[mask].to_numpy()
                rows.append(
                    {
                        "sensor": str(key),
                        "scope": scope,
                        "method": method,
                        "hours": int((~(np.isnan(est) | np.isnan(ref))).sum()),
                        "rmse": rmse(est, ref),
                        "mae": mae(est, ref),
                        "r2": r2(est, ref),
                        "correct": share_correct(
                            est, ref, labels.accuracy_relative, labels.accuracy_absolute
                        ),
                    }
                )
    detection = pd.DataFrame([{**asdict(score), "labelled_sensors": len(labelled)}])
    episode_table = pd.DataFrame(
        [{**asdict(e), "key": str(e.key)} for e in episodes],
        columns=["key", "onset", "end", "change"],
    )
    alarm_table = pd.DataFrame(
        [{"sensor": str(k), "time": t} for k, t in alarms], columns=["sensor", "time"]
    )
    return {
        "detection": detection,
        "methods": pd.DataFrame(rows),
        "episodes": episode_table,
        "corrections": alarm_table,
    }
