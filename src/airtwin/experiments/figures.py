"""The ten figures of the paper and the slides.

Each figure shows one part of the result, with a different measure where it helps, so the
figures do not repeat each other:

1. ``fig1_workflow``: the digital-twin loop (diagram);
2. ``fig2_case_study``: one drifting sensor, its drift score and the repair over time;
3. ``fig3_correct_hours``: share of hours with a correct published value, per method;
4. ``fig4_detection_time``: the three drift shapes and the days until each is detected;
5. ``fig5_detectors``: recall, precision, F1 and false alarms of three drift detectors;
6. ``fig6_ablation``: share of correct hours with one part of the twin removed;
7. ``fig7_forecast``: forecast against actual sensor error 30 days later;
8. ``fig8_real_drift``: R² against the reference analyzer on real drift (UCI);
9. ``fig9_fixed_vs_realtime``: a fixed against a real-time reference model;
10. ``fig10_transfer``: error left by each method in Beijing and, unchanged, in Las Vegas.

The paper uses figures 1, 2, 3, 4, 6, 8 and 10; figures 5, 7 and 9 are supplementary material.

The figures carry no titles or explanations: those belong in the caption. They carry axis
labels with units, legends, panel letters and the value of every bar or point. Our method is
the same blue everywhere; colours follow the Okabe-Ito colour-blind-safe palette. PNG
(300 dpi) and SVG are written without timestamps, so a rerun produces identical files.
"""

from __future__ import annotations

import itertools
import json
import math
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "axes.labelsize": 11.5,
        "xtick.labelsize": 10.5,
        "ytick.labelsize": 10.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": "#e6e6e6",
        "grid.linewidth": 0.6,
        "legend.frameon": False,
        "legend.fontsize": 10.5,
        "svg.hashsalt": "selfheal-airtwin",
        "svg.fonttype": "none",
    }
)

OURS = "selfheal"
METHODS = ("raw", "one_time", "rolling", "kalman", OURS)
NAMES = {
    "raw": "No\ncorrection",
    "one_time": "One-time\ncalibration",
    "rolling": "Weekly\nrecalibration",
    "kalman": "Continuous\nrecalibration",
    OURS: "SelfHeal-AirTwin",
}
BLUE, ORANGE, GREEN, SKY = "#0072B2", "#D55E00", "#009E73", "#56B4E9"
YELLOW, PINK, GREY, DARK = "#E69F00", "#CC79A7", "#9a9a9a", "#333333"
METHOD_COLOURS = {
    "raw": "#d9d9d9",
    "one_time": "#bdbdbd",
    "rolling": "#969696",
    "kalman": "#737373",
}
KINDS = ("step", "linear", "exponential")
KIND_NAMES = {"step": "Step", "linear": "Linear", "exponential": "Exponential"}
KIND_COLOURS = {"step": PINK, "linear": YELLOW, "exponential": SKY}
VALUE: dict[str, Any] = {"fontsize": 9.5, "fontweight": "bold"}


def _save(fig: Any, figures: Path, name: str) -> list[Path]:
    """Write a figure as PNG (300 dpi) and SVG without creation metadata."""
    figures.mkdir(parents=True, exist_ok=True)
    paths = [figures / f"{name}.png", figures / f"{name}.svg"]
    fig.savefig(paths[0], dpi=300, bbox_inches="tight", metadata={"Software": None})
    fig.savefig(paths[1], bbox_inches="tight", metadata={"Date": None, "Creator": None})
    plt.close(fig)
    return paths


def _panel(ax: Any, letter: str) -> None:
    """Panel letter in the top-left corner, outside the plotting area."""
    ax.text(-0.07, 1.04, f"({letter})", transform=ax.transAxes, fontsize=12.5, fontweight="bold")


def _ours_tick(ax: Any) -> None:
    """Our method's tick label in bold blue."""
    for tick in ax.get_xticklabels():
        if tick.get_text() == NAMES[OURS]:
            tick.set_color(BLUE)
            tick.set_fontweight("bold")


