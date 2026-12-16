"""Figures of the short paper, drawn from the Beijing data and from Beijing runs.

Usage: ``python scripts/experiments/paper_figures.py OUT [--seeds N]``

The configured twin and the four comparison methods run on ``N`` seeds of each drift shape
(the first ``N`` main runs of the experiments, so the drifts are the same). Four figures are
written as PNG (300 dpi) and PDF:

* ``paper_eda``: the Beijing network over four years (time series, seasons, daily cycle,
  agreement between sites, weather, missing data, distribution);
* ``paper_case``: one drifting sensor with the values published by every method;
* ``paper_over_time``: correct hours of every method over the days after a drift starts, and
  over the evaluation years on the healthy sensors;
* ``paper_detection``: share of the drifts corrected within a given number of days.

The numbers behind each figure are written next to it as CSV files.
"""

from __future__ import annotations

import argparse
import math
import multiprocessing as mp
import os
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Patch

from airtwin.config import load_config
from airtwin.data import beijing_loader
from airtwin.data.datasets import BEIJING_KEY
from airtwin.experiments import runner
from airtwin.experiments.ablation import FULL, apply_variant, model_inputs
from airtwin.experiments.drift_injection import inject
from airtwin.stream.memory_stream import MemoryStream
from airtwin.twin.engine import EventKind, TwinEngine

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["STIXGeneral", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 9,
        "axes.labelsize": 9,
        "axes.linewidth": 0.6,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "axes.grid": True,
        "grid.color": "#dddddd",
        "grid.linewidth": 0.4,
        "legend.fontsize": 7.5,
        "legend.frameon": True,
        "legend.framealpha": 0.9,
        "legend.edgecolor": "#bbbbbb",
        "legend.fancybox": False,
        "lines.linewidth": 1.0,
    }
)

METHODS = ("raw", "one_time", "rolling", "kalman", "selfheal")
LABELS = {
    "raw": "No correction",
    "one_time": "One-time calibration",
    "rolling": "Weekly recalibration",
    "kalman": "Continuous recalibration",
    "selfheal": "SelfHeal-AirTwin",
}
STYLE: dict[str, dict[str, Any]] = {
    "raw": {"color": "#7f7f7f", "linestyle": ":", "linewidth": 1.0},
    "one_time": {"color": "#E69F00", "linestyle": "-.", "linewidth": 1.0},
    "rolling": {"color": "#009E73", "linestyle": "--", "linewidth": 1.0},
    "kalman": {"color": "#CC79A7", "linestyle": "-", "linewidth": 1.0},
    "selfheal": {"color": "#0072B2", "linestyle": "-", "linewidth": 1.6},
}
KINDS = ("step", "linear", "exponential")
KIND_STYLE = {
    "step": {"color": "#D55E00", "linestyle": "-"},
    "linear": {"color": "#009E73", "linestyle": "--"},
    "exponential": {"color": "#0072B2", "linestyle": "-."},
}
BEFORE_DAYS, AFTER_DAYS = 30, 180
CASE_DAYS = 21


