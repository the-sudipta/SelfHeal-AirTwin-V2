"""Why the expected-value model is trained once: a real-time (online) model learns the fault.

For every Beijing PM2.5 sensor, a step drift is injected at the start of the evaluation years.
Two expected-value models see the same inputs (the other sites, local weather, hour of day):

* **fixed** — the twin's LightGBM, trained once on year 1;
* **online** — recursive least squares updated every hour with the sensor's own reading
  (real-time machine learning), warmed up on year 2 before the drift starts.

The drift the twin can still see is the median relative residual ``(raw - expected) / expected``
in each month after the onset, minus the same median in the 30 days before the onset (each
model's normal bias). A model that keeps learning from the faulty sensor absorbs the drift,
and the visible drift falls towards zero.
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd

from airtwin.config import Config
from airtwin.experiments import runner
from airtwin.experiments.ablation import FULL, model_inputs
from airtwin.twin.expected_model import column_table

HOURS_PER_MONTH = 30 * 24
BASELINE_HOURS = 30 * 24
HOURS_PER_WEEK = 7 * 24
EXAMPLE_WEEKS_BEFORE = 8


def recursive_least_squares(
    features: np.ndarray, target: np.ndarray, forgetting: float
) -> np.ndarray:
    """One-step-ahead predictions of a linear model updated after every hour (with intercept).

    Each prediction uses only earlier hours, as in a live stream. Rows with a missing input give
    NaN; rows with a missing target are predicted but not learned from.
    """
    x_all = np.column_stack([features, np.ones(len(features))])
    weights = np.zeros(x_all.shape[1])
    cov = np.eye(x_all.shape[1]) * 1e3
    out = np.full(len(target), math.nan)
    for t, (x, y) in enumerate(zip(x_all, target, strict=True)):
        if np.isnan(x).any():
            continue
        out[t] = x @ weights
        if math.isnan(y):
            continue
        gain = cov @ x / (forgetting + x @ cov @ x)
        weights = weights + gain * (y - x @ weights)
        cov = (cov - np.outer(gain, x @ cov)) / forgetting
    return out


def visible_drift(
    raw: np.ndarray, expected: np.ndarray, onset: int, months: int, min_level: float
) -> list[float]:
    """Median relative residual per month after the onset, minus the month before it."""
    usable = expected >= min_level
    relative = np.where(usable, (raw - expected) / np.where(usable, expected, 1.0), np.nan)
    before = np.nanmedian(relative[max(0, onset - BASELINE_HOURS) : onset])
    values = []
    for month in range(1, months + 1):
        start = onset + (month - 1) * HOURS_PER_MONTH
        window = relative[start : start + HOURS_PER_MONTH]
        values.append(
            float(np.nanmedian(window) - before) if np.isfinite(window).any() else math.nan
        )
    return values


def weekly_example(
    series: dict[str, np.ndarray], onset: int, weeks_before: int, weeks_after: int
) -> pd.DataFrame:
    """Weekly means of each series around the onset; week 0 is the first week of the drift."""
    rows = []
    for week in range(-weeks_before, weeks_after):
        start = onset + week * HOURS_PER_WEEK
        window = slice(max(0, start), max(0, start + HOURS_PER_WEEK))
        row: dict[str, float] = {"week": week}
        for name, values in series.items():
            part = values[window]
            row[name] = float(np.nanmean(part)) if np.isfinite(part).any() else math.nan
        rows.append(row)
    return pd.DataFrame(rows)


def run_online(cfg: Config) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Visible drift per month for both models (median over the sensors), and one example.

    The example is the first sensor: weekly means of its true value, its drifted reading and
    both models' expected values, from 8 weeks before the drift to the last reported month.
    """
    settings = cfg.experiments.online
    ctx = runner.build_beijing_context(cfg, [FULL])
    bank = ctx.banks[model_inputs(ctx.target)]
    table, length = column_table(ctx.frame, ctx.columns)
    onset = ctx.eval_start
    factor = np.where(np.arange(length) >= onset, 1.0 + settings.magnitude, 1.0)
    per_sensor: dict[str, list[list[float]]] = {"fixed": [], "online": []}
    errors: dict[str, list[float]] = {"fixed": [], "online": []}
    example = pd.DataFrame()
    for key, model in bank.models.items():
        name = str(key)
        clean = table[name]
        drifted = clean * factor
        inputs = dict(table)
        inputs[name] = drifted
        features = np.column_stack([inputs[f] for f in model.spec.features])
        predictions = {
            "fixed": model.predict_table(inputs, length),
            "online": recursive_least_squares(features, drifted, settings.forgetting),
        }
        healthy = slice(max(0, onset - BASELINE_HOURS), onset)
        for kind, expected in predictions.items():
            per_sensor[kind].append(
                visible_drift(drifted, expected, onset, settings.months, settings.min_level)
            )
            errors[kind].append(float(np.nanmean(np.abs(clean[healthy] - expected[healthy]))))
        if example.empty:
            weeks_after = settings.months * HOURS_PER_MONTH // HOURS_PER_WEEK
            series = {"truth": clean, "sensor": drifted, **predictions}
            example = weekly_example(series, onset, EXAMPLE_WEEKS_BEFORE, weeks_after)
            example.insert(0, "sensor_name", name)
    rows = []
    for kind, values in per_sensor.items():
        matrix = np.array(values, dtype="float64")
        for month in range(settings.months):
            rows.append(
                {
                    "model": kind,
                    "month": month + 1,
                    "visible_drift": float(np.nanmedian(matrix[:, month])),
                    "true_drift": settings.magnitude,
                    "sensors": len(values),
                    "healthy_mae": float(np.nanmedian(errors[kind])),
                }
            )
    return pd.DataFrame(rows), example
