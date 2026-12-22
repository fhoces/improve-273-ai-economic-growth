#!/bin/sh
# Usage: sh run_all.sh [output folder]
set -e
cd "$(dirname "$0")"
OUT="${1:-out}"
mkdir -p "$OUT"
python3 code/limit_grid.py "$OUT"
python3 code/derivation.py "$OUT"
python3 code/fig1.py "$OUT"
python3 code/checks.py "$OUT"
python3 code/footnote8.py "$OUT"
python3 code/sensitivity.py "$OUT"
python3 code/test_second_check.py "$OUT"
