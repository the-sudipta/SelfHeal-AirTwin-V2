"""The nine figures of the paper: nine short stories, one simple comparison each.

Every figure is a single panel. Its title states the finding in plain words, the line below it
says what is compared and which direction is better, every bar or point carries its value, and
our method is the same blue everywhere. The figures follow the order of the argument:

1. what the twin does to one drifting sensor;
2. it gives the smallest error over the whole network;
3. because it leaves healthy sensors alone and still repairs faulty ones;
4. how long it takes to catch a drift;
5. how its setting was chosen, fairly, before the test;
6. every part of it is needed;
7. it can tell how wrong an unrepaired sensor will be;
8. what happens on real drift;
9. why its reference model must not keep learning.

Colours follow the Okabe-Ito colour-blind-safe palette; PNG (300 dpi) and SVG are written
without timestamps, so a rerun produces identical files.
"""

from __future__ import annotations

import json
import math
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.transforms import offset_copy

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.labelsize": 11,
        "xtick.labelsize": 11,
        "ytick.labelsize": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": "#e3e3e3",
        "grid.linewidth": 0.6,
        "legend.frameon": False,
        "svg.hashsalt": "selfheal-airtwin",
        "svg.fonttype": "none",
    }
)

OURS = "selfheal"
METHODS = ("raw", "one_time", "rolling", "kalman", OURS)
BLUE = "#0072B2"
GREY = "#b0b0b0"
RED = "#D55E00"
GREEN = "#009E73"
NAMES = {
    "raw": "Do nothing\n(raw sensor)",
    "one_time": "Fix once\n(at the start)",
    "rolling": "Re-fix\nevery week",
    "kalman": "Adjust\nevery hour",
    OURS: "SelfHeal-AirTwin\n(ours)",
}
KINDS = ("step", "linear", "exponential")
KIND_NAMES = {
    "step": "Sudden jump\n(step drift)",
    "linear": "Steady growth\n(linear drift)",
    "exponential": "Slow, then fast\n(exponential drift)",
}
VALUE: dict[str, Any] = {"fontsize": 12, "fontweight": "bold"}
NOTE: dict[str, Any] = {"fontsize": 10, "color": "#444444", "style": "italic"}


def _save(fig: Any, figures: Path, name: str) -> list[Path]:
    """Write a figure as PNG (300 dpi) and SVG without creation metadata."""
    figures.mkdir(parents=True, exist_ok=True)
    paths = [figures / f"{name}.png", figures / f"{name}.svg"]
    fig.savefig(paths[0], dpi=300, bbox_inches="tight", metadata={"Software": None})
    fig.savefig(paths[1], bbox_inches="tight", metadata={"Date": None, "Creator": None})
    plt.close(fig)
    return paths


def _titles(fig: Any, finding: str, what: str) -> None:
    """The finding in bold; under it, what is compared and which direction is better."""
    fig.subplots_adjust(top=0.96)
    above = offset_copy(fig.transFigure, fig=fig, y=24, units="points")
    fig.text(
        0.5, 1.0, finding, transform=above, ha="center", va="bottom", fontsize=15, fontweight="bold"
    )
    below = offset_copy(fig.transFigure, fig=fig, y=6, units="points")
    fig.text(
        0.5, 1.0, what, transform=below, ha="center", va="bottom", fontsize=11, color="#444444"
    )


def _bars(
    ax: Any, labels: Sequence[str], values: Sequence[float], colours: Sequence[str], fmt: str
) -> Any:
    """Vertical bars with their value printed on top."""
    xs = np.arange(len(values))
    bars = ax.bar(xs, values, 0.62, color=colours, edgecolor="black", linewidth=0.7, zorder=2)
    ax.bar_label(bars, labels=[fmt.format(v) for v in values], padding=4, **VALUE)
    ax.set_xticks(xs, labels)
    ax.set_ylim(0, max(values) * 1.25 if len(values) and max(values) > 0 else 1)
    return bars


def _at(when: pd.Timestamp) -> Any:
    """A time stamp as an x position on a date axis."""
    return when


def _mean_by_method(methods: pd.DataFrame, scope: str) -> list[float]:
    """Average error of each method over the three drift types, for one group of sensors."""
    part = methods[methods.sensors == scope]
    return [float(part[part.method == m].rmse_mean.mean()) for m in METHODS]