def _guides(ax: Any, xs: Sequence[float], ys: Sequence[float], colour: str) -> None:
    """Faint lines from each point to both axes, so a value can be read off either axis."""
    left, bottom = ax.get_xlim()[0], ax.get_ylim()[0]
    for x, y in zip(xs, ys, strict=True):
        if math.isfinite(y):
            ax.plot([x, x], [bottom, y], color=colour, alpha=0.18, linewidth=0.9, zorder=1)
            ax.plot([left, x], [y, y], color=colour, alpha=0.18, linewidth=0.9, zorder=1)


def _at(when: pd.Timestamp) -> Any:
    """A time stamp as an x position on a date axis."""
    return when


def _marker(ax: Any, x: Any, y: float, number: str) -> None:
    """A numbered black circle: an identification mark explained in the caption."""
    ax.annotate(
        number,
        (x, y),
        ha="center",
        va="center",
        fontsize=10.5,
        fontweight="bold",
        color="white",
        bbox={"boxstyle": "circle,pad=0.25", "facecolor": DARK, "edgecolor": DARK},
        annotation_clip=False,
        zorder=5,
    )


# Figure 1: the digital-twin loop --------------------------------------------------------------
def _box(ax: Any, x: float, y: float, w: float, h: float, text: str, colour: str) -> None:
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.008,rounding_size=0.018",
            facecolor="white",
            edgecolor=colour,
            linewidth=1.8,
        )
    )
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=10.5)


def _arrow(ax: Any, start: tuple[float, float], end: tuple[float, float], **style: Any) -> None:
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=14,
            linewidth=1.5,
            color=style.pop("color", DARK),
            **style,
        )
    )


def fig1_workflow(figures: Path) -> list[Path]:
    """The loop that makes the system a digital twin, from sensors back to sensors."""
    fig, ax = plt.subplots(figsize=(13, 5.6))
    ax.set_xlim(-0.005, 1.015)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.add_patch(
        FancyBboxPatch(
            (0.385, 0.08),
            0.25,
            0.84,
            boxstyle="round,pad=0.006,rounding_size=0.02",
            facecolor="#eef5fb",
            edgecolor=BLUE,
            linewidth=1.4,
            linestyle="--",
        )
    )
    ax.text(0.51, 0.885, "Twin engine (every hour)", ha="center", fontsize=11, fontweight="bold")
    _box(ax, 0.015, 0.62, 0.15, 0.2, "12 low-cost\nPM2.5 sensors", ORANGE)
    _box(ax, 0.2, 0.62, 0.15, 0.2, "Kafka\n+\nSpark Structured\nStreaming", GREY)
    steps = [
        ("1  Expected value\nLightGBM, from neighbours", 0.70),
        ("2  Drift detector\nEWMA drift score", 0.51),
        ("3  Self-healer\nratio gain, tracked hourly", 0.32),
        ("4  Trust substitution\nexpected value while unsure", 0.13),
    ]
    for text, y in steps:
        _box(ax, 0.405, y, 0.21, 0.14, text, BLUE)
    for (_, upper), (_, lower) in itertools.pairwise(steps):
        _arrow(ax, (0.51, upper), (0.51, lower + 0.14))
    outputs = [
        ("Published values\n(public, API)", 0.70, GREEN),
        ("3D web twin\n(live view)", 0.43, GREEN),
        ("Maintenance list\n+ 30-day what-if", 0.16, PINK),
    ]
    for text, y, colour in outputs:
        _box(ax, 0.68, y, 0.17, 0.15, text, colour)
        _arrow(ax, (0.635, 0.5), (0.68, y + 0.075))
    _box(ax, 0.88, 0.16, 0.115, 0.15, "Technician\nvisit", PINK)
    _arrow(ax, (0.165, 0.72), (0.2, 0.72))
    _arrow(ax, (0.35, 0.72), (0.405, 0.77))
    _arrow(ax, (0.85, 0.235), (0.88, 0.235))
    # the loop back to the physical sensors runs under everything else
    loop: dict[str, Any] = {"color": PINK, "linewidth": 1.5, "linestyle": (0, (4, 3))}
    ax.plot([0.9375, 0.9375], [0.16, 0.03], **loop)
    ax.plot([0.9375, 0.09], [0.03, 0.03], **loop)
    _arrow(ax, (0.09, 0.03), (0.09, 0.62), linestyle=(0, (4, 3)), color=PINK)
    return _save(fig, figures, "fig1_workflow")


