"""Tests of the co-location protocol: real drift measured between two reference campaigns."""

from __future__ import annotations

import math
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd

from airtwin.config import Config, ModelParams, load_config
from airtwin.experiments import colocation_methods as cm
from airtwin.experiments.colocation import (
    ESTIMATES,
    ColocationSettings,
    anchor_values,
    calibration_change,
    confusion,
    read_campaigns,
    run_city,
    summarise,
)

T0 = pd.Timestamp("2020-01-01", tz="UTC")


def test_campaign_dates_are_read_and_incomplete_units_are_skipped() -> None:
    dates = pd.DataFrame(
        {
            "ASEs": ["A1 ", "B2"],
            "First_Col_Start": ["2020-04-03T011:00:00Z", "2020-04-02T08:00:00Z"],
            "First_Col_End": ["2020-06-15T07:00:00Z", "2020-06-15T07:00:00Z"],
            "Deployment_Start": ["2020-06-15T09:00:00Z", ""],
            "Deployment_End": ["2021-02-25T12:00:00Z", ""],
            "Second_Col_Start": ["2021-02-26T07:00:00Z", "2021-02-26T07:00:00Z"],
            "Second_Col_End": ["2021-04-15T23:00:00Z", "2021-04-15T23:00:00Z"],
        }
    )
    campaigns = read_campaigns(dates)
    assert list(campaigns) == ["A1"]
    assert campaigns["A1"].deployment[0] == pd.Timestamp("2020-06-15T09:00:00Z")
    assert campaigns["A1"].first[0] == pd.Timestamp("2020-04-03T11:00:00Z")


def test_confusion_gives_all_four_scores() -> None:
    scores = confusion([True, True, False, False, True], [True, False, True, False, True])
    assert (scores["tp"], scores["fp"], scores["fn"], scores["tn"]) == (2, 1, 1, 1)
    assert scores["precision"] == 2 / 3
    assert scores["recall"] == 2 / 3
    assert scores["accuracy"] == 3 / 5
    assert math.isnan(confusion([False], [False])["precision"])


def test_calibration_change_ignores_low_reference_hours() -> None:
    estimate = np.array([12.0, 24.0, 100.0, np.nan])
    reference = np.array([10.0, 20.0, 1.0, 30.0])
    assert calibration_change(estimate, reference, 5.0) == 36.0 / 30.0 - 1.0


UNITS = ["u1", "u2", "u3", "u4", "u5", "u6"]
FIRST, DEPLOYMENT, SECOND = (0, 299), (300, 2499), (2500, 2799)


def _config() -> Config:
    """The default configuration with small, fast models."""
    cfg = load_config(Path(__file__).resolve().parents[1] / "configs" / "default.yaml")
    twin = replace(
        cfg.twin,
        model=ModelParams(
            n_estimators=80, learning_rate=0.1, num_leaves=8, min_data_in_leaf=10, seed=1
        ),
        drift=replace(cfg.twin.drift, baseline_hours=200, smooth_hours=6, confirm_hours=12),
    )
    return replace(cfg, twin=twin)


