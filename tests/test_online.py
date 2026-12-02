import math

import numpy as np
import pytest

from airtwin.experiments.online import (
    HOURS_PER_MONTH,
    HOURS_PER_WEEK,
    recursive_least_squares,
    visible_drift,
    weekly_example,
)


def test_online_model_learns_a_linear_relation() -> None:
    rng = np.random.default_rng(0)
    x = rng.uniform(0, 10, size=(2000, 1))
    y = 2 * x[:, 0] + 1
    predicted = recursive_least_squares(x, y, forgetting=0.999)
    assert predicted[-1] == pytest.approx(y[-1], abs=1e-3)


def test_online_model_learns_a_drift_and_hides_it() -> None:
    rng = np.random.default_rng(1)
    x = rng.uniform(10, 100, size=(6000, 1))
    truth = 1.5 * x[:, 0]
    raw = truth * np.where(np.arange(6000) >= 2000, 1.3, 1.0)
    expected = recursive_least_squares(x, raw, forgetting=0.999)
    early = np.median((raw[2000:2100] - expected[2000:2100]) / expected[2000:2100])
    late = np.median((raw[-100:] - expected[-100:]) / expected[-100:])
    assert early > 0.2  # just after the onset the drift is visible
    assert abs(late) < 0.02  # later the model has learned it


def test_missing_inputs_give_no_prediction() -> None:
    x = np.array([[1.0], [math.nan], [2.0]])
    predicted = recursive_least_squares(x, np.array([1.0, 2.0, math.nan]), forgetting=0.99)
    assert math.isnan(predicted[1])
    assert math.isfinite(predicted[2])


def test_visible_drift_is_measured_against_the_month_before() -> None:
    hours = 4 * HOURS_PER_MONTH
    onset = HOURS_PER_MONTH
    expected = np.full(hours, 50.0)
    raw = expected * 1.1  # the model reads 10 % low even before the drift
    raw[onset:] *= 1.3
    values = visible_drift(raw, expected, onset, months=2, min_level=10.0)
    assert values == pytest.approx([0.33, 0.33], abs=1e-9)


def test_weekly_example_averages_each_week_around_the_onset() -> None:
    onset = 3 * HOURS_PER_WEEK
    values = np.repeat(np.arange(6, dtype=float), HOURS_PER_WEEK)
    table = weekly_example({"x": values}, onset, weeks_before=2, weeks_after=3)
    assert table.week.tolist() == [-2, -1, 0, 1, 2]
    assert table.x.tolist() == [1.0, 2.0, 3.0, 4.0, 5.0]
