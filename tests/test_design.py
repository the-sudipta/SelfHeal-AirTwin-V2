from datetime import datetime
from pathlib import Path

import pandas as pd

from airtwin.config import DesignCandidate, load_config
from airtwin.experiments.design import candidate_twin, design_config, select

CFG = load_config(Path(__file__).resolve().parents[1] / "configs" / "default.yaml")


def test_candidate_sets_its_detector_and_healer_settings() -> None:
    candidate = DesignCandidate("x", "both", 7.0, 50.0, 48, 36, 0.2, "ratio", True, 1e-7)
    twin = candidate_twin(CFG.twin, candidate)
    drift, heal = twin.drift, twin.heal
    assert (drift.method, drift.ewma_limit, drift.cusum_h) == ("both", 7.0, 50.0)
    assert (drift.confirm_hours, drift.smooth_hours, drift.ewma_lambda) == (48, 36, 0.2)
    assert (heal.fit_model, heal.track, heal.track_q) == ("ratio", True, 1e-7)
    assert heal.fit_hours == CFG.twin.heal.fit_hours  # everything else is unchanged


def test_design_never_reaches_the_evaluation_years() -> None:
    design = CFG.experiments.design
    assert design.end <= CFG.experiments.beijing.evaluation_start
    cfg = design_config(CFG)
    assert cfg.experiments.beijing.evaluation_start == design.start
    assert cfg.experiments.beijing.min_hours_after_onset == design.min_hours_after_onset
    assert design.start > datetime(2014, 3, 1)  # after the calibration year


def test_rule_picks_highest_f1_among_candidates_with_enough_recall() -> None:
    table = pd.DataFrame(
        {
            "candidate": ["a", "b", "c"],
            "method": [CFG.twin.drift.method, "ewma", "both"],
            "ewma_limit": [CFG.twin.drift.ewma_limit, 6.0, 8.0],
            "cusum_h": [30.0, 30.0, 30.0],
            "confirm_hours": [24, 72, 24],
            "smooth_hours": [24, 24, 24],
            "ewma_lambda": [CFG.twin.drift.ewma_lambda] * 3,
            "fit_model": [CFG.twin.heal.fit_model] * 3,
            "track": [CFG.twin.heal.track] * 3,
            "track_q": [CFG.twin.heal.track_q] * 3,
            "recall": [0.86, 0.70, 0.99],
            "f1": [0.50, 0.72, 0.15],
        }
    )
    out = select(table, 0.85, CFG.twin)
    assert list(out.eligible) == [True, False, True]
    assert list(out.selected) == [True, False, False]  # b has a higher F1 but misses drifts
    assert list(out.in_config) == [True, False, False]
    assert set(out.min_recall) == {0.85}


def test_configured_detector_is_one_of_the_candidates() -> None:
    names = [c.name for c in CFG.experiments.design.candidates]
    assert len(names) == len(set(names))
    drift, heal = CFG.twin.drift, CFG.twin.heal
    chosen = (
        drift.method,
        drift.ewma_limit,
        drift.confirm_hours,
        drift.smooth_hours,
        drift.ewma_lambda,
        heal.fit_model,
        heal.track,
        heal.track_q,
    )
    assert any(
        (
            c.method,
            c.ewma_limit,
            c.confirm_hours,
            c.smooth_hours,
            c.ewma_lambda,
            c.fit_model,
            c.track,
            c.track_q,
        )
        == chosen
        for c in CFG.experiments.design.candidates
    )
    assert set(CFG.experiments.smoke.design_candidates) <= set(names)


def test_candidate_overrides_acceptance_and_common_shift_only_when_given() -> None:
    plain = DesignCandidate("p", "ewma", 6.0, 30.0, 24, 24, 0.1, "ratio", True, 1e-7)
    strict = DesignCandidate(
        "s", "ewma", 6.0, 30.0, 24, 24, 0.1, "ratio", True, 1e-7, 0.2, 0.45, True
    )
    kept = candidate_twin(CFG.twin, plain)
    assert kept.heal.min_effect == CFG.twin.heal.min_effect
    assert kept.heal.min_improvement == CFG.twin.heal.min_improvement
    assert kept.drift.common_mode == CFG.twin.drift.common_mode
    changed = candidate_twin(CFG.twin, strict)
    assert (changed.heal.min_effect, changed.heal.min_improvement) == (0.2, 0.45)
    assert changed.drift.common_mode is True