def _save(fig: Any, out: Path, name: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.png", dpi=300, bbox_inches="tight", metadata={"Software": None})
    fig.savefig(out / f"{name}.pdf", bbox_inches="tight", metadata={"Creator": None})
    plt.close(fig)


def _letter(ax: Any, letter: str) -> None:
    ax.set_title(f"({letter})", loc="left", fontsize=9, fontweight="bold", pad=3)


def _correct(estimate: np.ndarray, truth: np.ndarray, relative: float, absolute: float) -> float:
    ok = ~(np.isnan(estimate) | np.isnan(truth))
    if not ok.any():
        return math.nan
    allowed = np.maximum(relative * np.abs(truth[ok]), absolute)
    return float(np.mean(np.abs(estimate[ok] - truth[ok]) <= allowed))


# Runs -----------------------------------------------------------------------------------------
def _series_run(scenario: runner.Scenario) -> dict[str, Any]:
    """One main run, reduced to what the figures need."""
    ctx = runner._CONTEXT
    assert ctx is not None
    cfg = ctx.cfg
    band = (cfg.experiments.beijing.accuracy_relative, cfg.experiments.beijing.accuracy_absolute)
    drifts = runner.plan_scenario(ctx, scenario)
    frame = inject(ctx.frame, drifts)
    twin, target = apply_variant(cfg.twin, ctx.target, FULL)
    bank = ctx.banks[model_inputs(target)]
    engine = TwinEngine(twin, target, ctx.sites, bank=bank)
    keys = engine.keys
    n = len(ctx.times)
    published = {k: np.full(n, math.nan) for k in keys}
    score = {k: np.full(n, math.nan) for k in keys}
    raw = {k: np.full(n, math.nan) for k in keys}
    heals: list[tuple[Any, pd.Timestamp]] = []
    for hour, tick in enumerate(MemoryStream(frame, ctx.columns)):
        result = engine.step(tick)
        for key in keys:
            sensor = result.snapshot.sensors[key]
            published[key][hour] = sensor.corrected
            score[key][hour] = sensor.drift_score
            raw[key][hour] = sensor.raw
        for event in result.events:
            if event.kind is EventKind.HEAL and event.key is not None:
                heals.append((event.key, pd.Timestamp(tick.timestamp)))
    estimates = {"selfheal": published}
    estimates.update(runner._baseline_estimates(ctx, frame, bank, keys))
    drifted = {d.key for d in drifts}
    healthy = [k for k in keys if k not in drifted]
    # correct hours per day after each drift's onset, per method
    after: list[dict[str, Any]] = []
    delays: list[dict[str, Any]] = []
    for drift in drifts:
        start = runner._index(ctx, drift.onset)
        truth = ctx.truth[drift.key]
        for day in range(-BEFORE_DAYS, AFTER_DAYS):
            lo, hi = start + 24 * day, start + 24 * (day + 1)
            if lo < 0 or hi > n:
                continue
            row: dict[str, Any] = {"kind": scenario.kind, "seed": scenario.seed, "day": day}
            for method in METHODS:
                row[method] = _correct(estimates[method][drift.key][lo:hi], truth[lo:hi], *band)
            after.append(row)
        onset = pd.Timestamp(drift.onset)
        found = [t for k, t in heals if k == drift.key and t >= onset]
        delays.append(
            {
                "kind": scenario.kind,
                "seed": scenario.seed,
                "sensor": str(drift.key),
                "delay_days": (min(found) - onset).total_seconds() / 86400 if found else math.nan,
            }
        )
    # correct hours per month on the healthy sensors, per method
    months = pd.DatetimeIndex(ctx.times).to_period("M")
    monthly: list[dict[str, Any]] = []
    for month in sorted(set(months[ctx.eval_start :])):
        where = np.flatnonzero(months == month)
        row = {"kind": scenario.kind, "seed": scenario.seed, "month": str(month)}
        for method in METHODS:
            values = [
                _correct(estimates[method][k][where], ctx.truth[k][where], *band) for k in healthy
            ]
            row[method] = float(np.nanmean(values))
        monthly.append(row)
    case = None
    if scenario.kind == KINDS[0] and scenario.seed == 0:
        healed = [d for d in delays if not math.isnan(d["delay_days"])]
        if healed:
            pick = min(healed, key=lambda d: d["delay_days"])
            drift = next(d for d in drifts if str(d.key) == pick["sensor"])
            start = runner._index(ctx, drift.onset)
            stop = start + int(24 * (pick["delay_days"] + CASE_DAYS))
            first = max(0, start - 24 * CASE_DAYS)
            window = slice(first, min(n, stop))
            case = {
                "sensor": pick["sensor"],
                "magnitude": drift.magnitude,
                "onset": str(pd.Timestamp(drift.onset)),
                "heal": str(pd.Timestamp(drift.onset) + pd.Timedelta(days=pick["delay_days"])),
                "frame": pd.DataFrame(
                    {
                        "time": ctx.times[window],
                        "truth": ctx.truth[drift.key][window],
                        "sensor": raw[drift.key][window],
                        "score": score[drift.key][window],
                        **{m: estimates[m][drift.key][window] for m in METHODS if m != "raw"},
                    }
                ),
            }
    return {"after": after, "delays": delays, "monthly": monthly, "case": case}


def _run_all(cfg: Any, seeds: int) -> list[dict[str, Any]]:
    ctx = runner.build_beijing_context(cfg, [FULL])
    scenarios = [runner.Scenario(k, s) for k in KINDS for s in range(seeds)]
    runner._CONTEXT = ctx
    workers = max(1, min(os.cpu_count() or 1, runner.MAX_WORKERS, len(scenarios)))
    print(f"{len(scenarios)} runs on {workers} worker processes", flush=True)
    with mp.get_context("fork").Pool(workers) as pool:
        return pool.map(_series_run, scenarios)


# Figure: the data set -------------------------------------------------------------------------
def _eda(full: pd.DataFrame, out: Path) -> None:
    pm = full.pivot_table(index="timestamp", columns="station", values="pm25")
    sites = list(pm.columns)
    daily = pm.resample("D").mean()
    fig = plt.figure(figsize=(7.2, 7.4))
    grid = fig.add_gridspec(3, 3, height_ratios=[1.05, 1, 1], hspace=0.55, wspace=0.6)
    # (a) four years of daily means: median and 10-90 % range of the 12 sites
    ax = fig.add_subplot(grid[0, :])
    periods = [
        ("2013-03-01", "2014-03-01", "#f2f2f2", "Year 1: training"),
        ("2014-03-01", "2015-03-01", "#e3eef7", "Year 2: choice of settings"),
        ("2015-03-01", "2017-03-01", "#e8f4ec", "Years 3-4: evaluation"),
    ]
    for lo, hi, colour, _ in periods:
        ax.axvspan(pd.Timestamp(lo), pd.Timestamp(hi), color=colour, zorder=0, linewidth=0)
    q10, q50, q90 = (daily.quantile(q, axis=1) for q in (0.1, 0.5, 0.9))
    ax.fill_between(daily.index, q10, q90, color="#0072B2", alpha=0.25, linewidth=0)
    ax.plot(daily.index, q50, color="#0072B2", linewidth=0.7)
    handles = [
        Patch(facecolor=c, edgecolor="#999999", linewidth=0.4, label=t) for *_, c, t in periods
    ]
    handles += [
        plt.Line2D([], [], color="#0072B2", linewidth=0.9, label="Median of 12 sites"),
        Patch(facecolor="#0072B2", alpha=0.25, label="10-90 % range of sites"),
    ]
    ax.legend(handles=handles, ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.32))
    ax.set_ylabel("Daily mean PM$_{2.5}$ ($\\mu$g/m$^3$)")
    ax.set_xlim(daily.index[0], daily.index[-1])
    ax.set_ylim(0, None)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    _letter(ax, "a")
    # (b) seasonal cycle: hourly values by month
    ax = fig.add_subplot(grid[1, 0])
    by_month = [pm[pm.index.month == m].stack().dropna().to_numpy() for m in range(1, 13)]
    ax.boxplot(
        by_month,
        whis=(10, 90),
        showfliers=False,
        widths=0.6,
        medianprops={"color": "#D55E00", "linewidth": 1.0},
        boxprops={"linewidth": 0.6},
        whiskerprops={"linewidth": 0.6},
        capprops={"linewidth": 0.6},
    )
    ax.set_xticks(range(1, 13), ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"])
    ax.set_xlabel("Month")
    ax.set_ylabel("Hourly PM$_{2.5}$ ($\\mu$g/m$^3$)")
    _letter(ax, "b")
    # (c) daily cycle in the cold and the warm season
    ax = fig.add_subplot(grid[1, 1])
    long = pm.stack().rename("pm25").reset_index()
    long["hour"] = long["timestamp"].dt.hour
    cold = long["timestamp"].dt.month.isin([11, 12, 1, 2])
    for mask, colour, label in ((cold, "#0072B2", "Nov-Feb"), (~cold, "#D55E00", "Mar-Oct")):
        stats = long[mask].groupby("hour")["pm25"].quantile([0.25, 0.5, 0.75]).unstack()
        quartiles = (stats[0.25], stats[0.75])
        ax.fill_between(stats.index, *quartiles, color=colour, alpha=0.13, linewidth=0)
        ax.plot(stats.index, stats[0.5], color=colour, label=label)
    ax.set_xticks([0, 6, 12, 18, 23])
    ax.set_xlabel("Hour of the day")
    ax.set_ylabel("Hourly PM$_{2.5}$ ($\\mu$g/m$^3$)")
    ax.legend(loc="upper left")
    _letter(ax, "c")
    # (d) agreement between the sites: Pearson correlation of hourly values
    ax = fig.add_subplot(grid[1, 2])
    corr = pm.corr()
    image = ax.imshow(corr.to_numpy(), vmin=0.6, vmax=1.0, cmap="Blues")
    short = [s[:4] for s in sites]
    ax.set_xticks(range(len(sites)), short, rotation=90, fontsize=6)
    ax.set_yticks(range(len(sites)), short, fontsize=6)
    ax.grid(False)
    bar = fig.colorbar(image, ax=ax, fraction=0.046, pad=0.03)
    bar.set_label("Correlation between sites", fontsize=7.5)
    bar.ax.tick_params(labelsize=7)
    _letter(ax, "d")
    # (e) relation with the weather: Spearman correlation with PM2.5
    ax = fig.add_subplot(grid[2, 0])
    weather = list(beijing_loader.WEATHER_COLUMNS)
    names = ["Temp.", "Pressure", "Dew point", "Rain", "Wind speed"]
    rho = [full["pm25"].corr(full[w], method="spearman") for w in weather]
    colours = ["#D55E00" if r < 0 else "#0072B2" for r in rho]
    ax.barh(range(len(weather)), rho, color=colours, height=0.6)
    ax.set_yticks(range(len(weather)), names)
    ax.axvline(0, color="black", linewidth=0.6)
    ax.set_xlabel("Spearman correlation with PM$_{2.5}$")
    ax.set_xlim(-0.6, 0.6)
    _letter(ax, "e")
    # (f) missing hours per site and variable
    ax = fig.add_subplot(grid[2, 1])
    variables = [*beijing_loader.POLLUTANT_COLUMNS, *weather]
    missing = full.groupby("station")[variables].apply(lambda g: g.isna().mean() * 100)
    image = ax.imshow(missing.to_numpy(), aspect="auto", cmap="Oranges", vmin=0)
    labels = ["PM2.5", "PM10", "SO2", "NO2", "CO", "O3", "T", "P", "DP", "Rain", "WS"]
    ax.set_xticks(range(len(variables)), labels, rotation=90, fontsize=6)
    ax.set_yticks(range(len(missing.index)), [s[:4] for s in missing.index], fontsize=6)
    ax.grid(False)
    bar = fig.colorbar(image, ax=ax, fraction=0.046, pad=0.03)
    bar.set_label("Missing (%)", fontsize=7.5)
    bar.ax.tick_params(labelsize=7)
    _letter(ax, "f")
    # (g) distribution of hourly values (log scale)
    ax = fig.add_subplot(grid[2, 2])
    values = pm.stack().dropna().to_numpy()
    # bin edges between whole numbers, since the readings are whole numbers
    edges = np.unique(np.round(np.logspace(0, math.log10(max(values.max(), 10)), 36))) + 0.5
    ax.hist(values, bins=edges, color="#0072B2", alpha=0.75, edgecolor="white", linewidth=0.3)
    ax.set_xscale("log")
    ax.axvline(float(np.median(values)), color="#D55E00", linewidth=1.0, label="Median")
    ax.set_xlabel("Hourly PM$_{2.5}$ ($\\mu$g/m$^3$)")
    ax.set_ylabel("Number of hours")
    ax.legend(loc="upper right")
    _letter(ax, "g")
    _save(fig, out, "paper_eda")
    summary = pd.DataFrame(
        {
            "rows": [len(full)],
            "sites": [len(sites)],
            "first": [str(pm.index.min())],
            "last": [str(pm.index.max())],
            "pm25_median": [float(np.median(values))],
            "pm25_mean": [float(values.mean())],
            "pm25_missing_pct": [float(full["pm25"].isna().mean() * 100)],
            "site_corr_min": [float(corr.to_numpy()[np.triu_indices(len(sites), 1)].min())],
            "site_corr_median": [float(np.median(corr.to_numpy()[np.triu_indices(len(sites), 1)]))],
        }
    )
    summary.to_csv(out / "paper_eda_summary.csv", index=False)
    pd.Series(rho, index=weather, name="spearman").to_csv(out / "paper_eda_weather.csv")
    missing.to_csv(out / "paper_eda_missing.csv")


# Figure: one drifting sensor ------------------------------------------------------------------
def _case(case: dict[str, Any], out: Path) -> None:
    data = case["frame"].set_index("time")
    daily = data.rolling(24, min_periods=6).mean()
    onset, heal = pd.Timestamp(case["onset"]), pd.Timestamp(case["heal"])
    fig, (top, bottom) = plt.subplots(
        2, 1, figsize=(7.2, 4.0), sharex=True, gridspec_kw={"height_ratios": [2.2, 1]}
    )
    top.plot(daily.index, daily["truth"], color="black", linewidth=1.6, label="True value")
    top.plot(daily.index, daily["sensor"], label="Drifting sensor (no correction)", **STYLE["raw"])
    for method in ("one_time", "rolling", "kalman", "selfheal"):
        top.plot(daily.index, daily[method], label=LABELS[method], **STYLE[method])
    bottom.plot(data.index, data["score"], color="#0072B2", linewidth=0.9, label="Drift score")
    bottom.axhline(1.0, color="#D55E00", linestyle="--", linewidth=0.9, label="Alarm line")
    for ax in (top, bottom):
        ax.axvline(onset, color="#555555", linestyle=":", linewidth=1.0)
        ax.axvline(heal, color="#555555", linestyle="-.", linewidth=1.0)
    extra = [
        plt.Line2D([], [], color="#555555", linestyle=":", label="Drift starts"),
        plt.Line2D([], [], color="#555555", linestyle="-.", label="Twin corrects"),
    ]
    handles, _ = top.get_legend_handles_labels()
    top.legend(handles=handles + extra, ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.33))
    top.set_ylabel("PM$_{2.5}$, 24-h mean ($\\mu$g/m$^3$)")
    top.set_ylim(0, None)
    _letter(top, "a")
    bottom.set_ylabel("Drift score")
    bottom.set_ylim(0, max(1.5, float(np.nanmax(data["score"])) * 1.1))
    bottom.legend(loc="upper left", ncol=2)
    bottom.xaxis.set_major_formatter(mdates.DateFormatter("%d %b %Y"))
    bottom.set_xlabel("Date")
    _letter(bottom, "b")
    fig.subplots_adjust(hspace=0.22)
    _save(fig, out, "paper_case")
    case["frame"].to_csv(out / "paper_case.csv", index=False)
    pd.Series({k: case[k] for k in ("sensor", "magnitude", "onset", "heal")}).to_csv(
        out / "paper_case_info.csv"
    )


