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
  prepare-airheritage)
    # hourly tables of the fixed AirHeritage units, the mobile laboratory and the ARPAC stations
    mkdir -p "$work/airheritage"
    zenodo="https://zenodo.org/records/23504137/files"
    curl -fL --retry 5 -o "$work/airheritage/fixed.zip" "$zenodo/NewFixedNodes.zip?download=1"
    curl -fL --retry 5 -o "$work/airheritage/stations.zip" \
      "$zenodo/Nearby_RegulatoryStations.zip?download=1"
    # the ARPAC station files are in the old Excel format, which pandas reads with calamine
    python -m pip install --quiet "python-calamine>=0.3"
    python -I "$here/prepare_airheritage.py" "$work/airheritage/fixed.zip" \
      "$work/airheritage/stations.zip" "$out"
    ;;
  colocation-*)
    # real drift between two co-location campaigns, on the hourly tables of an earlier run;
    # every method of docs/real_drift_protocol.md runs on colocation-<dataset>
    dataset="${task#colocation-}"
    case "$dataset" in
      senseurcity)
        source_run="${SENSEURCITY_HOURLY:-run-7/prepare-senseurcity}"
        cities="Antwerp Oslo Zagreb"
        marker="unit_locations.csv"
        ;;
      airheritage)
        source_run="${AIRHERITAGE_HOURLY:-run-14/prepare-airheritage}"
        cities="Portici1 Portici2"
        marker="stations_layout.txt"
        ;;
      *) echo "unknown dataset: $dataset" >&2; exit 2 ;;
    esac
    data="$work/${dataset}-hourly"
    mkdir -p "$data"
    base="https://raw.githubusercontent.com/${GITHUB_REPOSITORY}/experiment-results/$source_run"
    # wait up to three hours for the run that prepares the tables to publish them
    for _ in $(seq 180); do
      curl -fsI "$base/$marker" >/dev/null 2>&1 && break
      sleep 60
    done
    for city in $cities; do
      curl -fsSL --retry 5 -o "$data/${dataset}_hourly_${city}.csv.gz" \
        "$base/${dataset}_hourly_${city}.csv.gz"
    done
    curl -fsSL --retry 5 -o "$data/metadata_dates.csv" "$base/metadata_dates.csv"
    python -m airtwin.cli colocation --input "$data" --output "$out"
    ;;
  paper-figures)
    # the figures of the short paper: the Beijing data and ten runs of each drift shape
    python -m airtwin.cli download
    python "$here/paper_figures.py" "$out" --seeds 10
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