# Figure 2: one drifting sensor ----------------------------------------------------------------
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


def fig2_case_study(replay: dict[str, Any], figures: Path) -> list[Path]:
    """True, sensor and published values of one drifting sensor, and its drift score."""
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
    hourly = data.set_index("time")[["truth", "raw", "corrected", "score"]].astype(float)
    daily = hourly.rolling(24, min_periods=6).mean()
    first, last = daily.index[0], daily.index[-1]
    onset = pd.Timestamp(drift["onset"])
    heal = min(
        pd.Timestamp(e["time"])
        for e in replay["events"]
        if e["sensor"] == sensor and e["kind"] == "heal" and pd.Timestamp(e["time"]) >= onset
    )
    after = daily.truth[heal + (last - heal) * 0.5 :]
    back = pd.Timestamp(str(after.idxmax())) if len(after) else heal
    fig, (top, bottom) = plt.subplots(
        2, 1, figsize=(12, 7.2), sharex=True, gridspec_kw={"height_ratios": [2.3, 1]}
    )
    for ax in (top, bottom):
        if first <= onset:
            ax.axvspan(_at(onset), _at(heal), color=ORANGE, alpha=0.07, zorder=0)
        ax.axvspan(_at(heal), _at(last), color=GREEN, alpha=0.07, zorder=0)
        for when in (onset, heal, back):
            if first <= when <= last:
                ax.axvline(_at(when), color=DARK, linewidth=0.8, zorder=1)
    top.plot(daily.index, daily.truth, color="black", linewidth=2.6, label="True value")
    top.plot(daily.index, daily.raw, color=ORANGE, linewidth=2, label="Sensor reading")
    top.plot(
        daily.index,
        daily.corrected,
        color=BLUE,
        linewidth=2,
        linestyle="--",
        label="Published by SelfHeal-AirTwin",
    )
    ceiling = float(np.nanmax(daily[["truth", "raw", "corrected"]].to_numpy())) * 1.2
    top.set_ylim(0, ceiling)
    for number, when in (("1", onset), ("2", heal), ("3", back)):
        if first <= when <= last:
            _marker(top, _at(when), ceiling * 1.04, number)
    top.set_ylabel(f"{variable.upper().replace('25', '2.5')} (µg/m³)\n24-hour mean")
    top.legend(loc="upper left", ncol=3, bbox_to_anchor=(0, 1.0))
    _panel(top, "a")
    bottom.plot(hourly.index, hourly.score, color=BLUE, linewidth=1.4, label="Drift score")
    bottom.axhline(1.0, color=ORANGE, linestyle="--", linewidth=1.4, label="Alarm limit (1.0)")
    bottom.set_ylim(0, max(1.6, float(np.nanmax(hourly.score.to_numpy())) * 1.1))
    bottom.set_ylabel("Drift score")
    bottom.legend(loc="upper left", ncol=2)
    _panel(bottom, "b")
    span = max(1, (last - first).days)
    bottom.xaxis.set_major_locator(mdates.DayLocator(interval=max(1, span // 7)))  # type: ignore[no-untyped-call]
    bottom.xaxis.set_major_formatter(mdates.DateFormatter("%d %b %Y"))  # type: ignore[no-untyped-call]
    bottom.set_xlabel("Date")
    fig.subplots_adjust(hspace=0.18)
    return _save(fig, figures, "fig2_case_study")


# Figure 3: share of hours with a correct value ------------------------------------------------
def fig3_correct_hours(methods: pd.DataFrame, figures: Path) -> list[Path]:
    """Share of hours whose published value is correct, for each method and sensor group."""
    if "correct_mean" not in methods:
        return []
    groups = [
        ("all", "All 12 sensors", BLUE),
        ("healthy", "9 healthy sensors", GREEN),
        ("drifted", "3 drifting sensors", ORANGE),
    ]
    fig, ax = plt.subplots(figsize=(12, 5.6))
    xs = np.arange(len(METHODS))
    width = 0.26
    for i, (scope, label, colour) in enumerate(groups):
        part = methods[methods.sensors == scope]
        values = [100 * float(part[part.method == m].correct_mean.mean()) for m in METHODS]
        bars = ax.bar(
            xs + (i - 1) * width,
            values,
            width,
            color=colour,
            alpha=1.0 if scope == "all" else 0.75,
            edgecolor="black",
            linewidth=0.6,
            label=label,
            zorder=2,
        )
        ax.bar_label(bars, labels=[f"{v:.0f}" for v in values], padding=2, **VALUE)
    ax.set_xticks(xs, [NAMES[m] for m in METHODS])
    _ours_tick(ax)
    ax.set_ylim(0, 112)
    ax.set_yticks(range(0, 101, 20))
    ax.set_ylabel("Hours with a correct published value (%)")
    ax.legend(loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.1))
    return _save(fig, figures, "fig3_correct_hours")


# Figure 4: drift shapes and detection time ----------------------------------------------------
def _shape(kind: str, days: np.ndarray, ramp_days: float, exp_rate: float) -> np.ndarray:
    """Drift strength in [0, 1] of each kind (same formula as the drift injection)."""
    x = np.clip(days / ramp_days, 0.0, 1.0)
    if kind == "step":
        return np.ones_like(x)
    if kind == "linear":
        return x
    return np.asarray(np.expm1(exp_rate * x) / math.expm1(exp_rate))


def fig4_detection_time(
    runs: pd.DataFrame, figures: Path, ramp_hours: int, exp_rate: float
) -> list[Path]:
    """Left: how each drift kind grows. Right: days from drift start to detection."""
    main = runs[(runs.variant == "full") & (runs.threshold_scale == 1.0)]
    if "ewma_lambda" in main and main.ewma_lambda.nunique() > 1:
        main = main[main.ewma_lambda == main.ewma_lambda.mode().iloc[0]]
    kinds = [k for k in KINDS if k in set(main.kind)]
    if not kinds:
        return []
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1, 1.15]}
    )
    days = np.linspace(-10, 120, 600)
    size = 30.0
    for kind in kinds:
        strength = np.where(days >= 0, _shape(kind, days, ramp_hours / 24, exp_rate), 0.0)
        left.plot(
            days, size * strength, color=KIND_COLOURS[kind], linewidth=2.6, label=KIND_NAMES[kind]
        )
    left.axvline(0, color=DARK, linewidth=0.8)
    left.set_xlim(-10, 120)
    left.set_ylim(0, size * 1.25)
    left.set_xlabel("Days after the drift starts")
    left.set_ylabel("Sensor error (% of the true value)")
    left.legend(loc="upper left", ncol=3)
    _panel(left, "a")
    delays = [main[main.kind == k].median_delay_h.dropna().to_numpy() / 24 for k in kinds]
    positions = np.arange(1, len(kinds) + 1)
    box = right.boxplot(
        delays,
        positions=positions,
        widths=0.5,
        patch_artist=True,
        showfliers=False,
        medianprops={"color": "black", "linewidth": 2},
    )
    for patch, kind in zip(box["boxes"], kinds, strict=True):
        patch.set_facecolor(KIND_COLOURS[kind])
        patch.set_alpha(0.55)
    rng = np.random.default_rng(0)
    for pos, values, kind in zip(positions, delays, kinds, strict=True):
        jitter = rng.uniform(-0.13, 0.13, len(values))
        right.scatter(
            pos + jitter,
            values,
            s=16,
            color=KIND_COLOURS[kind],
            edgecolor="black",
            linewidth=0.4,
            zorder=3,
        )
        if len(values):
            median = float(np.median(values))
            right.annotate(
                f"{median:.0f} d",
                (pos + 0.27, median),
                va="center",
                fontsize=10.5,
                fontweight="bold",
            )
    right.set_xticks(positions, [KIND_NAMES[k] for k in kinds])
    right.set_xlim(0.4, len(kinds) + 0.75)
    right.set_ylim(0, None)
    right.set_ylabel("Days until the drift is detected")
    right.set_xlabel("Drift type")
    _panel(right, "b")
    fig.subplots_adjust(wspace=0.28)
    return _save(fig, figures, "fig4_detection_time")


