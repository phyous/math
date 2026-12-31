# Hyperbolic particle flights · reproducibility record

Read note.md for the claim, assumptions, prior results, failed generalizations and interpretation. These are calculations on simulated paths. A measured radial threshold on the covering plane does not measure total variation in the finite quotient.

Work in a copy of this folder. Use a C++17 compiler, Python 3.12 and uv. Do not disable assertions. The Python scripts have inline dependency lists.

    uv run --python 3.12 test.py
    uv run --python 3.12 regimes.py
    c++ -std=c++17 -O3 sheets.cpp -o sheets
    ./sheets > sheets.csv
    uv run --python 3.12 adversary.py

test.py computes the delay constant for three infinite-mean powers, compiles radial.cpp and tests distances at 300 high-precision reference points. radial.csv records the trials. A row counts the paths whose lifted radius is at most T at the given time. Different times share paths. Do not treat successive times as independent. regimes.py uses the same direct sampler at four further powers. The number in flights_scale is the n used to specify the limit, not an exact number of turns.

sheets.cpp takes fresh steps using a different sampler in upper half-plane coordinates. It estimates held-out event probability differences for a coarse partition of each modular quotient. Each row uses the same number of training, test and independent uniform-label draws. test_lower estimates the excess probability for one training-selected union of sheets. Its expectation conditional on training is a lower bound for total variation. test_se is a Monte Carlo error on that conditional estimate. The origin_atom column records the observed no-turn frequency across the two path draws. Rounding differences may depend on platform. See adversary.py for independent sheet labels, spectral controls and projection tests.

Seeds are fixed in the files. The second simulator uses an independent coordinate derivation. All checks were made internally. No outside validation is implied.
