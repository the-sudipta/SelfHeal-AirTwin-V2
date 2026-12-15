#!/usr/bin/env bash
# Runs one named experiment task on a GitHub-hosted runner and writes its output to OUT.
# Usage: run_task.sh TASK OUT
set -euo pipefail
task="$1"
out="$(realpath "$2")"
work="${WORK:-/tmp/work}"
mkdir -p "$work" "$out"
here="$(cd "$(dirname "$0")" && pwd)"
echo "task=${task} out=${out} work=${work} cpus=$(nproc)"
case "$task" in
  probe-senseurcity) python "$here/probe_zenodo.py" 17858205 "$work" "$out" ;;
  probe-airheritage) python "$here/probe_zenodo.py" 23504137 "$work" "$out" ;;
  probe-captor) python "$here/probe_zenodo.py" 17751285 "$work" "$out" ;;
  prepare-senseurcity)
    # hourly tables of the SensEURCity units with their co-located reference values
    mkdir -p "$work/senseurcity"
    curl -fL --retry 5 -o "$work/senseurcity/data.zip" \
      "https://zenodo.org/records/17858205/files/senseurcity_data_v03.zip?download=1"
    python -I "$here/prepare_senseurcity.py" "$work/senseurcity/data.zip" "$out"
    ;;
  checks)
    # the same checks as CI: lint, format, types and the test suite
    status=0
    ruff check --output-format=concise . || status=1
    ruff format --check --diff . || status=1
    mypy src || status=1
    pytest -q -p no:cacheprovider || status=1
    exit "$status"
    ;;
  colocation-senseurcity)
    # real drift between the two co-location campaigns, on the hourly tables of an earlier run
    data="$work/senseurcity-hourly"
    mkdir -p "$data"
    base="https://raw.githubusercontent.com/${GITHUB_REPOSITORY}/experiment-results"
    base="$base/${SENSEURCITY_HOURLY:-run-7/prepare-senseurcity}"
    # wait up to three hours for the run that prepares the tables to publish them
    for _ in $(seq 180); do
      curl -fsI "$base/unit_locations.csv" >/dev/null 2>&1 && break
      sleep 60
    done
    for city in Antwerp Oslo Zagreb; do
      curl -fsSL --retry 5 -o "$data/senseurcity_hourly_${city}.csv.gz" \
        "$base/senseurcity_hourly_${city}.csv.gz"
    done
    curl -fsSL --retry 5 -o "$data/metadata_dates.csv" "$base/metadata_dates.csv"
    python -m airtwin.cli colocation --input "$data" --output "$out"
    ;;
  reproduce)
    # every experiment with the configured twin; the tables become the new reference
    python -m airtwin.cli download
    python -m airtwin.cli reproduce --smoke --update-reference
    python -m airtwin.cli reproduce --update-reference
    python -m airtwin.cli report
    mkdir -p "$out/results"
    cp -r results/. "$out/results/"
    cp README.md "$out/README.md"
    ;;
  design-one-*)
    # one design candidate per machine, so a slow candidate cannot hold up the others
    python -m airtwin.cli download
    python -m airtwin.cli design --candidates "${task#design-one-}" --output "$out"
    ;;
  design-v4-*)
    # the v4 design study on Beijing year 2, split into groups that run on separate machines
    case "$task" in
      design-v4-0) names="ratio_track_l10_q7" ;;
      design-v4-1) names="v4_effect15,v4_effect20,v4_improve45" ;;
      design-v4-2) names="v4_effect15_imp45,v4_common,v4_common_effect15" ;;
      design-v4-3) names="v4_confirm48,v4_common_confirm48,v4_effect15_conf48" ;;
      design-v4-4) names="v4_all_conf48,v4_limit7,v4_common_limit7" ;;
      *) echo "unknown design group: ${task}" >&2; exit 2 ;;
    esac
    python -m airtwin.cli download
    python -m airtwin.cli design --candidates "$names" --output "$out"
    ;;
  *) echo "unknown task: ${task}" >&2; exit 2 ;;
esac
