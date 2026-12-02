"""Every figure of the paper, drawn from the result tables so that anyone can read it at a glance.

Each figure states its message in the title, prints the value on every bar or point, says which
direction is better, draws faint guide lines from key points to the axes, and shows our method
in the same strong blue everywhere. Colours follow the Okabe-Ito colour-blind-safe palette;
PNG (300 dpi) and SVG are written without timestamps, so a rerun produces identical files.
"""

from __future__ import annotations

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
from matplotlib.transforms import offset_copy

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": "#d9d9d9",
        "grid.linewidth": 0.6,
        "legend.frameon": False,
        "svg.hashsalt": "selfheal-airtwin",
        "svg.fonttype": "none",
    }
)

OURS = "selfheal"
METHODS = ("raw", "one_time", "rolling", "kalman", OURS)
COLOURS = {
    "raw": "#9a9a9a",
    "one_time": "#E69F00",
    "rolling": "#009E73",
    "kalman": "#CC79A7",
    OURS: "#0072B2",
}
NAMES = {
    "raw": "Raw (no fixing)",
    "one_time": "Fix once (one-time calibration)",
    "rolling": "Re-fix every week (rolling)",
    "kalman": "Adjust every hour (Kalman)",
    OURS: "SelfHeal-AirTwin (ours: fix only when sure)",
}
SHORT = {
    "raw": "Raw",
    "one_time": "Fix once",
    "rolling": "Re-fix weekly",
    "kalman": "Adjust hourly",
    OURS: "Ours",
}
KINDS = ("step", "linear", "exponential")
KIND_NAMES = {
    "step": "Sudden jump\n(step)",
    "linear": "Steady growth\n(linear)",
    "exponential": "Slow, then fast\n(exponential)",
}
GUIDE = {"color": "#7f7f7f", "linewidth": 0.8, "linestyle": "--", "alpha": 0.35, "zorder": 1}
HINT: dict[str, Any] = {"fontsize": 8.5, "color": "#555555", "style": "italic"}


def _save(fig: Any, figures: Path, name: str) -> list[Path]:
    """Write a figure as PNG (300 dpi) and SVG without creation metadata."""
    figures.mkdir(parents=True, exist_ok=True)
    paths = [figures / f"{name}.png", figures / f"{name}.svg"]
    fig.savefig(paths[0], dpi=300, bbox_inches="tight", metadata={"Software": None})
    fig.savefig(paths[1], bbox_inches="tight", metadata={"Date": None, "Creator": None})
    plt.close(fig)
    return paths


def _titles(fig: Any, message: str, detail: str) -> None:
    """The figure's message in bold, with one line of detail under it."""
    fig.subplots_adjust(top=0.9)
    above = offset_copy(fig.transFigure, fig=fig, y=22, units="points")
    fig.text(
        0.5,
        1.0,
        message,
        transform=above,
        ha="center",
        va="bottom",
        fontsize=13,
        fontweight="bold",
    )
    below = offset_copy(fig.transFigure, fig=fig, y=6, units="points")
    fig.text(
        0.5,
        1.0,
        detail,
        transform=below,
        ha="center",
        va="bottom",
        fontsize=9.5,
        color="#444444",
    )


def _hint(ax: Any, text: str, x: float = 0.99, y: float = 0.97, ha: str = "right") -> None:
    """A small note in a corner of the axes, e.g. which direction is better."""
    ax.text(x, y, text, transform=ax.transAxes, ha=ha, va="top", **HINT)


def _guides(ax: Any, x: float, y: float) -> None:
    """Faint dashed lines from a point to both axes, so its value can be read off."""
    x0, y0 = ax.get_xlim()[0], ax.get_ylim()[0]
    ax.plot([x, x], [y0, y], **GUIDE)
    ax.plot([x0, x], [y, y], **GUIDE)


def _kinds(frame: pd.DataFrame) -> list[str]:
    """Drift types present in a table, in the order sudden, steady, accelerating."""
    present = set(frame["kind"])
    return [k for k in KINDS if k in present]