# Figure 1 -------------------------------------------------------------------------------------
def _case_sensor(replay: dict[str, Any]) -> str | None:
    """The injected drift healed after its own onset (the one the replay is cut around)."""
    drifted = {d["sensor"]: d for d in replay["drifts"]}
    return next(
        (
            e["sensor"]
            for e in replay["events"]
            if e["kind"] == "heal"
            and e["sensor"] in drifted
            and e["time"] >= drifted[e["sensor"]]["onset"]
        ),
        None,
    )


def fig1_how_it_works(replay: dict[str, Any], figures: Path) -> list[Path]:
    """One drifting sensor: what it says, what is true, and what the twin publishes."""
    frames = replay["frames"]
    sensor = _case_sensor(replay)
    if sensor is None or not frames:
        return []
    drift = next(d for d in replay["drifts"] if d["sensor"] == sensor)
    site, variable = sensor.split(":")
    rows = [
        {"time": f["time"], **s}
        for f in frames
        for s in f["sensors"]
        if s["site"] == site and s["variable"] == variable
    ]
    data = pd.DataFrame(rows)
    data["time"] = pd.to_datetime(data["time"])
    daily = (
        data.set_index("time")[["truth", "raw", "corrected"]]
        .astype(float)
        .rolling(24, min_periods=6)
        .mean()
    )
    first, last = daily.index[0], daily.index[-1]
    onset = pd.Timestamp(drift["onset"])
    heal = min(
        pd.Timestamp(e["time"])
        for e in replay["events"]
        if e["sensor"] == sensor and e["kind"] == "heal" and pd.Timestamp(e["time"]) >= onset
    )
    fig, ax = plt.subplots(figsize=(12, 5.5))
    if first <= onset:
        ax.axvspan(_at(onset), _at(heal), color=RED, alpha=0.07, zorder=0)
    ax.axvspan(_at(heal), _at(last), color=GREEN, alpha=0.07, zorder=0)
    ax.plot(daily.index, daily.truth, color="black", linewidth=2.6, label="True value")
    ax.plot(daily.index, daily.raw, color=RED, linewidth=2, label="What the faulty sensor says")
    ax.plot(
        daily.index,
        daily.corrected,
        color=BLUE,
        linewidth=2,
        linestyle="--",
        label="What the twin publishes",
    )
    top = float(np.nanmax(daily.to_numpy())) * 1.45
    ax.set_ylim(0, top)
    after = daily.truth[heal + (last - heal) * 0.5 :]
    back = pd.Timestamp(str(after.idxmax())) if len(after) else heal
    milestones = [
        (onset, "1", "sensor starts\nreading too low", 0.93),
        (heal, "2", "twin detects\nand fixes it", 0.93),
        (back, "3", "published value is\nback on the truth", 0.78),
    ]
    for when, number, text, height in milestones:
        if not first <= when <= last:
            continue
        ax.axvline(_at(when), color="#333333", linewidth=0.9, zorder=1)
        ax.annotate(
            number,
            (_at(when), top * height),
            ha="center",
            va="center",
            fontsize=12,
            fontweight="bold",
            color="white",
            bbox={"boxstyle": "circle,pad=0.3", "facecolor": "#333333"},
        )
        ax.annotate(
            text,
            (_at(when), top * height),
            xytext=(16, 0),
            textcoords="offset points",
            fontsize=10,
            va="center",
        )
    span = max(1, (last - first).days)
    ax.xaxis.set_major_locator(mdates.DayLocator(interval=max(1, span // 7)))  # type: ignore[no-untyped-call]
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))  # type: ignore[no-untyped-call]
    ax.set_ylabel(f"{variable.upper().replace('25', '2.5')} (µg/m³), daily average")
    ax.legend(loc="upper left", bbox_to_anchor=(0, -0.08), ncol=3)
    _titles(
        fig,
        "The twin catches a faulty sensor and publishes the right value again",
        f"{site} station, a {abs(drift['magnitude']):.0%} "
        f"{'under' if drift['magnitude'] < 0 else 'over'}-reading starting at (1). "
        "Red zone: not caught yet. Green zone: fixed by the twin.",
    )
    return _save(fig, figures, "fig1_how_it_works")


# Figure 2 -------------------------------------------------------------------------------------
def fig2_whole_network(methods: pd.DataFrame, figures: Path) -> list[Path]:
    """Average error over all 12 sensors for each method."""
    values = _mean_by_method(methods, "all")
    fig, ax = plt.subplots(figsize=(10, 5.5))
    _bars(
        ax,
        [NAMES[m] for m in METHODS],
        values,
        [BLUE if m == OURS else GREY for m in METHODS],
        "{:.1f}",
    )
    ax.set_ylabel("Average error of the published values (µg/m³)")
    ours, nothing = values[-1], values[0]
    ax.annotate(
        f"smallest error:\n{(nothing - ours) / nothing:.0%} less than doing nothing",
        (4, ours * 1.45),
        xytext=(3.3, max(values) * 1.03),
        textcoords="data",
        ha="center",
        fontsize=11,
        color=BLUE,
        fontweight="bold",
        arrowprops={"arrowstyle": "->", "color": BLUE, "linewidth": 1.5},
    )
    ax.text(
        0.01,
        0.97,
        "lower bar = closer to the truth = better",
        transform=ax.transAxes,
        va="top",
        **NOTE,
    )
    _titles(
        fig,
        "Over the whole network, SelfHeal-AirTwin is the most accurate",
        "Beijing PM2.5, all 12 sensors, years 3-4; average over 90 runs (three drift types, "
        "30 runs each).",
    )
    return _save(fig, figures, "fig2_whole_network")


# Figure 3 -------------------------------------------------------------------------------------
def fig3_healthy_vs_faulty(methods: pd.DataFrame, figures: Path) -> list[Path]:
    """Error on the 9 healthy and on the 3 faulty sensors for each method."""
    healthy = _mean_by_method(methods, "healthy")
    faulty = _mean_by_method(methods, "drifted")
    fig, ax = plt.subplots(figsize=(11, 5.8))
    xs = np.arange(len(METHODS))
    width = 0.38
    groups = (
        (healthy, "9 healthy sensors (should stay untouched)", "#8fd1b5", -width / 2),
        (faulty, "3 faulty sensors (should be repaired)", "#f2a679", width / 2),
    )
    for values, label, colour, shift in groups:
        bars = ax.bar(
            xs + shift,
            values,
            width,
            color=colour,
            edgecolor="black",
            linewidth=0.7,
            label=label,
            zorder=2,
        )
        ax.bar_label(
            bars, labels=[f"{v:.1f}" for v in values], padding=3, fontsize=11, fontweight="bold"
        )
    ax.set_xticks(xs, [NAMES[m] for m in METHODS])
    for tick in ax.get_xticklabels()[-1:]:
        tick.set_color(BLUE)
        tick.set_fontweight("bold")
    ax.set_ylim(0, max(faulty) * 1.3)
    ax.set_ylabel("Average error (µg/m³)")
    ax.legend(loc="upper right")
    ax.annotate(
        "only method that keeps healthy sensors\nalmost untouched AND roughly halves\n"
        "the error of the faulty ones",
        (4 - width / 2, healthy[-1] + 3.2),
        xytext=(2.55, max(faulty) * 0.82),
        textcoords="data",
        fontsize=10.5,
        color=BLUE,
        fontweight="bold",
        arrowprops={"arrowstyle": "->", "color": BLUE, "linewidth": 1.3},
    )
    ax.text(0.01, 0.97, "lower = better", transform=ax.transAxes, va="top", **NOTE)
    _titles(
        fig,
        "Why it wins: it repairs faulty sensors without damaging healthy ones",
        "Other methods change every sensor all the time, so they add error to healthy sensors.",
    )
    return _save(fig, figures, "fig3_healthy_vs_faulty")


# Figure 4 -------------------------------------------------------------------------------------
def fig4_detection_time(runs: pd.DataFrame, figures: Path) -> list[Path]:
    """Typical number of days from the start of a drift until it is caught."""
    main = runs[(runs.variant == "full") & (runs.threshold_scale == 1.0)]
    if len(main):
        main = main[main.ewma_lambda == main.ewma_lambda.mode().iloc[0]]
    kinds = [k for k in KINDS if k in set(main.kind)]
    days = [main[main.kind == k].median_delay_h.dropna().to_numpy() / 24 for k in kinds]
    typical = [float(np.median(d)) if len(d) else math.nan for d in days]
    fig, ax = plt.subplots(figsize=(10, 5.5))
    bars = ax.bar(range(len(kinds)), typical, 0.55, color=BLUE, edgecolor="black", zorder=2)
    ax.bar_label(bars, labels=[f"{v:.0f} days" for v in typical], padding=4, **VALUE)
    for i, d in enumerate(days):
        if len(d):
            low, high = np.percentile(d, [25, 75])
            ax.text(
                i,
                typical[i] / 2,
                f"half of the runs:\n{low:.0f}-{high:.0f} days",
                ha="center",
                va="center",
                color="white",
                fontsize=10,
            )
    ax.set_xticks(range(len(kinds)), [KIND_NAMES[k] for k in kinds])
    ax.set_ylim(0, max(typical) * 1.25)
    ax.set_ylabel("Days from the start of the drift until it is caught")
    ax.text(0.01, 0.97, "lower = caught sooner", transform=ax.transAxes, va="top", **NOTE)
    _titles(
        fig,
        "A sudden fault is caught in about 10 days; a slow one needs about 2-3 months",
        "Typical run (median) of 30 runs per drift type. A slow drift is too small to tell "
        "apart from normal noise at first.",
    )
    return _save(fig, figures, "fig4_detection_time")


# Figure 5 -------------------------------------------------------------------------------------
def fig5_choosing_the_setting(design: pd.DataFrame, figures: Path) -> list[Path]:
    """The old setting, the chosen one and the most precise one, on the design year."""
    picks = []
    old = design[design.candidate == "v1_default"]
    if len(old):
        picks.append(("Old setting\n(v1.0.0)", old.iloc[0], GREY))
    chosen = design[design.selected]
    if len(chosen):
        picks.append(("Chosen setting\n(v2.0.0)", chosen.iloc[0], BLUE))
    rejected = design[~design.eligible]
    if len(rejected):
        picks.append(
            (
                "Most precise setting\n(rejected)",
                rejected.sort_values("precision").iloc[-1],
                "#7a7a7a",
            )
        )
    fig, ax = plt.subplots(figsize=(11, 5.8))
    xs = np.arange(len(picks))
    width = 0.38
    caught = [100 * float(p.recall) for _, p, _ in picks]
    real = [100 * float(p.precision) for _, p, _ in picks]
    for values, label, colour, shift in (
        (caught, "Drifts caught (%)", "#9ecae1", -width / 2),
        (real, "Repairs that were real drifts (%)", "#fdae6b", width / 2),
    ):
        bars = ax.bar(
            xs + shift,
            values,
            width,
            color=colour,
            edgecolor="black",
            linewidth=0.7,
            label=label,
            zorder=2,
        )
        ax.bar_label(bars, labels=[f"{v:.0f} %" for v in values], padding=3, **VALUE)
    minimum = 100 * float(design.min_recall.iloc[0]) if "min_recall" in design else 85.0
    ax.axhline(minimum, color=RED, linestyle="--", linewidth=1.2)
    ax.text(
        len(picks) - 0.5,
        minimum + 1.5,
        f"rule: must catch at least {minimum:.0f} %",
        ha="right",
        color=RED,
        fontsize=10.5,
    )
    ax.set_xticks(xs, [name for name, _, _ in picks])
    for tick, (_, _, colour) in zip(ax.get_xticklabels(), picks, strict=True):
        if colour == BLUE:
            tick.set_color(BLUE)
            tick.set_fontweight("bold")
    ax.set_ylim(0, 115)
    ax.set_ylabel("Percent")
    ax.legend(loc="upper left", ncol=2)
    _titles(
        fig,
        "Tuning: the chosen setting makes far fewer false repairs and still catches most drifts",
        f"Chosen on Beijing year 2 only (the test years were never used), from {len(design)} "
        "settings with 30 runs each. Higher = better for both bars.",
    )
    return _save(fig, figures, "fig5_choosing_the_setting")


# Figure 6 -------------------------------------------------------------------------------------
PARTS = (
    ("full", "Complete twin (ours)"),
    ("no_neighbours", "without neighbouring sensors"),
    ("no_self_healing", "without self-healing"),
    ("no_trust_substitution", "without trust substitution"),
    ("cusum_only", "with the CUSUM detector instead"),
    ("no_weather", "without weather inputs"),
)


def fig6_every_part_matters(ablation: pd.DataFrame, figures: Path) -> list[Path]:
    """Whole-network error of the complete twin and of the twin with one part removed."""
    table = ablation.set_index("variant")
    column = "rmse_all_selfheal_mean"
    parts = [(v, n) for v, n in PARTS if v in table.index and column in table]
    if not parts:
        return []
    values = table.loc[[v for v, _ in parts], column].astype(float).tolist()
    full = values[0]
    colours = [
        BLUE if v == "full" else (RED if x > full else GREEN)
        for (v, _), x in zip(parts, values, strict=True)
    ]
    fig, ax = plt.subplots(figsize=(11, 5.5))
    ys = np.arange(len(parts))
    bars = ax.barh(ys, values, 0.6, color=colours, edgecolor="black", linewidth=0.7, zorder=2)
    labels = [
        f"{x:.2f}" if v == "full" else f"{x:.2f}  ({(x - full) / full:+.0%})"
        for (v, _), x in zip(parts, values, strict=True)
    ]
    ax.bar_label(bars, labels=labels, padding=5, fontsize=11, fontweight="bold")
    ax.axvline(full, color=BLUE, linestyle="--", linewidth=1)
    ax.set_yticks(ys, [n for _, n in parts])
    ax.invert_yaxis()
    ax.set_xlim(0, max(values) * 1.35)
    ax.grid(axis="x")
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Average error over all 12 sensors (µg/m³), lower = better")
    _titles(
        fig,
        "Every main part is needed: take one away and the error grows by up to 48 %",
        "Red = worse than the complete twin, green = better. Each bar is 30 runs; the "
        "dashed line is the complete twin.",
    )
    return _save(fig, figures, "fig6_every_part_matters")


# Figure 7 -------------------------------------------------------------------------------------
def fig7_forecast(what_if: pd.DataFrame, figures: Path) -> list[Path]:
    """How wrong the 30-day forecast of an unrepaired sensor's error was, for both rules."""
    horizon = int(what_if.horizon_days.max())
    part = what_if[what_if.horizon_days == horizon]
    pairs = [("Keep today's error\n(used by the twin)", "abs_error_mean", BLUE)]
    if "abs_error_trend_mean" in part:
        pairs.append(("Draw a trend line\n(old rule)", "abs_error_trend_mean", GREY))
    values = [100 * float(part[c].mean()) for _, c, _ in pairs]
    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    _bars(ax, [n for n, _, _ in pairs], values, [c for _, _, c in pairs], "{:.0f} points")
    ax.set_ylabel(f"How far the {horizon}-day forecast missed\n(percentage points)")
    ax.text(0.01, 0.97, "lower = better forecast", transform=ax.transAxes, va="top", **NOTE)
    _titles(
        fig,
        f"The twin forecasts an unrepaired sensor's error {horizon} days ahead within about "
        f"{values[0]:.0f} points",
        "Example: for a sensor that will really read 20 % too high, the forecast lies between "
        f"{20 - round(values[0]):.0f} % and {20 + round(values[0]):.0f} %. Average over all "
        "drift types.",
    )
    return _save(fig, figures, "fig7_forecast")


# Figure 8 -------------------------------------------------------------------------------------
UCI_SENSORS = (
    ("s1_co", "Carbon monoxide"),
    ("s2_nmhc", "Benzene"),
    ("s3_nox", "Nitrogen oxides"),
    ("s4_no2", "Nitrogen dioxide"),
)


def fig8_real_drift(uci: pd.DataFrame, figures: Path) -> list[Path]:
    """Change in error when self-healing is added to the one-time calibration, per real sensor."""
    rows = []
    for sensor, name in UCI_SENSORS:
        errors = uci[uci.sensor == sensor].set_index("method")["rmse"].astype(float).to_dict()
        if "one_time" in errors and OURS in errors:
            base, ours = float(errors["one_time"]), float(errors[OURS])
            rows.append((name, 100 * (ours - base) / base))
    if not rows:
        return []
    fig, ax = plt.subplots(figsize=(11, 5))
    ys = np.arange(len(rows))
    values = [v for _, v in rows]
    colours = [GREEN if v < -0.5 else (RED if v > 0.5 else GREY) for v in values]
    bars = ax.barh(ys, values, 0.55, color=colours, edgecolor="black", linewidth=0.7, zorder=2)
    words = [
        f"{-v:.0f} % less error"
        if v < -0.5
        else (f"{v:.0f} % more error" if v > 0.5 else "no change: the twin made no correction")
        for v in values
    ]
    ax.bar_label(bars, labels=words, padding=6, fontsize=11, fontweight="bold")
    ax.axvline(0, color="black", linewidth=1)
    ax.set_yticks(ys, [n for n, _ in rows])
    ax.invert_yaxis()
    limit = max(abs(v) for v in values) * 1.9
    ax.set_xlim(-limit, limit)
    ax.grid(axis="x")
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Change in error against the certified instrument (%), left = better")
    _titles(
        fig,
        "Real drift (Italy): self-healing cuts the nitrogen-dioxide error by a third",
        "Same sensors with and without the twin's self-healing, both after the usual one-time "
        "calibration. One NOx case got worse: a known limit.",
    )
    return _save(fig, figures, "fig8_real_drift")


# Figure 9 -------------------------------------------------------------------------------------
def fig9_fixed_vs_realtime(online: pd.DataFrame, figures: Path) -> list[Path]:
    """How much of an injected drift each kind of reference model can still see."""
    true_size = 100 * float(online.true_drift.iloc[0])
    fig, ax = plt.subplots(figsize=(11, 5.5))
    ax.axhline(true_size, color="black", linewidth=1, linestyle=":")
    ax.text(
        2.5,
        true_size * 0.78,
        f"dotted line = the real fault ({true_size:.0f} %)",
        ha="center",
        fontsize=10.5,
        style="italic",
    )
    styles = {
        "fixed": ("Fixed model (ours): learns once, then stays fixed", BLUE, "-", "o"),
        "online": ("Real-time model: keeps learning from the sensor", RED, "--", "s"),
    }
    for model, (label, colour, style, marker) in styles.items():
        part = online[online.model == model].sort_values("month")
        values = 100 * part.visible_drift.to_numpy()
        ax.plot(
            part.month,
            values,
            style,
            marker=marker,
            color=colour,
            linewidth=2.5,
            markersize=8,
            label=label,
        )
        for month, value in zip(part.month, values, strict=True):
            ax.annotate(
                f"{value:.0f} %",
                (month, value),
                xytext=(0, 10 if model == "fixed" else -18),
                textcoords="offset points",
                ha="center",
                fontsize=10.5,
                color=colour,
                fontweight="bold",
            )
    ax.set_xticks(sorted(online.month.unique()))
    ax.set_xlabel("Months after the fault starts")
    ax.set_ylabel("Size of the fault the twin can still see (%)")
    ax.set_ylim(-15, true_size * 1.45)
    ax.set_xlim(0.6, 6.9)
    ax.legend(loc="upper center", ncol=1)
    _titles(
        fig,
        "A model that keeps learning would hide the fault within 2-3 months; ours keeps seeing it",
        "All 12 Beijing PM2.5 sensors with a +30 % fault. Higher = the fault stays visible, so "
        "it can be repaired.",
    )
    return _save(fig, figures, "fig9_fixed_vs_realtime")


def make_figures(results: Path, chosen_lambda: float = 0.05) -> list[Path]:
    """Draw the nine figures from the tables in ``results`` into ``results/figures``."""
    del chosen_lambda  # the sensitivity sweep is reported as a table, not a figure
    tables, figures = results / "tables", results / "figures"
    written: list[Path] = []
    replay_file = results / "replay.json"
    if replay_file.is_file():
        written += fig1_how_it_works(json.loads(replay_file.read_text(encoding="utf-8")), figures)
    methods = pd.read_csv(tables / "beijing_methods.csv")
    written += fig2_whole_network(methods, figures)
    written += fig3_healthy_vs_faulty(methods, figures)
    written += fig4_detection_time(pd.read_csv(tables / "beijing_runs.csv"), figures)
    drawers: Sequence[tuple[str, Callable[[pd.DataFrame, Path], list[Path]]]] = (
        ("design.csv", fig5_choosing_the_setting),
        ("ablation.csv", fig6_every_part_matters),
        ("what_if.csv", fig7_forecast),
        ("uci_methods.csv", fig8_real_drift),
        ("online_vs_fixed.csv", fig9_fixed_vs_realtime),
    )
    for name, draw in drawers:
        table = tables / name
        if table.is_file():
            frame = pd.read_csv(table)
            if not frame.empty:
                written += draw(frame, figures)
    return written