# Figure 5: three drift detectors --------------------------------------------------------------
DETECTORS = (
    ("full", "EWMA\n(SelfHeal-AirTwin)", BLUE),
    ("cusum_only", "CUSUM", GREY),
)  # EWMA + CUSUM (variant with_cusum) alarms exactly when CUSUM does, so it is not drawn


def fig5_detectors(ablation: pd.DataFrame, figures: Path) -> list[Path]:
    """Recall, precision and F1 (left) and false alarms (right) of three drift detectors."""
    table = ablation.set_index("variant")
    rows = [(v, name, c) for v, name, c in DETECTORS if v in table.index]
    if len(rows) < 2:
        return []
    fig, (left, right) = plt.subplots(
        1, 2, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1.7, 1]}
    )
    measures = [("recall_mean", "Recall"), ("precision_mean", "Precision"), ("f1_mean", "F1 score")]
    xs = np.arange(len(measures))
    width = 0.8 / len(rows)
    for i, (variant, name, colour) in enumerate(rows):
        scores = table.loc[variant, [m for m, _ in measures]].to_numpy(dtype=float)
        values = [100 * v for v in scores]
        bars = left.bar(
            xs + (i - (len(rows) - 1) / 2) * width,
            values,
            width,
            color=colour,
            edgecolor="black",
            linewidth=0.6,
            label=name.replace("\n", " "),
            zorder=2,
        )
        left.bar_label(bars, labels=[f"{v:.0f}" for v in values], padding=2, **VALUE)
    left.set_xticks(xs, [label for _, label in measures])
    left.set_ylim(0, 115)
    left.set_yticks(range(0, 101, 20))
    left.set_ylabel("Score (%)")
    left.legend(loc="upper center", ncol=len(rows), bbox_to_anchor=(0.5, 1.12))
    _panel(left, "a")
    picked = [v for v, _, _ in rows]
    alarms = table.loc[picked, "false_alarms_per_1000h_mean"].astype(float).tolist()
    bars = right.bar(
        np.arange(len(rows)),
        alarms,
        0.6,
        color=[c for _, _, c in rows],
        edgecolor="black",
        linewidth=0.6,
        zorder=2,
    )
    right.bar_label(bars, labels=[f"{v:.2f}" for v in alarms], padding=2, **VALUE)
    right.set_xticks(np.arange(len(rows)), [name for _, name, _ in rows])
    right.set_ylim(0, max(alarms) * 1.2 if max(alarms) > 0 else 1)
    right.set_ylabel("False alarms per 1,000 sensor-hours")
    _panel(right, "b")
    fig.subplots_adjust(wspace=0.25)
    return _save(fig, figures, "fig5_detectors")


