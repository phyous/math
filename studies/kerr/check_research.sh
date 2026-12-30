#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
export PYTHONDONTWRITEBYTECODE=1
sh run.sh
for script in fixedproof/check.py soft/check.py soft/epicyclic.py family/checks.py full/check.py full/transition.py; do
    uv run --no-project --with python-flint==0.9.0 --with sympy==1.14.0 python "$script"
done
printf '%s\n' 'PASS archived predictions, horizon, precession, recurrences, fixed-spin samples and ablations'