# 1 ------------------------------------------------------------------------------------------
def methods_figure(methods: pd.DataFrame, figures: Path) -> list[Path]:
    """Error of every method on faulty, healthy and all sensors, per drift type."""
    scopes = (
        ("drifted", "1  The 3 faulty sensors"),
        ("healthy", "2  The 9 healthy sensors"),
        ("all", "3  All 12 sensors (the whole network)"),
    )
    kinds = _kinds(methods)
    fig, axes = plt.subplots(1, 3, figsize=(16, 5.2))
    width = 0.16
    for ax, (scope, title) in zip(axes, scopes, strict=True):
        part = methods[methods.sensors == scope]
        top = float(np.nanmax(np.r_[part.rmse_ci_high.to_numpy(), part.rmse_mean.to_numpy()]))
        for i, method in enumerate(METHODS):
            rows = part[part.method == method].set_index("kind").reindex(kinds)
            xs = np.arange(len(kinds)) + (i - 2) * width
            err = [
                (rows.rmse_mean - rows.rmse_ci_low).clip(lower=0).fillna(0),
                (rows.rmse_ci_high - rows.rmse_mean).clip(lower=0).fillna(0),
            ]
            bars = ax.bar(
                xs,
                rows.rmse_mean,
                width,
                color=COLOURS[method],
                edgecolor="black" if method == OURS else "none",
                linewidth=1.2,
                yerr=err,
                error_kw={"elinewidth": 0.7, "capsize": 2, "ecolor": "#333333"},
                label=NAMES[method],
                zorder=2,
            )
            ax.bar_label(
                bars,
                labels=[f"{v:.1f}" for v in rows.rmse_mean],
                padding=3,
                rotation=90,
                fontsize=7.5,
                fontweight="bold" if method == OURS else "normal",
            )
        ax.set_xticks(range(len(kinds)), [KIND_NAMES[k] for k in kinds])
        ax.set_ylim(0, top * 1.3)
        ax.set_title(title, loc="left")
        ax.set_ylabel("Average error (µg/m³)")
        note = "lower bar = closer to the truth = better"
        if scope == "healthy":
            note += "\nRaw = 0: a healthy sensor's own reading is the truth"
        _hint(ax, note)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=5, bbox_to_anchor=(0.5, -0.06))
    _titles(
        fig,
        "Which method keeps the published values closest to the truth?",
        "Beijing PM2.5, years 3-4, 30 runs per drift type. Number on each bar = average error; "
        "thin black line = 95 % confidence range.",
    )
    return _save(fig, figures, "beijing_rmse")


# 2 ------------------------------------------------------------------------------------------
ABLATION_ORDER = (
    ("full", "Full twin (ours)"),
    ("no_neighbours", "Without neighbouring sensors"),
    ("no_self_healing", "Without self-healing"),
    ("no_trust_substitution", "Without trust substitution"),
    ("no_weather", "Without weather inputs"),
    ("cusum_only", "CUSUM instead of EWMA"),
    ("with_cusum", "EWMA + CUSUM together"),
)


def ablation_figure(ablation: pd.DataFrame, figures: Path) -> list[Path]:
    """Error and F1 of the full twin and of the twin with one part removed or changed."""
    table = ablation.set_index("variant")
    order = [(v, n) for v, n in ABLATION_ORDER if v in table.index]
    names = [n for _, n in order]
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8), sharey=True)
    panels = (
        (
            "rmse_drifted_selfheal",
            "Error on the faulty sensors (µg/m³)",
            "lower = better",
            "{:.1f}",
        ),
        (
            "f1",
            "F1 score: catches drifts AND avoids false alarms (0 to 1)",
            "higher = better",
            "{:.2f}",
        ),
    )
    for ax, (metric, label, better, fmt) in zip(axes, panels, strict=True):
        values = table.loc[[v for v, _ in order], f"{metric}_mean"].astype(float).tolist()
        colours = [COLOURS[OURS] if v == "full" else "#bdbdbd" for v, _ in order]
        ys = np.arange(len(order))
        bars = ax.barh(ys, values, color=colours, edgecolor="black", linewidth=0.6, zorder=2)
        ax.bar_label(bars, labels=[fmt.format(v) for v in values], padding=4, fontsize=9)
        ax.axvline(values[0], color=COLOURS[OURS], linewidth=1, linestyle="--", alpha=0.6)
        ax.set_xlim(0, max(values) * 1.25)
        ax.set_xlabel(label)
        ax.grid(axis="x")
        ax.grid(axis="y", visible=False)
        _hint(ax, f"{better}; blue dashed line = full twin", y=-0.13)
    axes[0].set_yticks(range(len(order)), names)
    axes[0].invert_yaxis()
    _titles(
        fig,
        "What happens if we take one part away from the twin?",
        "Each bar = 30 runs. Bars far from the blue dashed line show a part that matters.",
    )
    return _save(fig, figures, "ablation")


