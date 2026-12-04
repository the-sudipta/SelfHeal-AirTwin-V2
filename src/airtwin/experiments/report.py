"""The README results block and the web-twin replay file, built from the result tables.

The figures are drawn by :mod:`airtwin.experiments.figures`; ``make_figures`` is re-exported
here so the command line has one module to call.
"""

from __future__ import annotations

import json
import math
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pandas as pd

from airtwin.experiments.figures import make_figures as make_figures

METHOD_LABELS = {
    "raw": "Raw",
    "one_time": "One-time calibration",
    "rolling": "Rolling recalibration",
    "kalman": "Kalman gain tracking",
    "selfheal": "SelfHeal-AirTwin",
}
START, END = "<!-- results:start -->", "<!-- results:end -->"


def _fmt(value: float, digits: int = 2) -> str:
    """Number for a Markdown table; NaN shown as a dash."""
    return "-" if not math.isfinite(value) else f"{value:.{digits}f}"


def results_markdown(results: Path) -> str:
    """The README results block, built only from the result tables."""
    tables = results / "tables"
    uci = pd.read_csv(tables / "uci_methods.csv")
    det = pd.read_csv(tables / "beijing_detection.csv")
    methods = pd.read_csv(tables / "beijing_methods.csv")
    ablation = pd.read_csv(tables / "ablation.csv")
    order = list(METHOD_LABELS)
    lines = [
        "### UCI Air Quality (real drift): RMSE against the reference analyzer",
        "",
        "| Sensor | " + " | ".join(METHOD_LABELS[m] for m in order) + " |",
        "|---|" + "---|" * len(order),
    ]
    for sensor, part in uci.groupby("sensor", sort=True):
        values = part.set_index("method").rmse
        lines.append(
            f"| {sensor} | " + " | ".join(_fmt(values.get(m, math.nan)) for m in order) + " |"
        )
    lines += [
        "",
        "### Beijing PM2.5 (injected drift, years 3-4): detection, mean over runs",
        "",
        "| Drift | Runs | Recall | Precision | False alarms / 1,000 h | Median delay (h) |",
        "|---|---|---|---|---|---|",
    ]
    for _, row in det.iterrows():
        lines.append(
            f"| {row.kind} | {int(row.runs)} | {_fmt(row.recall_mean)} | "
            f"{_fmt(row.precision_mean)} | {_fmt(row.false_alarms_per_1000h_mean)} | "
            f"{_fmt(row.median_delay_h_mean, 0)} |"
        )
    titles = {
        "drifted": "drifting sensors",
        "healthy": "healthy sensors",
        "all": "all sensors",
    }
    for scope, title in titles.items():
        lines += [
            "",
            f"### Beijing PM2.5: RMSE of published values, {title} (µg/m³, mean [95% CI])",
            "",
            "| Drift | " + " | ".join(METHOD_LABELS[m] for m in order) + " |",
            "|---|" + "---|" * len(order),
        ]
        for kind, part in methods[methods.sensors == scope].groupby("kind", sort=True):
            cells = []
            for m in order:
                r = part[part.method == m].iloc[0]
                cells.append(
                    f"{_fmt(r.rmse_mean, 1)} [{_fmt(r.rmse_ci_low, 1)}, {_fmt(r.rmse_ci_high, 1)}]"
                )
            lines.append(f"| {kind} | " + " | ".join(cells) + " |")
    if "correct_mean" in methods:
        lines += [
            "",
            "### Beijing PM2.5: hours with a correct published value, all sensors "
            "(%, within 25 % of the true value or 5 µg/m³)",
            "",
            "| Drift | " + " | ".join(METHOD_LABELS[m] for m in order) + " |",
            "|---|" + "---|" * len(order),
        ]
        for kind, part in methods[methods.sensors == "all"].groupby("kind", sort=True):
            cells = [_fmt(100 * part[part.method == m].correct_mean.iloc[0], 1) for m in order]
            lines.append(f"| {kind} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "### Ablation (mean over runs)",
        "",
        "| Variant | F1 | False alarms / 1,000 h | RMSE drifted | RMSE healthy | RMSE all |",
        "|---|---|---|---|---|---|",
    ]
    for _, row in ablation.iterrows():
        lines.append(
            f"| {row.variant} | {_fmt(row.f1_mean)} | "
            f"{_fmt(row.false_alarms_per_1000h_mean)} | "
            f"{_fmt(row.rmse_drifted_selfheal_mean, 1)} | "
            f"{_fmt(row.rmse_healthy_selfheal_mean, 1)} | "
            f"{_fmt(row.rmse_all_selfheal_mean, 1)} |"
        )
    lines += _transfer_markdown(tables, order)
    lines += [
        "",
        "All numbers are produced by `airtwin reproduce`; statistics, figures and the "
        "full tables are listed in [results/README.md](results/README.md).",
    ]
    return "\n".join(lines)


def _transfer_markdown(tables: Path, order: list[str]) -> list[str]:
    """Two README tables for the transfer test (the twin unchanged on the US network)."""
    if not (tables / "transfer_methods.csv").exists():
        return []  # the transfer section is optional in the configuration
    methods = pd.read_csv(tables / "transfer_methods.csv")
    det = pd.read_csv(tables / "transfer_detection.csv")
    lines = [
        "",
        "### Transfer test, Las Vegas PM2.5 (USA, every setting unchanged): detection",
        "",
        "| Drift | Runs | Recall | Precision | False alarms / 1,000 h | Median delay (h) |",
        "|---|---|---|---|---|---|",
    ]
    for _, row in det.iterrows():
        lines.append(
            f"| {row.kind} | {int(row.runs)} | {_fmt(row.recall_mean)} | "
            f"{_fmt(row.precision_mean)} | {_fmt(row.false_alarms_per_1000h_mean)} | "
            f"{_fmt(row.median_delay_h_mean, 0)} |"
        )
    lines += [
        "",
        "### Transfer test, Las Vegas PM2.5: RMSE of published values, all sensors "
        "(µg/m³, mean [95% CI])",
        "",
        "| Drift | " + " | ".join(METHOD_LABELS[m] for m in order) + " |",
        "|---|" + "---|" * len(order),
    ]
    for kind, part in methods[methods.sensors == "all"].groupby("kind", sort=True):
        cells = []
        for m in order:
            r = part[part.method == m].iloc[0]
            cells.append(
                f"{_fmt(r.rmse_mean, 2)} [{_fmt(r.rmse_ci_low, 2)}, {_fmt(r.rmse_ci_high, 2)}]"
            )
        lines.append(f"| {kind} | " + " | ".join(cells) + " |")
    return lines


def update_readme(readme: Path, block: str) -> None:
    """Replace the text between the results markers in the README."""
    text = readme.read_text(encoding="utf-8")
    if START not in text or END not in text:
        raise ValueError(f"{readme} lacks the {START} / {END} markers")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    readme.write_text(f"{head}{START}\n{block}\n{END}{tail}", encoding="utf-8")


def write_replay(replay: dict[str, Any], paths: Sequence[Path]) -> None:
    """Write the web-twin replay as compact JSON to every given path."""
    text = json.dumps(replay, separators=(",", ":"), sort_keys=True)
    for path in paths:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + "\n", encoding="utf-8")
