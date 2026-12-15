"""Tests of the co-location protocol: real drift measured between two reference campaigns."""

from __future__ import annotations

import math
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd

from airtwin.experiments.colocation import (
    ColocationSettings,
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


def test_the_twin_flags_and_corrects_the_unit_that_drifted_between_campaigns() -> None:
    from airtwin.config import ModelParams, load_config

    cfg = load_config(Path(__file__).resolve().parents[1] / "configs" / "default.yaml")
    twin = replace(
        cfg.twin,
        model=ModelParams(
            n_estimators=80, learning_rate=0.1, num_leaves=8, min_data_in_leaf=10, seed=1
        ),
        drift=replace(cfg.twin.drift, baseline_hours=200, smooth_hours=6, confirm_hours=12),
    )
    cfg = replace(cfg, twin=twin)
    units, hours = ["u1", "u2", "u3", "u4", "u5", "u6"], 2800
    first, deployment, second = (0, 299), (300, 2499), (2500, 2799)
    rng = np.random.default_rng(3)
    t = np.arange(hours)
    regional = 60 + 30 * np.sin(t / 37.0) + 15 * np.sin(t / 11.3) + rng.normal(0, 3, hours)
    index = pd.date_range(T0, periods=hours, freq="h")
    rows = []
    for i, unit in enumerate(units):
        at_site = (t >= deployment[0]) & (t <= deployment[1])
        truth = regional * np.where(at_site, 1 + 0.1 * i, 1.0) + rng.normal(0, 1.5, hours)
        drift = np.where((unit == "u3") & (t >= 1300), 1.4, 1.0)
        raw = truth * (0.8 + 0.05 * i) * drift + rng.normal(0, 0.5, hours)
        colocated = (t <= first[1]) | (t >= second[0])
        rows.append(
            pd.DataFrame(
                {
                    "timestamp": index,
                    "unit": unit,
                    "pm25": raw,
                    "temperature": 15 + 5 * np.sin(t / 24.0),
                    "humidity": 60 + 10 * np.cos(t / 24.0),
                    "ref_pm25": np.where(colocated, truth, np.nan),
                }
            )
        )
    hourly = pd.concat(rows, ignore_index=True)
    dates = pd.DataFrame(
        {
            "ASEs": units,
            **{
                name: str(index[h])
                for name, h in (
                    ("First_Col_Start", first[0]),
                    ("First_Col_End", first[1]),
                    ("Deployment_Start", deployment[0]),
                    ("Deployment_End", deployment[1]),
                    ("Second_Col_Start", second[0]),
                    ("Second_Col_End", second[1]),
                )
            },
        }
    )
    settings = ColocationSettings(training_hours=400, min_pairs=100)
    table = run_city(cfg, hourly, read_campaigns(dates), "pm25", settings)
    assert sorted(table.unit) == units
    drifted = table.set_index("unit")
    assert list(table[table.drifted].unit) == ["u3"]
    assert drifted.loc["u3", "change"] > 0.3
    assert bool(drifted.loc["u3", "flagged"])
    assert drifted.loc["u3", "rmse_selfheal"] < 0.5 * drifted.loc["u3", "rmse_one_time"]
    summary = summarise(table.assign(city="test"))
    overall = summary["detection"].set_index("city").loc["all"]
    assert overall["recall"] == 1.0
