# Thermal light from measurements of mean occupation

Read note.md for the estimates, exact model assumptions, comparison with earlier work and proposed relation to the Riemann hypothesis. This directory contains model data only. All checks should be run with assertions enabled.

## Short verification

Use Python 3.11 or later in the extracted directory. The following requires only the standard library and the included CSV files.

```sh
shasum -a 256 -c SHA256SUMS
python3 quickcheck.py
python3 calibration.py
```

The first calculation checks inequalities for the printed coefficients with exact rational Bernstein subdivision and verifies actual alternative inputs, including four tests with one harmonic missing. It proves brackets of width 1e-12 for the two stated numerical risks at absolute tolerance 0.001. The second checks finite examples for percentage errors. Infinite extensions and analytic steps are in the note.

## Complete rebuild

Use a copy of the directory. The commands overwrite the generated CSV files. The uv commands install Python dependencies in an isolated environment and may require network access initially.

```sh
uv run --python 3.12 pair.py
uv run --python 3.12 bounded.py
uv run --python 3.12 essential.py
uv run --python 3.12 inverse.py
python3 calibration.py
python3 quickcheck.py
```

* pair.py certifies the defining constants and endpoint inequalities with Arb and writes near extremizers to pair.csv. Fractions in the CSV are exact rationals. A lower bound uses two finite sources that can be made to report identical readings.
* bounded.py checks the contraction, extremal weights and residual signs with Arb. bounded.csv records interval enclosures. mixtures.csv contains rounded values for the two extremal sources. The independent verification adds a tiny dark component to preserve the inequalities exactly.
* essential.py uses linear programming to suggest examples. It rationalizes each and verifies all constraints exactly before writing essential.csv. Different solver versions may return other valid examples.
* inverse.py tests the divisor identity through 200000, checks selected integrals directly against the exponential expansion and computes the oscillation constants. inverse.csv gives unclipped estimates and errors after clipping for perfect data. The last column is the largest shift possible in the raw sum from separate errors bounded by 0.001. One population stays fixed while the two-temperature population changes with the cutoff. Finite numerics cannot settle RH.
* calibration.py outputs calibration.csv. The relative shift column bounds the change compared to the smaller mean at any harmonic. These counterexamples require no uniform power cap.
* The log files are reference runs. Computations and the text are part of the same internal review.

The slider in the web explainer mixes a dark state with a hot state present on fraction d of trials. The hot component has y=1/(1+d). The target mean is 1, the fourth harmonic mean is 1/(4+6d+4d^2+d^3), and the true click probability is d/(1+d). The plot uses exact means rounded only for display.

## Source statement check

The ordinary Riemann hypothesis appears as the rightmost part of Results.riemann_hypothesis_standard_and_pairs. The independent export of the challenge fixes the meaning of that name. This check examines only that statement. It does not run a proof kernel, rebuild the anonymous source, or establish correctness of our derived arguments.

Use Python 3.11 or later with assertions enabled. Provide about 1.3 GB of local space. This separate optional check uses the public export from Andrew Sutherland at https://math.mit.edu/~drew/gln/ as listed on 30 December 2026.

```sh
curl -fSL 'https://math.mit.edu/~drew/gln/exports/Results-challenge.ndjson.zst' -o challenge.ndjson.zst
echo '803c1bed10f74e2dff278e6162e6cc042814573a882150335451a0e18b9c2748  challenge.ndjson.zst' | shasum -a 256 -c -
zstd -d -k challenge.ndjson.zst
python3 trace.py challenge.ndjson
```

The script first checks the decompressed digest. The printed abstract syntax in trace.txt uses zero-based de Bruijn variables. Expression 15578680 projects to 15578676 via four rightward conjunctions. The result references the global Mathlib symbol RiemannHypothesis (619213), distinct from the scoped name MainClauses.ArithmeticGeometry.Selberg.RiemannHypothesis (634549). The definition is at https://github.com/leanprover-community/mathlib4/blob/v4.34.1/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L182-L186. The larger Dirichlet claim requires further interpretation.