# Figure 6: ablation ---------------------------------------------------------------------------
PARTS = (
    ("full", "Complete SelfHeal-AirTwin"),
    ("no_neighbours", "Without neighbouring sensors"),
    ("no_self_healing", "Without self-healing"),
    ("no_tracking", "Without hourly tracking"),
    ("linear_fit", "Slope fit instead of ratio"),
    ("no_trust_substitution", "Without trust substitution"),
    ("no_weather", "Without weather inputs"),
)


def fig6_ablation(ablation: pd.DataFrame, figures: Path) -> list[Path]:
    """Share of correct hours, all sensors and drifting sensors, with one part removed."""
    table = ablation.set_index("variant")
    groups = [
        ("correct_all_selfheal_mean", "All 12 sensors", BLUE),
        ("correct_drifted_selfheal_mean", "3 drifting sensors", ORANGE),
    ]
    parts = [(v, n) for v, n in PARTS if v in table.index]
    if any(c not in table for c, _, _ in groups) or not parts:
        return []
    fig, ax = plt.subplots(figsize=(11.5, 5.6))
    ys = np.arange(len(parts))
    height = 0.38
    for i, (column, label, colour) in enumerate(groups):
        values = (100 * table.loc[[v for v, _ in parts], column].astype(float)).tolist()
        full = values[0]
        bars = ax.barh(
            ys + (i - 0.5) * height,
            values,
            height,
            color=colour,
            alpha=1.0 if i == 0 else 0.75,
            edgecolor="black",
            linewidth=0.6,
            label=label,
            zorder=2,
        )
        labels = [
            f"{x:.0f}" if v == "full" else f"{x:.0f}  ({x - full:+.0f})"
            for (v, _), x in zip(parts, values, strict=True)
        ]
        ax.bar_label(bars, labels=labels, padding=4, fontsize=9.5, fontweight="bold")
    ax.set_yticks(ys, [n for _, n in parts])
    ax.get_yticklabels()[0].set_color(BLUE)
    ax.get_yticklabels()[0].set_fontweight("bold")
    ax.invert_yaxis()
    ax.set_xlim(0, 112)
    ax.set_xticks(range(0, 101, 20))
    ax.grid(axis="x")
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Hours with a correct published value (%)")
    ax.legend(loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.1))
    return _save(fig, figures, "fig6_ablation")


