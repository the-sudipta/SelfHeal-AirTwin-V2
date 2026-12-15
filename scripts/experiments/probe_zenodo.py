"""Describe the files of one Zenodo record: archive members, table columns and time spans.

Usage: ``python probe_zenodo.py RECORD_ID WORK_DIR OUT_DIR``. Every file of the record is
downloaded into WORK_DIR; a report is written to OUT_DIR/summary.md and the member list to
OUT_DIR/members.tsv. Nothing is changed in the data.
"""

from __future__ import annotations

import io
import json
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

TEXT_SUFFIXES = {".txt", ".md", ".json", ".yaml", ".yml", ".readme", ".csv", ".tsv"}
TABLE_SUFFIXES = {".csv", ".tsv", ".txt"}
MAX_TABLES = 40
MAX_NESTED_BYTES = 1_500_000_000


def describe_table(name: str, raw: bytes) -> list[str]:
    """Return columns, row count and time span of a delimited text table."""
    lines = [f"#### `{name}` ({len(raw):,} bytes)", "", "```"]
    head = raw[:3000].decode("utf-8", errors="replace").splitlines()[:6]
    lines += [h[:400] for h in head]
    lines.append("```")
    try:
        frame = pd.read_csv(io.BytesIO(raw), sep=None, engine="python", nrows=400_000)
    except Exception as exc:  # report and continue: the probe must not stop on one file
        lines.append(f"- could not parse: {exc}")
        return [*lines, ""]
    lines.append(f"- rows read: {len(frame):,}; columns ({len(frame.columns)}): ")
    lines.append("  " + ", ".join(map(str, frame.columns))[:3000])
    for col in frame.columns:
        if any(k in str(col).lower() for k in ("date", "time", "timestamp")):
            stamps = pd.to_datetime(frame[col], errors="coerce", utc=True).dropna()
            if len(stamps) > 1:
                steps = stamps.sort_values().diff().dropna()
                span = f"{stamps.min()} to {stamps.max()}"
                lines.append(f"- `{col}`: {span}, median step {steps.median()}")
            break
    numeric = frame.select_dtypes("number")
    if not numeric.empty:
        share = numeric.notna().mean().round(2).to_dict()
        lines.append(f"- non-missing share of numeric columns: {json.dumps(share)[:2500]}")
    return [*lines, ""]


def probe_zip(archive: zipfile.ZipFile, label: str, members: list[str], report: list[str]) -> int:
    """List an archive, describe its text files and open nested archives; return tables done."""
    tables = 0
    infos = archive.infolist()
    report.append(f"### Archive `{label}`: {len(infos)} members")
    report.append("")
    for info in infos:
        members.append(f"{label}\t{info.filename}\t{info.file_size}")
    folders: dict[str, int] = {}
    for info in infos:
        top = "/".join(info.filename.split("/")[:2])
        folders[top] = folders.get(top, 0) + 1
    report += [f"- `{k}`: {v} members" for k, v in sorted(folders.items())[:200]]
    report.append("")
    for info in infos:
        suffix = Path(info.filename).suffix.lower()
        if info.is_dir():
            continue
        if suffix == ".zip" and info.file_size < MAX_NESTED_BYTES:
            with archive.open(info) as handle:
                nested = zipfile.ZipFile(io.BytesIO(handle.read()))
            tables += probe_zip(nested, f"{label}!{info.filename}", members, report)
            continue
        if suffix not in TEXT_SUFFIXES:
            continue
        lowered = info.filename.lower()
        if suffix == ".txt" and ("descr" in lowered or "readme" in lowered):
            with archive.open(info) as handle:
                text = handle.read().decode("utf-8", errors="replace")
            report += [f"#### `{info.filename}` (full text)", "", "```", text[:40000], "```", ""]
            continue
        small = info.file_size < 200_000
        if suffix in TABLE_SUFFIXES and (tables < MAX_TABLES or small):
            with archive.open(info) as handle:
                raw = handle.read(60_000_000)
            report += describe_table(f"{label}!{info.filename}", raw)
            tables += 1
        elif small:
            with archive.open(info) as handle:
                text = handle.read().decode("utf-8", errors="replace")
            report += [f"#### `{info.filename}`", "", "```", text[:6000], "```", ""]
    return tables


def main(record: str, work: Path, out: Path) -> int:
    """Download every file of the record and write the report."""
    with urllib.request.urlopen(f"https://zenodo.org/api/records/{record}", timeout=60) as r:
        meta = json.load(r)
    (out / "record.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    report = [
        f"# Zenodo record {record}: {meta['metadata']['title']}",
        "",
        f"- DOI: {meta.get('doi')}; licence: {meta['metadata'].get('license')}",
        f"- published: {meta['metadata'].get('publication_date')}",
        "",
        "## Description",
        "",
        meta["metadata"].get("description", "")[:12000],
        "",
        "## Files",
        "",
    ]
    members: list[str] = []
    for item in meta["files"]:
        name, size = item["key"], item["size"]
        link = item["links"]["self"]
        report.append(f"- `{name}`: {size:,} bytes")
        target = work / name
        subprocess.run(["curl", "-sSL", "--retry", "5", "-o", str(target), link], check=True)
        print(f"downloaded {name} ({target.stat().st_size:,} bytes)", flush=True)
        if name.lower().endswith(".zip"):
            with zipfile.ZipFile(target) as archive:
                probe_zip(archive, name, members, report)
        elif Path(name).suffix.lower() in TABLE_SUFFIXES:
            report += describe_table(name, target.read_bytes()[:60_000_000])
    (out / "summary.md").write_text("\n".join(report), encoding="utf-8")
    (out / "members.tsv").write_text("\n".join(members), encoding="utf-8")
    print(f"report: {len(report)} lines, {len(members)} archive members")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])))
