#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
export PATH="$HOME/.local/bin:/opt/homebrew/bin:$PATH"
uv run --python 3.12 broaden.py "$@"
