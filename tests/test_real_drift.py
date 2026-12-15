from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import pytest

from airtwin.experiments.real_drift import (
    Episode,
    daily_gain_change,
    label_episodes,
    label_network,
    score_real_drift,
)
from airtwin.twin.state import SensorKey

T0 = datetime(2020, 1, 1)
HOURS = 24 * 120
KEY = SensorKey("a", "pm25")
OTHER = SensorKey("b", "pm25")


def series(drift_from_day: int | None, gain: float = 1.4) -> tuple[pd.Series, pd.Series]:
    rng = np.random.default_rng(1)
    index = pd.date_range(T0, periods=HOURS, freq="h")
    reference = pd.Series(20 + 10 * np.sin(np.arange(HOURS) / 9) + rng.normal(0, 1, HOURS), index)
    sensor = 1.2 * reference + rng.normal(0, 1, HOURS)  # a constant miscalibration is normal
    if drift_from_day is not None:
        start = drift_from_day * 24
        sensor.iloc[start : start + 24 * 30] *= gain
    return sensor, reference


def test_a_lasting_gain_change_is_one_episode_with_its_onset_and_size() -> None:
    sensor, reference = series(drift_from_day=50)
    change = daily_gain_change(sensor, reference, (T0, T0 + timedelta(days=30)), 7, 5.0, 72)
    episodes = label_episodes(KEY, change, tolerance=0.2, min_days=7, window_days=7)
    assert len(episodes) == 1
    episode = episodes[0]
    assert T0 + timedelta(days=44) <= episode.onset <= T0 + timedelta(days=51)
    assert T0 + timedelta(days=79) <= episode.end <= T0 + timedelta(days=87)
    assert episode.change == pytest.approx(0.4, abs=0.08)


def test_a_steady_sensor_has_no_episode_even_if_miscalibrated() -> None:
    sensor, reference = series(drift_from_day=None)
    episodes, labelled = label_network(
        {KEY: sensor}, {KEY: reference}, (T0, T0 + timedelta(days=30)), 0.2, 7, 7, 5.0, 72
    )
    assert episodes == []
    assert labelled == [KEY]


def test_scoring_counts_hits_false_alarms_and_ignores_repeats_and_unlabelled() -> None:
    episode = Episode(KEY, T0 + timedelta(days=50), T0 + timedelta(days=80), 0.4)
    window = (T0 + timedelta(days=31), T0 + timedelta(days=119))
    alarms = [
        (KEY, T0 + timedelta(days=40)),  # before the episode: false alarm
        (KEY, T0 + timedelta(days=55)),  # detection, 5 days late
        (KEY, T0 + timedelta(days=60)),  # repeat inside the episode: not counted
        (OTHER, T0 + timedelta(days=70)),  # labelled sensor without drift: false alarm
        (SensorKey("c", "pm25"), T0 + timedelta(days=70)),  # no reference: not scored
    ]
    score = score_real_drift(alarms, [episode], [KEY, OTHER], window)
    assert (score.episodes, score.detected, score.false_alarms) == (1, 1, 2)
    assert score.precision == pytest.approx(1 / 3)
    assert score.recall == 1.0
    assert score.median_delay_h == pytest.approx(5 * 24)


def test_the_twin_finds_and_corrects_a_real_drift_scored_against_references() -> None:
    from dataclasses import replace
    from pathlib import Path

    from airtwin.config import ModelParams, TargetSpec, load_config
    from airtwin.experiments.real_drift import LabelSettings, run_real_network

    cfg = load_config(Path(__file__).resolve().parents[1] / "configs" / "default.yaml")
    twin = replace(
        cfg.twin,
        model=ModelParams(
            n_estimators=80, learning_rate=0.1, num_leaves=8, min_data_in_leaf=10, seed=1
        ),
        drift=replace(cfg.twin.drift, baseline_hours=200, smooth_hours=6, confirm_hours=12),
    )
    cfg = replace(cfg, twin=twin)
    sites, cal, start, hours = ["a", "b", "c", "d", "e"], 400, 900, 2200
    rng = np.random.default_rng(0)
    t = np.arange(hours)
    regional = 60 + 30 * np.sin(t / 37.0) + 15 * np.sin(t / 11.3) + rng.normal(0, 3, hours)
    index = pd.date_range(T0, periods=hours, freq="h")
    rows, references = [], {}
    for i, site in enumerate(sites):
        truth = regional * (1 + 0.1 * i) + rng.normal(0, 1.5, hours)
        reading = truth * np.where((site == "c") & (t >= start), 1.4, 1.0)
        references[site] = pd.Series(truth, index)
        rows += [{"timestamp": index[h], "site": site, "pm25": reading[h]} for h in range(hours)]
    frame = pd.DataFrame(rows)
    target = TargetSpec(cal, ("pm25",), (), (), True, False, False, False)
    tables = run_real_network(
        cfg, frame, target, references, T0 + timedelta(hours=cal + 200), LabelSettings()
    )
    episodes = tables["episodes"]
    assert list(episodes.key) == ["c:pm25"]
    detection = tables["detection"].iloc[0]
    assert detection.detected == 1
    assert detection.recall == 1.0
    methods = tables["methods"]
    drifting = methods[(methods.sensor == "c:pm25") & (methods.scope == "drifting")]
    error = drifting.set_index("method").rmse
    assert error["selfheal"] < 0.5 * error["one_time"]
