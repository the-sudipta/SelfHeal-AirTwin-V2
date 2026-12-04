import hashlib
from dataclasses import replace
from datetime import datetime
from pathlib import Path

import pandas as pd
import pytest

from airtwin.config import TransferSettings, load_config
from airtwin.data.transfer_network import network
from airtwin.experiments import transfer
from airtwin.experiments.runner import METHODS, RunResult, Scenario

CFG = load_config(Path(__file__).resolve().parents[1] / "configs" / "default.yaml")


def test_network_keeps_one_instrument_per_well_covered_site() -> None:
    hours = pd.date_range("2018-01-01", periods=10, freq="h")
    rows = []
    for i, t in enumerate(hours):
        rows.append({"site": "A", "poc": "1", "timestamp": t, "pm25": float(i)})
        rows.append({"site": "A", "poc": "3", "timestamp": t, "pm25": 99.0} if i < 4 else None)
        if i < 5:  # site B reports half of the hours only
            rows.append({"site": "B", "poc": "1", "timestamp": t, "pm25": 1.0})
    frame = network(pd.DataFrame([r for r in rows if r]), min_coverage=0.85)
    assert list(frame.site.unique()) == ["A"]
    assert frame.pm25.tolist() == [float(i) for i in range(10)]  # instrument 1, the fuller one


def test_network_fills_missing_hours_with_gaps() -> None:
    hours = pd.date_range("2018-01-01", periods=10, freq="h")
    readings = pd.DataFrame({"site": "A", "poc": "1", "timestamp": hours.delete(4), "pm25": 5.0})
    frame = network(readings, min_coverage=0.85)
    assert len(frame) == 10
    assert frame.pm25.isna().sum() == 1


def test_the_network_file_must_match_its_checksum(tmp_path: Path) -> None:
    file = tmp_path / "net.csv"
    file.write_text("timestamp,site,pm25\n2018-01-01 00:00:00,A,5.0\n", encoding="utf-8")
    good = hashlib.sha256(file.read_bytes()).hexdigest()
    settings = TransferSettings(file, good, datetime(2018, 2, 1), 1)
    cfg = replace(CFG, experiments=replace(CFG.experiments, transfer=settings))
    assert transfer.load_network(cfg).site.tolist() == ["A"]
    bad = replace(cfg, experiments=replace(cfg.experiments, transfer=replace(settings, sha256="0")))
    with pytest.raises(ValueError, match="SHA-256"):
        transfer.load_network(bad)


def test_configured_network_file_matches_its_checksum() -> None:
    settings = transfer.settings(CFG)
    assert hashlib.sha256(settings.file.read_bytes()).hexdigest() == settings.sha256


def test_transfer_keeps_the_beijing_twin_but_drops_weather() -> None:
    target = transfer.transfer_target(CFG)
    beijing = CFG.twin.target("beijing_multisite")
    assert target.use_weather is False and target.weather == ()
    assert target.calibration_hours == beijing.calibration_hours
    assert target.use_neighbours == beijing.use_neighbours
    cfg = transfer.transfer_config(CFG)
    assert cfg.experiments.beijing.evaluation_start == transfer.settings(CFG).evaluation_start
    assert cfg.twin == CFG.twin  # nothing about the twin changes


def test_summary_gives_every_method_and_the_detection() -> None:
    metrics = {
        f"{n}_{s}_{m}": 1.0 for n in transfer.SCORES for s in transfer.SCOPES for m in METHODS
    }
    metrics.update({name: 0.5 for name in transfer.DETECTION})
    results = [RunResult(Scenario("step", seed), dict(metrics)) for seed in range(3)]
    methods, detection = transfer.summarise(results)
    assert len(methods) == len(METHODS) * len(transfer.SCOPES)
    assert set(methods.runs) == {3}
    assert detection.f1_mean.tolist() == [0.5]


def test_missing_transfer_section_is_reported() -> None:
    cfg = replace(CFG, experiments=replace(CFG.experiments, transfer=None))
    with pytest.raises(ValueError, match="missing"):
        transfer.settings(cfg)
