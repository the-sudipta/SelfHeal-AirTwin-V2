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
  *) echo "unknown task: ${task}" >&2; exit 2 ;;
esac
