"""Building blocks of the real-drift comparison: calibration, measures and competing methods.

The rules are fixed in ``docs/real_drift_protocol.md``. Every function here works on one unit
or one window and knows nothing about cities or campaigns; :mod:`colocation` puts them
together.
"""

from __future__ import annotations

import math
from collections.abc import Sequence

import numpy as np
import pandas as pd
from scipy import stats

from airtwin.experiments import baselines

TEMPERATURE = "temperature"
HUMIDITY = "humidity"
WEATHER = (TEMPERATURE, HUMIDITY)
RAW = "raw"  # the unit's own signal of the pollutant
GROWTH = "growth"  # raw x k(RH): the linear form of the Köhler growth of particles
OXIDANT = "ox"  # the oxidant signal, which reacts to ozone and NO2
MAX_HUMIDITY = 0.95  # k(RH) is capped here, where the growth term explodes


def share_present(part: pd.DataFrame, pollutant: str, column: str) -> float:
    """Share of the hours with a ``pollutant`` value that also have ``column``."""
    if column not in part or pollutant not in part:
        return 0.0
    has = part[pollutant].notna()
    return float(part.loc[has, column].notna().mean()) if has.any() else 0.0


def calibration_terms(
    pollutant: str, first: pd.DataFrame, deployed: pd.DataFrame, min_share: float
) -> tuple[str, ...]:
    """Inputs of a unit's calibration: Köhler growth for PM2.5, the oxidant for NO2 if present."""
    if pollutant == "pm25":
        return (RAW, GROWTH, *WEATHER)
    terms: list[str] = [RAW]
    if pollutant == "no2" and all(
        share_present(p, pollutant, OXIDANT) >= min_share for p in (first, deployed)
    ):
        terms.append(OXIDANT)
    return (*terms, *WEATHER)


def term_frame(part: pd.DataFrame, pollutant: str, terms: Sequence[str]) -> pd.DataFrame:
    """The calibration inputs of ``part`` as columns named after the terms."""
    columns: dict[str, np.ndarray] = {}
    for term in terms:
        if term == RAW:
            columns[term] = part[pollutant].to_numpy(float)
        elif term == GROWTH:
            h = np.clip(part[HUMIDITY].to_numpy(float) / 100.0, 0.0, MAX_HUMIDITY)
            columns[term] = part[pollutant].to_numpy(float) * h**2 / (1.0 - h)
        else:
            columns[term] = part[term].to_numpy(float)
    return pd.DataFrame(columns, index=part.index)


def _design(inputs: pd.DataFrame) -> np.ndarray:
    return np.column_stack([inputs.to_numpy(float), np.ones(len(inputs))])


def fit_inputs(
    inputs: pd.DataFrame, target: np.ndarray, weights: np.ndarray | None = None
) -> np.ndarray | None:
    """Weighted least-squares coefficients of ``target ~ inputs + 1``; None if too few rows."""
    design = _design(inputs)
    ok = np.isfinite(design).all(axis=1) & np.isfinite(target)
    if weights is not None:
        ok &= np.isfinite(weights) & (weights > 0)
    if ok.sum() < 2 * design.shape[1] + 2:
        return None
    root = np.sqrt(weights[ok]) if weights is not None else np.ones(int(ok.sum()))
    coefficients, *_ = np.linalg.lstsq(design[ok] * root[:, None], target[ok] * root, rcond=None)
    return np.asarray(coefficients, dtype=float)


def apply_inputs(inputs: pd.DataFrame, coefficients: np.ndarray) -> np.ndarray:
    """Calibrated values; missing where any input is missing."""
    return np.asarray(_design(inputs) @ coefficients, dtype=float)


def level_change(
    values: np.ndarray, against: np.ndarray, base: np.ndarray, late: np.ndarray, min_hours: int
) -> float:
    """``(mean values / mean against in late) / (the same in base) - 1``; NaN if unusable.

    Only hours where both series are present count, and each window needs ``min_hours``.
    """
    both = np.isfinite(values) & np.isfinite(against)
    ratios = []
    for window in (base, late):
        ok = both & window
        if ok.sum() < min_hours:
            return math.nan
        below = float(against[ok].mean())
        above = float(values[ok].mean())
        if below <= 0 or above <= 0:
            return math.nan
        ratios.append(above / below)
    return ratios[1] / ratios[0] - 1.0


def ratio_change(
    values: np.ndarray, against: np.ndarray, base: np.ndarray, late: np.ndarray, min_hours: int
) -> float:
    """Network consensus: ``median(values / against)`` in late over the same in base, minus 1."""
    ok = np.isfinite(values) & np.isfinite(against) & (against > 0)
    medians = []
    for window in (base, late):
        use = ok & window
        if use.sum() < min_hours:
            return math.nan
        medians.append(float(np.median(values[use] / against[use])))
    return medians[1] / medians[0] - 1.0 if medians[0] > 0 and medians[1] > 0 else math.nan


