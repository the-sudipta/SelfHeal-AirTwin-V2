"""Transfer test: the same twin, untouched, on a sensor network in another country.

Every setting of the twin was chosen on Beijing year 2. Here it runs, unchanged, on hourly PM2.5
from a network of US EPA monitors (``data/transfer``): the first year trains the expected-value
models, the next 30 days learn each sensor's normal residual, and the rest is scored with the
same injected drifts as Beijing (same sizes, shapes and number of drifting sensors). Nothing is
tuned on this network; it is run once. If the twin only worked because its settings fit
Beijing, it would fail here.

Weather is not used on this network: the monitors have no weather at the same sites, and the
Beijing ablation shows the twin does not need it.
"""

from __future__ import annotations

import hashlib
from collections.abc import Callable
from dataclasses import replace
from typing import Any

import pandas as pd

from airtwin.config import Config, TargetSpec, TransferSettings
from airtwin.experiments import runner
from airtwin.experiments.ablation import FULL
from airtwin.experiments.stats import mean_ci
from airtwin.stream.memory_stream import SITE, TIMESTAMP

DETECTION = ("precision", "recall", "f1", "false_alarms_per_1000h", "median_delay_h")
SCORES = ("rmse", "correct", "r2")
SCOPES = ("drifted", "healthy", "all")


def settings(cfg: Config) -> TransferSettings:
    """The transfer section of the configuration (it is optional, so check it is there)."""
    if cfg.experiments.transfer is None:
        raise ValueError("experiments.transfer is missing from the configuration")
    return cfg.experiments.transfer


def load_network(cfg: Config) -> pd.DataFrame:
    """The transfer network in long layout (timestamp, site, variable), after a checksum check."""
    transfer = settings(cfg)
    digest = hashlib.sha256(transfer.file.read_bytes()).hexdigest()
    if digest != transfer.sha256:
        raise ValueError(f"{transfer.file} does not match its SHA-256 in the configuration")
    frame = pd.read_csv(transfer.file, parse_dates=[TIMESTAMP])
    return frame.rename(columns={"site": SITE})


def transfer_target(cfg: Config) -> TargetSpec:
    """The Beijing twin's model inputs, without weather (none is measured at these sites)."""
    beijing = cfg.twin.target("beijing_multisite")
    return replace(
        beijing,
        variables=cfg.experiments.beijing.variables,
        weather=(),
        use_weather=False,
    )


def transfer_config(cfg: Config) -> Config:
    """The Beijing drift protocol, with the evaluation starting where this network's does."""
    transfer = settings(cfg)
    beijing = replace(cfg.experiments.beijing, evaluation_start=transfer.evaluation_start)
    return replace(cfg, experiments=replace(cfg.experiments, beijing=beijing))


def summarise(results: list[runner.RunResult]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Mean and 95% interval of every method's error, and of the twin's detection, per drift."""
    runs = pd.DataFrame([{"kind": r.scenario.kind, **r.metrics} for r in results])
    methods: list[dict[str, Any]] = []
    detection: list[dict[str, Any]] = []
    for kind, part in runs.groupby("kind", sort=True):
        for method in runner.METHODS:
            for scope in SCOPES:
                row: dict[str, Any] = {"kind": kind, "method": method, "sensors": scope}
                for name in SCORES:
                    ci = mean_ci(part[f"{name}_{scope}_{method}"].tolist())
                    row.update(
                        {
                            f"{name}_mean": ci.mean,
                            f"{name}_ci_low": ci.low,
                            f"{name}_ci_high": ci.high,
                        }
                    )
                row["runs"] = len(part)
                methods.append(row)
        found: dict[str, Any] = {"kind": kind}
        for name in DETECTION:
            ci = mean_ci(part[name].tolist())
            found.update(
                {f"{name}_mean": ci.mean, f"{name}_ci_low": ci.low, f"{name}_ci_high": ci.high}
            )
        found["runs"] = len(part)
        detection.append(found)
    return pd.DataFrame(methods), pd.DataFrame(detection)


def run_transfer(
    cfg: Config, smoke: bool, progress: Callable[[str], None] = print
) -> dict[str, pd.DataFrame]:
    """Run the twin and the baselines on the transfer network; return its two result tables."""
    base = transfer_config(cfg)
    exp = base.experiments
    network = load_network(base)
    columns = list(exp.beijing.variables)
    ctx = runner.build_context(base, network, columns, transfer_target(base), [FULL])
    seeds = exp.smoke.seeds if smoke else settings(base).seeds
    scenarios = [
        runner.Scenario(kind, seed) for kind in exp.beijing.drift_types for seed in range(seeds)
    ]
    results = runner.run_scenarios(ctx, scenarios, "transfer", progress)
    methods, detection = summarise(results)
    return {"tables/transfer_methods.csv": methods, "tables/transfer_detection.csv": detection}