# Figure 7: forecast against what happened -----------------------------------------------------
def fig7_forecast(checks: pd.DataFrame, figures: Path) -> list[Path]:
    """Each check: the error forecast 30 days ahead against the error the sensor really had."""
    if checks.empty:
        return []
    horizon = int(checks.horizon_days.max())
    part = checks[checks.horizon_days == horizon].dropna(subset=["actual"])
    actual = 100 * part.actual.to_numpy(dtype=float)
    series = [("projected", "Hold the current error (SelfHeal-AirTwin)", BLUE, "o")]
    if "projected_trend" in part:
        series.append(("projected_trend", "Extend the recent trend", GREY, "^"))
    fig, ax = plt.subplots(figsize=(7.6, 7))
    limit = 1.15 * float(np.nanmax(np.abs(actual))) if len(actual) else 1.0
    for column, label, colour, marker in reversed(series):
        forecast = 100 * part[column].to_numpy(dtype=float)
        shown = np.clip(forecast, -limit, limit)
        ax.scatter(
            actual,
            shown,
            s=26,
            marker=marker,
            color=colour,
            alpha=0.75,
            edgecolor="white",
            linewidth=0.4,
            label=label,
            zorder=3 if column == "projected" else 2,
        )
    ax.plot([-limit, limit], [-limit, limit], color="black", linewidth=1, label="Perfect forecast")
    ax.axhline(0, color="#bbbbbb", linewidth=0.7)
    ax.axvline(0, color="#bbbbbb", linewidth=0.7)
    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)
    ax.set_aspect("equal")
    ax.grid(axis="both")
    ax.set_xlabel(f"Actual sensor error after {horizon} days (% of the true value)")
    ax.set_ylabel(f"Forecast sensor error for day {horizon} (% of the true value)")
    handles, labels = ax.get_legend_handles_labels()
    order = [labels.index(lab) for lab in [*(s[1] for s in series), "Perfect forecast"]]
    ax.legend(
        [handles[i] for i in order],
        [labels[i] for i in order],
        loc="upper left",
        fontsize=9.5,
    )
    return _save(fig, figures, "fig7_forecast")


# Figure 8: real drift -------------------------------------------------------------------------
UCI_SENSORS = (
    ("s1_co", "CO"),
    ("s2_nmhc", "Benzene"),
    ("s3_nox", "NOx"),
    ("s4_no2", "NO₂"),
)