# 3 ------------------------------------------------------------------------------------------
def delay_figure(runs: pd.DataFrame, figures: Path) -> list[Path]:
    """Days from the start of a drift until the twin catches it, per drift type."""
    main = runs[(runs.variant == "full") & (runs.threshold_scale == 1.0)]
    if len(main):
        main = main[main.ewma_lambda == main.ewma_lambda.mode().iloc[0]]
    kinds = _kinds(main)
    fig, ax = plt.subplots(figsize=(8, 4.8))
    rng = np.random.default_rng(0)
    for i, kind in enumerate(kinds):
        days = main[main.kind == kind].median_delay_h.dropna().to_numpy() / 24
        typical = float(np.median(days)) if len(days) else math.nan
        ax.bar(i, typical, 0.6, color=COLOURS[OURS], alpha=0.85, zorder=2)
        ax.scatter(
            i + rng.uniform(-0.2, 0.2, len(days)),
            days,
            s=14,
            color="#333333",
            alpha=0.45,
            zorder=3,
        )
        ax.text(
            i,
            typical,
            f"about {typical:.0f} days",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
            bbox={"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": "none"},
            zorder=4,
        )
    ax.set_xticks(range(len(kinds)), [KIND_NAMES[k] for k in kinds])
    ax.set_ylabel("Days until the drift is caught")
    ax.set_ylim(0, ax.get_ylim()[1] * 1.12)
    _hint(ax, "lower = caught faster")
    _titles(
        fig,
        "How long does the twin need to catch a drift?",
        "Bar = typical run (median); each dot = one of the 30 runs. A sudden drift is caught "
        "fastest; slow drifts stay too small to see for weeks.",
    )
    return _save(fig, figures, "beijing_delay")


# 4 ------------------------------------------------------------------------------------------
def sensitivity_figure(sens: pd.DataFrame, chosen_lambda: float, figures: Path) -> list[Path]:
    """False alarms against detection delay when the alarm line or the EWMA memory changes."""
    panels = (
        (
            "threshold_scale",
            1.0,
            "Height of the alarm line",
            {0.5: "x0.5 very sensitive", 1.0: "x1 chosen", 2.0: "x2 very strict"},
            "x{:g}",
        ),
        (
            "ewma_lambda",
            chosen_lambda,
            "Memory of the EWMA (lambda)",
            {chosen_lambda: f"{chosen_lambda:g} chosen"},
            "{:g}",
        ),
    )
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    for ax, (parameter, chosen, title, names, fmt) in zip(axes, panels, strict=True):
        part = sens[sens.parameter == parameter].sort_values("value")
        xs = part.false_alarms_per_1000h_mean.to_numpy()
        ys = part.median_delay_h_mean.to_numpy() / 24
        ax.plot(xs, ys, "-", color="#bdbdbd", zorder=2)
        if len(xs):
            ax.set_xlim(0, xs.max() * 1.35)
            ax.set_ylim(ys.min() * 0.7, ys.max() * 1.2)
        rank = {x: n for n, x in enumerate(sorted(xs))}
        for value, x, y in zip(part.value, xs, ys, strict=True):
            n = rank[x]
            is_chosen = math.isclose(value, chosen)
            _guides(ax, x, y)
            ax.scatter(
                x,
                y,
                s=160 if is_chosen else 50,
                marker="*" if is_chosen else "o",
                color=COLOURS[OURS] if is_chosen else "#555555",
                edgecolor="black" if is_chosen else "none",
                zorder=3,
            )
            label = names.get(float(value), fmt.format(value))
            ax.annotate(
                f"{label}\n({x:.3f} alarms, {y:.0f} days)",
                (x, y),
                xytext=(7, 6) if n % 2 == 0 else (7, -26),
                textcoords="offset points",
                fontsize=8,
                fontweight="bold" if is_chosen else "normal",
            )
        ax.set_title(title, loc="left")
        ax.set_xlabel("False alarms per 1,000 sensor-hours (fewer = better)")
        ax.set_ylabel("Days until a drift is caught (fewer = better)")
        ax.grid(axis="x")
        _hint(ax, "best corner: bottom-left", x=0.02, y=0.06, ha="left")
    _titles(
        fig,
        "There is a trade-off: fewer false alarms means slower detection",
        "Star = the setting chosen on year 2 before the test. Dashed lines read each point's "
        "value off the axes.",
    )
    return _save(fig, figures, "sensitivity")


