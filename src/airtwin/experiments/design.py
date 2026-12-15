"""The design study: how the detector and healer settings were chosen, on Beijing year 2 only.

Year 1 trains the expected-value models (as in every experiment). Drifts are injected into
year 2 with the same seeded plan as the evaluation, and each candidate detector setting runs
on the same drifts. The rule fixed before looking at the evaluation years: among candidates
that catch at least ``min_recall`` of the drifts, choose the highest F1. Years 3-4, where the
paper's results come from, are never used here.

The table also compares the two what-if rules (hold the current error, or extrapolate the
trend of corrections) on the same checks.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import replace
from typing import TypeVar

import numpy as np
import pandas as pd

from airtwin.config import Config, DesignCandidate, TwinConfig
from airtwin.experiments import runner
from airtwin.experiments.ablation import FULL
from airtwin.stream.memory_stream import TIMESTAMP

DETECTION = ("recall", "precision", "f1", "false_alarms_per_1000h", "median_delay_h")
ERRORS = (
    "rmse_drifted_selfheal",
    "rmse_healthy_selfheal",
    "rmse_all_selfheal",
    "correct_drifted_selfheal",
    "correct_healthy_selfheal",
    "correct_all_selfheal",
)
SETTINGS = (
    "method",
    "ewma_limit",
    "cusum_h",
    "confirm_hours",
    "smooth_hours",
    "ewma_lambda",
    "fit_model",
    "track",
    "track_q",
)
WHAT_IF_HORIZON_DAYS = 30
T = TypeVar("T")


def _keep(value: T | None, default: T) -> T:
    """A candidate's own setting, or the configured one when the candidate leaves it out."""
    return default if value is None else value


def candidate_twin(twin: TwinConfig, candidate: DesignCandidate) -> TwinConfig:
    """The twin settings with one candidate's detector and healer."""
    drift = replace(
        twin.drift,
        method=candidate.method,
        ewma_limit=candidate.ewma_limit,
        cusum_h=candidate.cusum_h,
        confirm_hours=candidate.confirm_hours,
        smooth_hours=candidate.smooth_hours,
        ewma_lambda=candidate.ewma_lambda,
        common_mode=_keep(candidate.common_mode, twin.drift.common_mode),
    )
    heal = replace(
        twin.heal,
        fit_model=candidate.fit_model,
        track=candidate.track,
        track_q=candidate.track_q,
        min_effect=_keep(candidate.min_effect, twin.heal.min_effect),
        min_improvement=_keep(candidate.min_improvement, twin.heal.min_improvement),
    )
    return replace(twin, drift=drift, heal=heal)


def design_config(cfg: Config) -> Config:
    """The configuration with drift onsets planned inside the design year."""
    design = cfg.experiments.design
    beijing = replace(
        cfg.experiments.beijing,
        evaluation_start=design.start,
        min_hours_after_onset=design.min_hours_after_onset,
    )
    return replace(cfg, experiments=replace(cfg.experiments, beijing=beijing))


def design_context(cfg: Config) -> runner.BeijingContext:
    """The shared Beijing context cut to the design year (nothing from year 3 on)."""
    design = cfg.experiments.design
    ctx = runner.build_beijing_context(cfg, [FULL])
    hours = int(np.searchsorted(ctx.times.to_numpy(), np.datetime64(design.end)))
    keep = ctx.frame[TIMESTAMP] < design.end
    times = ctx.times[:hours]
    return replace(
        ctx,
        frame=ctx.frame[keep].reset_index(drop=True),
        times=times,
        truth={k: v[:hours] for k, v in ctx.truth.items()},
        eval_start=int(np.searchsorted(times.to_numpy(), np.datetime64(design.start))),
    )


def summarise_candidate(
    candidate: DesignCandidate, results: Sequence[runner.RunResult]
) -> dict[str, float | str | int]:
    """Mean detection, error and what-if accuracy of one candidate over its runs."""
    metrics = pd.DataFrame([r.metrics for r in results])
    row: dict[str, float | str | int] = {"candidate": candidate.name}
    row.update({name: getattr(candidate, name) for name in SETTINGS})
    row["runs"] = len(results)
    for column in (*DETECTION, *ERRORS):
        row[column] = float(metrics[column].mean())
    checks = runner.what_if_checks(results)
    at_horizon = checks[checks.horizon_days == WHAT_IF_HORIZON_DAYS] if len(checks) else checks
    row["what_if_error_hold"] = float(at_horizon.abs_error.mean()) if len(checks) else math.nan
    row["what_if_error_trend"] = (
        float(at_horizon.abs_error_trend.mean()) if len(checks) else math.nan
    )
    return row


def select(table: pd.DataFrame, min_recall: float, chosen: TwinConfig) -> pd.DataFrame:
    """Mark eligible candidates, the one the rule selects, and the one the configuration uses."""
    out = table.copy()
    out["min_recall"] = min_recall
    out["eligible"] = out.recall >= min_recall
    best = out[out.eligible].f1.idxmax() if out.eligible.any() else None
    out["selected"] = out.index == best
    drift, heal = chosen.drift, chosen.heal
    match = (
        (out.method == drift.method)
        & np.isclose(out.ewma_limit, drift.ewma_limit)
        & np.isclose(out.cusum_h, drift.cusum_h)
        & (out.confirm_hours == drift.confirm_hours)
        & (out.smooth_hours == drift.smooth_hours)
        & np.isclose(out.ewma_lambda, drift.ewma_lambda)
        & (out.fit_model == heal.fit_model)
        & (out.track == heal.track)
        & np.isclose(out.track_q, heal.track_q)
    )
    # settings added in v4; tables without them used the values of the time (the defaults)
    limits = {"min_effect": heal.min_effect, "min_improvement": heal.min_improvement}
    for column, value in limits.items():
        if column in out:
            match &= np.isclose(out[column], value)
    if "common_mode" in out:
        match &= out.common_mode == drift.common_mode
    out["in_config"] = match
    return out


def run_design(
    cfg: Config,
    smoke: bool,
    progress: Callable[[str], None] = print,
    names: Sequence[str] | None = None,
) -> pd.DataFrame:
    """Run every candidate (or the named ones) on the design year and return the design table."""
    design = cfg.experiments.design
    if names is None and smoke:
        names = cfg.experiments.smoke.design_candidates
    unknown = set(names or ()) - {c.name for c in design.candidates}
    if unknown:
        raise ValueError(f"unknown design candidates: {sorted(unknown)}")
    candidates = [c for c in design.candidates if names is None or c.name in names]
    seeds = cfg.experiments.smoke.seeds if smoke else design.seeds
    base = design_config(cfg)
    ctx = design_context(base)
    kinds = base.experiments.beijing.drift_types
    scenarios = [runner.Scenario(kind, seed) for kind in kinds for seed in range(seeds)]
    rows = []
    for candidate in candidates:
        twin = candidate_twin(base.twin, candidate)
        cand_ctx = replace(ctx, cfg=replace(base, twin=twin))
        results = runner.run_scenarios(cand_ctx, scenarios, f"design {candidate.name}", progress)
        row = summarise_candidate(candidate, results)
        row.update(
            {
                "min_effect": twin.heal.min_effect,
                "min_improvement": twin.heal.min_improvement,
                "common_mode": twin.drift.common_mode,
            }
        )
        rows.append(row)
    return select(pd.DataFrame(rows), design.min_recall, cfg.twin)