def _network(drifting: set[str], station: bool) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Hourly rows of six units (the ``drifting`` ones gain 40% from hour 1300) and their dates.

    With ``station``, a reference monitor that never drifts records the regional level all the
    time, as a row with no sensor values.
    """
    hours = 2800
    rng = np.random.default_rng(3)
    t = np.arange(hours)
    regional = 60 + 30 * np.sin(t / 37.0) + 15 * np.sin(t / 11.3) + rng.normal(0, 3, hours)
    index = pd.date_range(T0, periods=hours, freq="h")
    weather = {"temperature": 15 + 5 * np.sin(t / 24.0), "humidity": 60 + 10 * np.cos(t / 24.0)}
    rows = []
    for i, unit in enumerate(UNITS):
        at_site = (t >= DEPLOYMENT[0]) & (t <= DEPLOYMENT[1])
        truth = regional * np.where(at_site, 1 + 0.1 * i, 1.0) + rng.normal(0, 1.5, hours)
        drift = np.where((unit in drifting) & (t >= 1300), 1.4, 1.0)
        raw = truth * (0.8 + 0.05 * i) * drift + rng.normal(0, 0.5, hours)
        colocated = (t <= FIRST[1]) | (t >= SECOND[0])
        rows.append(
            pd.DataFrame(
                {
                    "timestamp": index,
                    "unit": unit,
                    "pm25": raw,
                    **weather,
                    "ref_pm25": np.where(colocated, truth, np.nan),
                }
            )
        )
    if station:
        monitor = regional + rng.normal(0, 1.0, hours)
        rows.append(pd.DataFrame({"timestamp": index, "unit": "station", "ref_pm25": monitor}))
    dates = pd.DataFrame(
        {
            "ASEs": UNITS,
            **{
                name: str(index[h])
                for name, h in (
                    ("First_Col_Start", FIRST[0]),
                    ("First_Col_End", FIRST[1]),
                    ("Deployment_Start", DEPLOYMENT[0]),
                    ("Deployment_End", DEPLOYMENT[1]),
                    ("Second_Col_Start", SECOND[0]),
                    ("Second_Col_End", SECOND[1]),
                )
            },
        }
    )
    return pd.concat(rows, ignore_index=True), dates


def test_the_twin_flags_and_corrects_the_unit_that_drifted_between_campaigns() -> None:
    hourly, dates = _network({"u3"}, station=False)
    settings = ColocationSettings(training_hours=400, min_pairs=100)
    table = run_city(_config(), hourly, read_campaigns(dates), "pm25", settings)
    assert sorted(table.unit) == UNITS
    drifted = table.set_index("unit")
    assert list(table[table.drifted].unit) == ["u3"]
    assert drifted.loc["u3", "change"] > 0.3
    assert (table.case == "C").all()  # no other monitor, so no anchor
    assert bool(drifted.loc["u3", "flag_twin_v4"])
    assert bool(drifted.loc["u3", "flag_twin_v5"])
    assert drifted.loc["u3", "rmse_twin_v5"] < 0.5 * drifted.loc["u3", "rmse_one_time"]
    summary = summarise(table.assign(city="test"))
    detection = summary["detection"].set_index(["city", "method"])
    assert detection.loc[("all", "twin_v5"), "recall"] == 1.0
    assert detection.loc[("all", "flag_all"), "recall"] == 1.0
    assert set(summary["errors"].method) == set(ESTIMATES)
    assert list(summary["cases"].case) == ["C"]


def test_a_single_drift_with_an_anchor_is_case_a() -> None:
    hourly, dates = _network({"u3"}, station=True)
    settings = ColocationSettings(training_hours=400, min_pairs=100)
    table = run_city(_config(), hourly, read_campaigns(dates), "pm25", settings)
    assert (table.case == "A").all()
    assert abs(table.network_move.iloc[0]) < 0.2
    u3 = table.set_index("unit").loc["u3"]
    assert bool(u3["flag_twin_v5"])
    assert u3["rmse_twin_v5"] == u3["rmse_twin_v4"]


def test_the_case_aware_twin_corrects_a_drift_that_the_whole_network_shares() -> None:
    hourly, dates = _network(set(UNITS), station=True)
    settings = ColocationSettings(training_hours=400, min_pairs=100)
    table = run_city(_config(), hourly, read_campaigns(dates), "pm25", settings)
    assert sorted(table.unit) == UNITS
    assert table.drifted.all()
    assert (table.case == "B").all()
    assert table.network_move.iloc[0] > 0.3
    assert table.flag_twin_v5.all()
    assert (table.rmse_twin_v5 < 0.5 * table.rmse_one_time).all()
    assert table.meets_twin_v5.mean() >= table.meets_one_time.mean()


def test_the_anchor_values_leave_out_the_unit_itself() -> None:
    times = pd.to_datetime(["2020-01-01 00:00", "2020-01-01 00:00", "2020-01-01 00:00"], utc=True)
    hourly = pd.DataFrame(
        {"timestamp": times, "unit": ["a", "b", "c"], "ref_no2": [10.0, 20.0, 60.0]}
    )
    anchors = anchor_values(hourly, "ref_no2", ["a", "c", "d"])
    assert anchors.iloc[0].to_dict() == {"a": 40.0, "c": 15.0, "d": 20.0}
    assert math.isfinite(anchors.iloc[0]["d"])


def test_the_expanded_uncertainty_follows_the_equivalence_guide() -> None:
    truth = np.linspace(10.0, 100.0, 50)
    assert cm.expanded_uncertainty(truth.copy(), truth, 200.0) == 0.0
    # a 20% gain error at the limit value is 40 units, so the expanded uncertainty is 40%
    assert math.isclose(cm.expanded_uncertainty(1.2 * truth, truth, 200.0), 0.4)
    assert math.isnan(cm.expanded_uncertainty(truth[:2], truth[:2], 200.0))


def test_the_calibration_terms_follow_the_pollutant() -> None:
    first = pd.DataFrame({"no2": [1.0, 2.0, 3.0], "ox": [1.0, 2.0, 3.0]})
    without = pd.DataFrame({"no2": [1.0, 2.0, 3.0], "ox": [np.nan, np.nan, 3.0]})
    assert cm.calibration_terms("pm25", first, first, 0.9) == (
        "raw",
        "growth",
        "temperature",
        "humidity",
    )
    assert cm.calibration_terms("no2", first, first, 0.9) == (
        "raw",
        "ox",
        "temperature",
        "humidity",
    )
    assert "ox" not in cm.calibration_terms("no2", first, without, 0.9)


def test_importance_weights_are_one_when_nothing_moved_and_stay_in_range() -> None:
    rng = np.random.default_rng(0)
    same = rng.normal(50, 10, 5000)
    weights = cm.importance_weights(same, rng.normal(50, 10, 5000), 20, 0.1, 10.0)
    assert abs(float(np.median(weights)) - 1.0) < 0.1
    moved = cm.importance_weights(same, rng.normal(80, 5, 5000), 20, 0.1, 10.0)
    assert moved.min() >= 0.1
    assert moved.max() <= 10.0
    assert moved[same > 75].mean() > moved[same < 45].mean()


def test_the_level_change_measures_a_move_against_the_anchor() -> None:
    against = np.full(200, 50.0)
    values = np.concatenate([np.full(100, 60.0), np.full(100, 84.0)])
    base = np.arange(200) < 100
    assert math.isclose(cm.level_change(values, against, base, ~base, 48), 0.4)
    assert math.isnan(cm.level_change(values, against, base, ~base, 101))