# 5 ------------------------------------------------------------------------------------------
def what_if_figure(what_if: pd.DataFrame, figures: Path) -> list[Path]:
    """Forecast error 30 days ahead: hold today's error (used) or extrapolate a trend (old)."""
    horizon = int(what_if.horizon_days.max())
    part = what_if[what_if.horizon_days == horizon].set_index("kind")
    kinds = [k for k in KINDS if k in part.index]
    has_trend = "abs_error_trend_mean" in part
    fig, ax = plt.subplots(figsize=(9, 4.8))
    xs = np.arange(len(kinds))
    series = [("abs_error_mean", "Keep today's error (used by the twin)", COLOURS[OURS])]
    if has_trend:
        series.append(("abs_error_trend_mean", "Draw a trend line (old rule)", "#bdbdbd"))
    width = 0.36
    for i, (column, label, colour) in enumerate(series):
        values = 100 * part.loc[kinds, column].to_numpy()
        bars = ax.bar(
            xs + (i - (len(series) - 1) / 2) * width,
            values,
            width,
            color=colour,
            edgecolor="black",
            linewidth=0.6,
            label=label,
            zorder=2,
        )
        ax.bar_label(bars, labels=[f"{v:.0f} %" for v in values], padding=3, fontsize=10)
    ax.set_xticks(xs, [KIND_NAMES[k] for k in kinds])
    ax.set_ylabel(f"Mistake of the forecast after {horizon} days\n(percentage points)")
    ax.set_ylim(0, ax.get_ylim()[1] * 1.15)
    ax.legend(loc="upper left")
    _hint(ax, "lower = better forecast")
    _titles(
        fig,
        f"If a sensor is not repaired, how wrong will it be in {horizon} days?",
        "The twin forecasts each drifting sensor's error; the bars show how far the forecast "
        "was from what really happened.",
    )
    return _save(fig, figures, "what_if")


# 6 ------------------------------------------------------------------------------------------
UCI_PANELS = (
    ("s1_co", "Carbon monoxide (CO)", "mg/m³"),
    ("s2_nmhc", "Benzene (from the NMHC sensor)", "µg/m³"),
    ("s3_nox", "Nitrogen oxides (NOx)", "ppb"),
    ("s4_no2", "Nitrogen dioxide (NO₂)", "µg/m³"),
)


