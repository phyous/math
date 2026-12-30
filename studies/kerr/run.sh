#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
if [ "${1:-}" = "--recompute" ]; then
    uv run --no-project --with python-flint==0.9.0 python replay.py --workers "${WORKERS:-4}"
elif [ "$#" -gt 0 ]; then
    printf '%s\n' 'Usage: sh run.sh [--recompute]' >&2
    exit 2
fi
for script in blind/validate.py geodesic.py mst.py source_checks.py matching_checks.py verify.py compare_modes.py; do
    uv run --no-project --with sympy==1.14.0 python "$script"
done
(cd formal && lean Certificate.lean)
printf '%s\n' "PASS symbolic checks, coefficients, mode comparisons and Lean certificate"