def fig8_real_drift(uci: pd.DataFrame, figures: Path) -> list[Path]:
    """R² of each method against the certified analyzer, per real sensor."""
    if "r2" not in uci:
        return []
    sensors = [(s, n) for s, n in UCI_SENSORS if s in set(uci.sensor)]
    methods = [m for m in METHODS if m in set(uci.method)]
    if not sensors or not methods:
        return []
    fig, ax = plt.subplots(figsize=(12.5, 5.4))
    xs = np.arange(len(sensors))
    width = 0.8 / len(methods)
    lowest = 0.0
    for i, method in enumerate(methods):
        values = []
        for sensor, _ in sensors:
            row = uci[(uci.sensor == sensor) & (uci.method == method)]
            values.append(float(row.r2.iloc[0]) if len(row) else math.nan)
        lowest = min(lowest, np.nanmin(values))
        bars = ax.bar(
            xs + (i - (len(methods) - 1) / 2) * width,
            values,
            width,
            color=BLUE if method == OURS else METHOD_COLOURS[method],
            edgecolor="black",
            linewidth=0.6,
            hatch="///" if method == "rolling" else None,
            label=NAMES[method].replace("\n", " ")
            + (" (with reference analyzer)" if method == "rolling" else ""),
            zorder=2,
        )
        ax.bar_label(bars, labels=[f"{v:.2f}" for v in values], padding=2, fontsize=8.5)
    ax.axhline(0, color="black", linewidth=0.9)
    ax.set_xticks(xs, [n for _, n in sensors])
    ax.set_ylim(min(0.0, lowest * 1.25), 1.12)
    ax.set_ylabel("R² against the certified analyzer")
    ax.set_xlabel("Low-cost sensor (UCI Air Quality, real drift)")
    ax.legend(loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.2), fontsize=9.5)
    return _save(fig, figures, "fig8_real_drift")


# Figure 9: fixed against real-time reference model --------------------------------------------
def fig9_fixed_vs_realtime(
    online: pd.DataFrame, example: pd.DataFrame | None, figures: Path
) -> list[Path]:
    """Left: one sensor, both models' expected values. Right: fault still visible per month."""
    panels = 2 if example is not None and not example.empty else 1
    fig, axes = plt.subplots(
        1,
        panels,
        figsize=(13.5 if panels == 2 else 8, 5.3),
        gridspec_kw={"width_ratios": [1.35, 1]} if panels == 2 else None,
        squeeze=False,
    )
    letters = iter("ab")
    if panels == 2:
        assert example is not None
        ax = axes[0][0]
        ax.axvspan(0, float(example.week.max()) + 1, color=ORANGE, alpha=0.06, zorder=0)
        ax.axvline(0, color=DARK, linewidth=0.8)
        ax.plot(example.week, example.truth, color="black", linewidth=2.4, label="True value")
        ax.plot(
            example.week, example.sensor, color=ORANGE, linewidth=2, label="Faulty sensor (+30 %)"
        )
        ax.plot(example.week, example.fixed, color=BLUE, linewidth=2, label="Fixed model (ours)")
        ax.plot(
            example.week,
            example.online,
            color=PINK,
            linewidth=2,
            linestyle="--",
            label="Real-time model",
        )
        top = float(np.nanmax(example[["truth", "sensor", "fixed", "online"]].to_numpy())) * 1.25
        ax.set_ylim(0, top)
        _marker(ax, 0, top * 1.03, "1")
        ax.set_xlim(float(example.week.min()), float(example.week.max()) + 1)
        ax.set_xlabel("Weeks after the fault starts")
        ax.set_ylabel("PM2.5 (µg/m³), weekly mean")
        ax.legend(loc="upper left", ncol=2, fontsize=9.5)
        _panel(ax, next(letters))
    ax = axes[0][-1]
    true_size = 100 * float(online.true_drift.iloc[0])
    ax.axhline(true_size, color="black", linewidth=1.1, linestyle=":", label="Real fault")
    styles = {
        "fixed": ("Fixed model (ours)", BLUE, "-", "o"),
        "online": ("Real-time model", PINK, "--", "s"),
    }
    ax.set_ylim(-10, true_size * 1.4)
    ax.set_xlim(0.5, float(online.month.max()) + 0.5)
    for model, (label, colour, style, marker) in styles.items():
        part = online[online.model == model].sort_values("month")
        values = (100 * part.visible_drift).tolist()
        months = part.month.astype(float).tolist()
        ax.plot(
            months,
            values,
            color=colour,
            linestyle=style,
            marker=marker,
            markersize=7,
            linewidth=2.2,
            label=label,
            zorder=3,
        )
        _guides(ax, months, values, colour)
        for month, value in zip(months, values, strict=True):
            ax.annotate(
                f"{value:.0f}",
                (month, value),
                xytext=(0, 9 if model == "fixed" else -16),
                textcoords="offset points",
                ha="center",
                fontsize=9.5,
                fontweight="bold",
                color=colour,
            )
    ax.axhline(0, color="#bbbbbb", linewidth=0.8)
    ax.set_xticks(range(1, int(online.month.max()) + 1))
    ax.set_xlabel("Months after the fault starts")
    ax.set_ylabel("Fault the model can still see (%)")
    ax.legend(loc="center right", fontsize=9.5)
    _panel(ax, next(letters))
    fig.subplots_adjust(wspace=0.25)
    return _save(fig, figures, "fig9_fixed_vs_realtime")