def kalman_final_gain(
    values: np.ndarray, expected: np.ndarray, base: np.ndarray, start: int, q: float, scale: float
) -> float:
    """The last gain of the Kalman tracker of ``values = g * expected``, started at ``start``.

    The measurement noise is ``scale`` times the variance of ``values - expected`` in the
    baseline window. Returns 1 when that variance cannot be computed.
    """
    residual = (values - expected)[base]
    residual = residual[np.isfinite(residual)]
    if len(residual) < 2:
        return 1.0
    noise = scale * float(np.var(residual))
    if not noise > 0:
        return 1.0
    gains = baselines.kalman_gain(values, expected, q, noise, start=start)
    return float(gains[-1])


def ks_statistic(first: np.ndarray, later: np.ndarray, min_values: int = 24) -> float:
    """Two-sample Kolmogorov-Smirnov statistic; NaN when a sample has too few values."""
    a, b = first[np.isfinite(first)], later[np.isfinite(later)]
    if len(a) < min_values or len(b) < min_values:
        return math.nan
    return float(stats.ks_2samp(a, b).statistic)


def importance_weights(
    first_target: np.ndarray, late_estimate: np.ndarray, bins: int, low: float, high: float
) -> np.ndarray:
    """Weights ``p_late(y) / p_first(y)`` for the first-campaign rows, clipped to [low, high].

    Both densities are histograms over ``bins`` equal bins spanning the pooled range. Rows
    without a target get weight 1 (they are left out of the fit anyway).
    """
    a = first_target[np.isfinite(first_target)]
    b = late_estimate[np.isfinite(late_estimate)]
    weights = np.ones(len(first_target))
    if len(a) == 0 or len(b) == 0:
        return weights
    pooled = np.concatenate([a, b])
    edges = np.linspace(float(pooled.min()), float(pooled.max()), bins + 1)
    if not edges[-1] > edges[0]:
        return weights
    p_first = np.histogram(a, edges)[0] / len(a)
    p_late = np.histogram(b, edges)[0] / len(b)
    ok = np.isfinite(first_target)
    where = np.clip(np.searchsorted(edges, first_target[ok], side="right") - 1, 0, bins - 1)
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = p_late[where] / p_first[where]
    weights[ok] = np.clip(np.nan_to_num(ratio, nan=1.0, posinf=high), low, high)
    return weights


def expanded_uncertainty(estimate: np.ndarray, truth: np.ndarray, limit: float) -> float:
    """Relative expanded uncertainty at ``limit`` (EC Guide to the Demonstration of Equivalence).

    Orthogonal regression of ``estimate`` on ``truth`` gives slope ``b1`` and intercept ``b0``;
    ``u^2 = RSS / (n - 2) + (b0 + (b1 - 1) * limit)^2`` with no reference uncertainty, and the
    result is ``2 * u / limit``.
    """
    ok = np.isfinite(estimate) & np.isfinite(truth)
    if ok.sum() < 3:
        return math.nan
    x, y = truth[ok], estimate[ok]
    sxx = float(np.sum((x - x.mean()) ** 2))
    syy = float(np.sum((y - y.mean()) ** 2))
    sxy = float(np.sum((x - x.mean()) * (y - y.mean())))
    if sxy == 0:
        return math.nan
    b1 = (syy - sxx + math.sqrt((syy - sxx) ** 2 + 4 * sxy**2)) / (2 * sxy)
    b0 = float(y.mean()) - b1 * float(x.mean())
    rss = float(np.sum((y - b0 - b1 * x) ** 2))
    u2 = rss / (len(x) - 2) + (b0 + (b1 - 1) * limit) ** 2
    return 2 * math.sqrt(u2) / limit


def daily_means(
    times: pd.Series, estimate: np.ndarray, truth: np.ndarray, min_hours: int
) -> tuple[np.ndarray, np.ndarray]:
    """Daily means (UTC days) of both series over hours where both are present."""
    ok = np.isfinite(estimate) & np.isfinite(truth)
    days = pd.to_datetime(times, utc=True).dt.floor("D").to_numpy()
    frame = pd.DataFrame({"day": days[ok], "estimate": estimate[ok], "truth": truth[ok]})
    grouped = frame.groupby("day").agg(
        estimate=("estimate", "mean"), truth=("truth", "mean"), hours=("truth", "size")
    )
    full = grouped[grouped["hours"] >= min_hours]
    return full["estimate"].to_numpy(float), full["truth"].to_numpy(float)