# Figure: every method over time ---------------------------------------------------------------
def _over_time(after: pd.DataFrame, monthly: pd.DataFrame, out: Path) -> None:
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.2, 2.7), gridspec_kw={"wspace": 0.28})
    by_day = after.groupby("day")[list(METHODS)].mean() * 100
    smooth = by_day.rolling(7, center=True, min_periods=1).mean()
    for method in METHODS:
        left.plot(smooth.index, smooth[method], label=LABELS[method], **STYLE[method])
    left.axvline(0, color="black", linewidth=0.6)
    left.set_xlabel("Days since the drift started")
    left.set_ylabel("Correct hours, drifting sensors (%)")
    left.set_ylim(0, 102)
    left.set_xlim(-BEFORE_DAYS, AFTER_DAYS)
    _letter(left, "a")
    by_month = monthly.groupby("month")[list(METHODS)].mean() * 100
    stamps = pd.PeriodIndex(by_month.index, freq="M").to_timestamp()
    for method in METHODS:
        right.plot(stamps, by_month[method], marker="o", markersize=2.2, **STYLE[method])
    right.set_ylabel("Correct hours, healthy sensors (%)")
    right.set_xlabel("Month of the evaluation years")
    right.set_ylim(0, 102)
    right.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    for tick in right.get_xticklabels():
        tick.set_rotation(30)
        tick.set_ha("right")
    _letter(right, "b")
    handles, labels = left.get_legend_handles_labels()
    fig.legend(handles, labels, ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.07))
    _save(fig, out, "paper_over_time")
    by_day.to_csv(out / "paper_over_time_days.csv")
    by_month.to_csv(out / "paper_over_time_months.csv")