# Figure 10: the same twin in another country ---------------------------------------------------
def _error_left(methods: pd.DataFrame) -> list[float]:
    """RMSE over all sensors of each method, as % of the RMSE with no correction (mean of kinds)."""
    part = methods[methods.sensors == "all"]
    rmse = {m: float(part[part.method == m].rmse_mean.mean()) for m in METHODS}
    return [100 * rmse[m] / rmse["raw"] for m in METHODS]


def fig10_transfer(beijing: pd.DataFrame, transfer: pd.DataFrame, figures: Path) -> list[Path]:
    """Error each method leaves, relative to no correction, in Beijing and in Las Vegas."""
    cities = [
        (beijing, "Beijing, China (settings chosen here)", BLUE, None),
        (transfer, "Las Vegas, USA (settings unchanged)", SKY, "///"),
    ]
    fig, ax = plt.subplots(figsize=(12, 5.6))
    xs = np.arange(len(METHODS))
    width = 0.38
    top = 100.0
    for i, (methods, label, colour, hatch) in enumerate(cities):
        values = _error_left(methods)
        top = max(top, *values)
        bars = ax.bar(
            xs + (i - 0.5) * width,
            values,
            width,
            color=colour,
            hatch=hatch,
            edgecolor="black",
            linewidth=0.6,
            label=label,
            zorder=2,
        )
        ax.bar_label(bars, labels=[f"{v:.0f}" for v in values], padding=2, **VALUE)
    ax.axhline(100, color=DARK, linewidth=0.9, linestyle=":")
    ax.set_xticks(xs, [NAMES[m] for m in METHODS])
    _ours_tick(ax)
    ax.set_ylim(0, top * 1.15)
    ax.set_ylabel("Error of published values\n(% of the error with no correction)")
    ax.legend(loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.1))
    return _save(fig, figures, "fig10_transfer")


def _table(tables: Path, name: str) -> pd.DataFrame | None:
    """A result table, or None when it is missing or empty."""
    path = tables / name
    if not path.is_file():
        return None
    frame = pd.read_csv(path)
    return None if frame.empty else frame


def make_figures(results: Path, ramp_hours: int = 1440, exp_rate: float = 4.0) -> list[Path]:
    """Draw the ten figures from the tables in ``results`` into ``results/figures``.

    ``ramp_hours`` and ``exp_rate`` are the drift-injection settings, used to draw the drift
    shapes of figure 4.
    """
    tables, figures = results / "tables", results / "figures"
    written = fig1_workflow(figures)
    replay_file = results / "replay.json"
    if replay_file.is_file():
        written += fig2_case_study(json.loads(replay_file.read_text(encoding="utf-8")), figures)
    if (methods := _table(tables, "beijing_methods.csv")) is not None:
        written += fig3_correct_hours(methods, figures)
    if (runs := _table(tables, "beijing_runs.csv")) is not None:
        written += fig4_detection_time(runs, figures, ramp_hours, exp_rate)
    if (ablation := _table(tables, "ablation.csv")) is not None:
        written += fig5_detectors(ablation, figures)
        written += fig6_ablation(ablation, figures)
    if (checks := _table(tables, "what_if_checks.csv")) is not None:
        written += fig7_forecast(checks, figures)
    if (uci := _table(tables, "uci_methods.csv")) is not None:
        written += fig8_real_drift(uci, figures)
    if (online := _table(tables, "online_vs_fixed.csv")) is not None:
        written += fig9_fixed_vs_realtime(online, _table(tables, "online_example.csv"), figures)
    if methods is not None and (transfer := _table(tables, "transfer_methods.csv")) is not None:
        written += fig10_transfer(methods, transfer, figures)
    return written