def uci_figure(uci: pd.DataFrame, figures: Path) -> list[Path]:
    """Error of every method against the reference instrument, one panel per real sensor."""
    fig, axes = plt.subplots(2, 2, figsize=(13, 8.5), gridspec_kw={"hspace": 0.55})
    panels = [panel for panel in UCI_PANELS if panel[0] in set(uci.sensor)]
    for ax in axes.flat[len(panels) :]:
        ax.set_visible(False)
    for ax, (sensor, title, unit) in zip(axes.flat, panels, strict=False):
        part = uci[uci.sensor == sensor].set_index("method").reindex(METHODS)
        values = part.rmse.to_numpy()
        ys = np.arange(len(METHODS))
        bars = ax.barh(
            ys,
            values,
            color=[COLOURS[m] for m in METHODS],
            edgecolor=["black" if m == OURS else "none" for m in METHODS],
            linewidth=1.2,
            zorder=2,
        )
        digits = 2 if np.nanmax(values) < 10 else 1
        ax.bar_label(bars, labels=[f"{v:.{digits}f}" for v in values], padding=4, fontsize=9)
        best = int(np.nanargmin(values))
        ax.annotate(
            "best",
            (values[best], best),
            xytext=(38, 0),
            textcoords="offset points",
            va="center",
            fontsize=8,
            color="#006400",
            fontweight="bold",
        )
        ax.set_yticks(ys, [SHORT[m] for m in METHODS])
        ax.invert_yaxis()
        ax.set_xlim(0, np.nanmax(values) * 1.35)
        ax.set_xlabel(f"Average error ({unit}), lower = better")
        ax.set_title(title, loc="left")
        ax.grid(axis="x")
        ax.grid(axis="y", visible=False)
    fig.text(
        0.5,
        -0.02,
        "Re-fix weekly uses the expensive reference instrument every week, which a real "
        "low-cost network does not have.",
        ha="center",
        **HINT,
    )
    _titles(
        fig,
        "Real drift (Italy, UCI Air Quality): error against the reference instrument",
        "One panel per low-cost sensor; each panel has its own unit. "
        "Blue with a black edge = ours.",
    )
    return _save(fig, figures, "uci_rmse")


# 7 ------------------------------------------------------------------------------------------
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


def case_study_figure(replay: dict[str, Any], figures: Path) -> list[Path]:
    """One drifting sensor: true, raw and published values, and the drift score with its alarm."""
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
    data = data.set_index("time")
    daily = data[["truth", "raw", "corrected"]].astype(float).rolling(24, min_periods=6).mean()
    first, last = data.index[0], data.index[-1]
    onset = pd.Timestamp(drift["onset"])
    heal = min(
        pd.Timestamp(e["time"])
        for e in replay["events"]
        if e["sensor"] == sensor and e["kind"] == "heal" and pd.Timestamp(e["time"]) >= onset
    )
    fig, (top, bottom) = plt.subplots(
        2, 1, figsize=(12, 7), sharex=True, gridspec_kw={"height_ratios": [3, 1.4]}
    )
    if first <= onset:
        top.axvspan(onset, heal, color="#d62728", alpha=0.08, zorder=0)
        top.text(
            onset + (heal - onset) / 2,
            0.97,
            "drift not caught yet",
            transform=top.get_xaxis_transform(),
            bbox={"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": "none"},
            ha="center",
            va="top",
            color="#a50f15",
            fontsize=9,
        )
    top.axvspan(heal, last, color="#2ca02c", alpha=0.08, zorder=0)
    top.text(
        heal + (last - heal) / 2,
        0.97,
        "fixed by the twin",
        transform=top.get_xaxis_transform(),
        bbox={"boxstyle": "round,pad=0.2", "facecolor": "white", "edgecolor": "none"},
        ha="center",
        va="top",
        color="#006400",
        fontsize=9,
    )
    top.plot(daily.index, daily.truth, color="black", linewidth=2.2, label="True value")
    top.plot(
        daily.index, daily.raw, color="#D55E00", linewidth=1.6, label="What the faulty sensor says"
    )
    top.plot(
        daily.index,
        daily.corrected,
        color=COLOURS[OURS],
        linewidth=1.6,
        linestyle="--",
        label="What the twin publishes",
    )
    top.set_ylabel(f"{variable.upper().replace('25', '2.5')} (µg/m³)\n24-hour average")
    top.legend(loc="upper left", ncol=3, bbox_to_anchor=(0, 1.13))
    after = daily.truth[heal + (last - heal) * 0.5 :]
    peak = pd.Timestamp(str(after.idxmax())) if len(after) else heal
    top.annotate(
        "published value is back\non the true value",
        (peak, float(daily.corrected.reindex([peak]).to_numpy(dtype=float)[0])),
        xytext=(30, 40),
        textcoords="offset points",
        arrowprops={"arrowstyle": "->", "color": "#333333"},
        fontsize=9,
    )
    top.annotate(
        f"sensor starts reading {abs(drift['magnitude']):.0%} "
        f"too {'low' if drift['magnitude'] < 0 else 'high'}",
        (onset, daily.raw.asof(onset)),
        xytext=(-150, 60),
        textcoords="offset points",
        arrowprops={"arrowstyle": "->", "color": "#333333"},
        fontsize=9,
    )
    score = data.score.astype(float)
    bottom.axhspan(1.0, max(2.5, float(score.max()) * 1.1), color="#d62728", alpha=0.08)
    bottom.text(first, 1.05, " alarm zone (must stay here 24 hours)", fontsize=8.5, color="#a50f15")
    bottom.axhline(1.0, color="#a50f15", linewidth=0.8, linestyle="--")
    bottom.plot(score.index, score, color="#555555", linewidth=1.3)
    bottom.set_ylim(0, max(2.5, float(score.max()) * 1.1))
    bottom.set_ylabel("Drift score")
    for when, text in ((onset, "drift starts"), (heal, "twin detects\nand fixes")):
        if first <= when <= last:
            for ax in (top, bottom):
                ax.axvline(when, color="#333333", linewidth=0.9)
            bottom.annotate(
                text,
                (when, 0.0),
                xytext=(4, 4),
                textcoords="offset points",
                fontsize=8.5,
                fontweight="bold",
            )
    span_days = max(1, (last - first).days)
    locator = mdates.DayLocator(interval=max(1, span_days // 7))  # type: ignore[no-untyped-call]
    bottom.xaxis.set_major_locator(locator)
    bottom.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))  # type: ignore[no-untyped-call]
    _titles(
        fig,
        f"One sensor, start to finish: {site} station, {replay['scenario']['kind']} drift",
        "Black = truth, orange = faulty sensor, blue dashed = what the twin publishes. "
        "Lines are 24-hour averages.",
    )
    return _save(fig, figures, "case_study")