# Figure: time to correction -------------------------------------------------------------------
def _detection(delays: pd.DataFrame, out: Path) -> None:
    fig, ax = plt.subplots(figsize=(3.5, 2.5))
    days = np.arange(0, AFTER_DAYS + 1)
    rows = []
    for kind in KINDS:
        values = delays.loc[delays["kind"] == kind, "delay_days"].to_numpy()
        share = [float(np.mean(values <= d)) * 100 for d in days]
        ax.plot(days, share, label=kind.capitalize(), linewidth=1.3, **KIND_STYLE[kind])
        pairs = zip(days, share, strict=True)
        rows += [{"kind": kind, "day": int(d), "share": s} for d, s in pairs]
    ax.set_xlabel("Days since the drift started")
    ax.set_ylabel("Drifts corrected (%)")
    ax.set_xlim(0, AFTER_DAYS)
    ax.set_ylim(0, 100)
    ax.legend(loc="lower right", title="Drift shape", title_fontsize=7.5)
    _save(fig, out, "paper_detection")
    pd.DataFrame(rows).to_csv(out / "paper_detection.csv", index=False)
    delays.to_csv(out / "paper_delays.csv", index=False)


def main() -> None:
    """Draw every figure of the short paper into the given folder."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--seeds", type=int, default=10)
    args = parser.parse_args()
    cfg = load_config(None)
    archive = cfg.data.raw_dir / cfg.data.dataset(BEIJING_KEY).archive
    full = beijing_loader.load(archive, cfg.data.beijing_missing_token)
    _eda(full, args.out)
    print("data set figure written", flush=True)
    results = _run_all(cfg, args.seeds)
    after = pd.DataFrame([r for res in results for r in res["after"]])
    monthly = pd.DataFrame([r for res in results for r in res["monthly"]])
    delays = pd.DataFrame([r for res in results for r in res["delays"]])
    _over_time(after, monthly, args.out)
    _detection(delays, args.out)
    case = next((res["case"] for res in results if res["case"] is not None), None)
    if case is not None:
        _case(case, args.out)
    print("all figures written", flush=True)


if __name__ == "__main__":
    main()
