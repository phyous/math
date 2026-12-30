#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c publication/lock.txt
sh check_research.sh
uv run --no-project --with sympy==1.14.0 python publication/b9review/horizon_normalization.py
uv run --no-project --with sympy==1.14.0 python publication/b9review/radial_average.py
python3 publication/referee/check.py
python3 publication/bounds/check.py
python3 publication/verify.py
python3 publication/orbit_check.py
(cd formal && lean Publication.lean)
if [ "$#" -eq 1 ] && [ "$1" = "--stress" ]; then
    python3 publication/stress.py
elif [ "$#" -ne 0 ]; then
    printf '%s\n' 'Usage: sh publication/run.sh [--stress]' >&2
    exit 2
fi
echo "PASS both verification rounds"