# 8 ------------------------------------------------------------------------------------------
def design_figure(design: pd.DataFrame, figures: Path) -> list[Path]:
    """Recall against precision of every detector setting tried on the design year."""
    fig, ax = plt.subplots(figsize=(10, 6))
    limit = float(design.min_recall.iloc[0]) if "min_recall" in design else 0.85
    ax.set_xlim(100 * min(0.68, float(design.recall.min()) - 0.02), 101.5)
    ax.set_ylim(0, 100 * float(design.precision.max()) * 1.2)
    ax.axvspan(100 * limit, 101.5, color="#2ca02c", alpha=0.07, zorder=0)
    ax.text(
        100 * limit + 0.4,
        0.90,
        f"allowed: catches at least {limit:.0%} of drifts",
        transform=ax.get_xaxis_transform(),
        va="top",
        fontsize=9,
        color="#006400",
    )
    ax.axvline(100 * limit, color="#006400", linewidth=0.9, linestyle="--")
    notes: dict[Any, tuple[str, tuple[int, int]]] = {}
    chosen = design[design.selected]
    if len(chosen):
        notes[chosen.index[0]] = ("CHOSEN: EWMA, limit 6", (10, 8))
    old = design[design.candidate == "v1_default"]
    if len(old):
        notes[old.index[0]] = ("old v1.0.0 setting", (-330, -16))
    rejected = design[~design.eligible]
    if len(rejected):
        best_rejected = rejected.precision.idxmax()
        notes[best_rejected] = ("most precise, but\nmisses too many drifts", (10, 8))
    for idx, row in design.iterrows():
        x, y = 100 * row.recall, 100 * row.precision
        selected = bool(row.selected)
        colour = COLOURS[OURS] if selected else ("#555555" if row.eligible else "#D55E00")
        ax.scatter(
            x,
            y,
            s=260 if selected else 45,
            marker="*" if selected else "o",
            color=colour,
            edgecolor="black" if selected else "none",
            zorder=3,
        )
        if idx in notes:
            _guides(ax, x, y)
            text, offset = notes[idx]
            ax.annotate(
                f"{text}\n({x:.0f} % caught, {y:.0f} % precise)",
                (x, y),
                xytext=offset,
                textcoords="offset points",
                fontsize=9,
                fontweight="bold" if selected else "normal",
                arrowprops={"arrowstyle": "-", "color": "#999999", "linewidth": 0.6},
            )
    ax.set_xlabel("Drifts caught (recall, %), more = better")
    ax.set_ylabel("Corrections that were real drifts\n(precision, %), more = better")
    ax.grid(axis="x")
    _hint(ax, "perfect = top-right corner")
    _titles(
        fig,
        "How the detector setting was chosen (Beijing year 2 only)",
        f"Each dot = one of {len(design)} settings, 30 runs each. Rule fixed beforehand: among "
        "settings in the green zone, pick the best balance (highest F1).",
    )
    return _save(fig, figures, "design")


