#!/usr/bin/env bash
# Commits the files in SRC to the experiment-results branch under DEST, retrying when
# parallel jobs push at the same time. Needs REPO and TOKEN in the environment.
# Usage: publish.sh SRC DEST
set -euo pipefail
src="$1"
dest="$2"
url="https://x-access-token:${TOKEN}@github.com/${REPO}.git"
git config --global user.name "github-actions[bot]"
git config --global user.email "41898282+github-actions[bot]@users.noreply.github.com"
for attempt in 1 2 3 4 5 6 7 8; do
  rm -rf branch
  if git ls-remote --exit-code "$url" refs/heads/experiment-results >/dev/null 2>&1; then
    git clone --quiet --depth 1 --branch experiment-results "$url" branch
  else
    git init --quiet --object-format=sha256 -b experiment-results branch
    git -C branch remote add origin "$url"
  fi
  mkdir -p "branch/${dest}"
  # files above 50 MB are left out; the branch keeps tables and logs only
  find "$src" -type f -size -50M -print0 | while IFS= read -r -d '' f; do
    rel="${f#"$src"/}"
    mkdir -p "branch/${dest}/$(dirname "$rel")"
    cp "$f" "branch/${dest}/${rel}"
  done
  echo "${SHA:-unknown}" > "branch/${dest}/source-commit.txt"
  git -C branch add -A
  git -C branch commit --quiet -m "Results: ${dest}" || { echo "nothing to commit"; exit 0; }
  if git -C branch push --quiet origin experiment-results; then
    echo "published ${dest}"
    exit 0
  fi
  echo "push failed (attempt ${attempt}), retrying"
  sleep $((attempt * 7))
done
exit 1