# 9 ------------------------------------------------------------------------------------------
def online_figure(online: pd.DataFrame, figures: Path) -> list[Path]:
    """How much of an injected drift each kind of expected-value model can still see."""
    fig, ax = plt.subplots(figsize=(10, 5))
    styles = {
        "fixed": ("Fixed model (ours): trained once", COLOURS[OURS], "-", "o"),
        "online": ("Real-time model: keeps learning from the sensor", "#D55E00", "--", "s"),
    }
    true_size = 100 * float(online.true_drift.iloc[0])
    ax.axhline(true_size, color="black", linewidth=1, linestyle=":")
    ax.text(1.5, true_size - 3.5, f"real drift = {true_size:.0f} %", fontsize=9, va="top")
    for model, (label, colour, style, marker) in styles.items():
        part = online[online.model == model].sort_values("month")
        values = 100 * part.visible_drift.to_numpy()
        ax.plot(part.month, values, style, marker=marker, color=colour, linewidth=2, label=label)
        for month, value in zip(part.month, values, strict=True):
            ax.annotate(
                f"{value:.0f} %",
                (month, value),
                xytext=(0, 8 if model == "fixed" else -16),
                textcoords="offset points",
                ha="center",
                fontsize=8.5,
                color=colour,
            )
    ax.set_xticks(sorted(online.month.unique()))
    ax.set_xlabel("Months after the drift starts")
    ax.set_ylabel("Drift the twin can still see (%)")
    ax.set_ylim(-15, true_size * 1.35)
    ax.legend(loc="upper right")
    _hint(ax, "closer to the dotted line = drift stays visible", x=0.01, y=0.08, ha="left")
    _titles(
        fig,
        "Why the twin's model is fixed: a real-time model learns the fault and hides it",
        f"All {int(online.sensors.iloc[0])} Beijing PM2.5 sensors, "
        f"+{true_size:.0f} % step drift. While sensors are healthy the real-time model is "
        f"more accurate (error {online[online.model == 'online'].healthy_mae.iloc[0]:.1f} vs "
        f"{online[online.model == 'fixed'].healthy_mae.iloc[0]:.1f} µg/m³), but it learns "
        "the fault.",
    )
    return _save(fig, figures, "online_vs_fixed")


def make_figures(results: Path, chosen_lambda: float = 0.05) -> list[Path]:
    """Draw every figure from the tables in ``results`` into ``results/figures``."""
    tables, figures = results / "tables", results / "figures"
    written: list[Path] = []
    written += uci_figure(pd.read_csv(tables / "uci_methods.csv"), figures)
    written += methods_figure(pd.read_csv(tables / "beijing_methods.csv"), figures)
    written += delay_figure(pd.read_csv(tables / "beijing_runs.csv"), figures)
    written += ablation_figure(pd.read_csv(tables / "ablation.csv"), figures)
    written += sensitivity_figure(pd.read_csv(tables / "sensitivity.csv"), chosen_lambda, figures)
    what_if = pd.read_csv(tables / "what_if.csv")
    if not what_if.empty:
        written += what_if_figure(what_if, figures)
    optional: Sequence[tuple[str, Any]] = (
        ("design.csv", design_figure),
        ("online_vs_fixed.csv", online_figure),
    )
    for name, draw in optional:
        if (tables / name).is_file():
            written += draw(pd.read_csv(tables / name), figures)
    replay_file = results / "replay.json"
    if replay_file.is_file():
        written += case_study_figure(json.loads(replay_file.read_text(encoding="utf-8")), figures)
    return written
