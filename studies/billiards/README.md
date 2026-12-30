# Two exits in a circular billiard

Read note.md for the placement rule, finite-time estimates, converse arguments, scope and prior work. This is a research draft with internal review. The checks below exercise parts of the argument. They do not determine the truth of any Riemann hypothesis.

## Reproduce the comparisons

Use Python 3.12, uv, and a C++17 compiler. Source runs generated the CSV files in this directory. Run in a copy to retain the originals.

```sh
shasum -a 256 -c SHA256SUMS
python3 exact.py
uv run --python 3.12 certify.py
uv run --python 3.12 finite_bound.py
python3 profiles.py
c++ -std=c++17 -O3 -pthread particles.cpp -o particles
./particles >particles.csv
uv run --python 3.12 finite.py
uv run --python 3.12 characters.py >characters.log
```

* exact.py uses exact integer arithmetic and sorted quadratic events. In global.csv, X is the reciprocal width and the offset is measured in widths from the opposite point. A nonunique minimum on a flat interval is represented by its two endpoints. Minimum and opposite values use the flow measure and bounce clock. Multiply both by π/2 for the map measure with time clock.
* certify.py builds interval bounds directly from the coprime sines at each period and compares them with global.csv. In certificates.csv the offset is between left/scale and right/scale. The first, second and third sine powers give case 1, either mixed case up to scale, and case 3. The exterior floor must exceed the interior ceiling. The mesh covers all nonoverlapping placements up to reflection.
* finite_bound.py uses those coefficient bounds and equation (2) to bound the relative cut at finite times for all four choices. In bounds.csv the quoted fractions are exact. The 2p and 2pp tags designate the two mixed cases in order of appearance.
* profiles.py compares the integrated gap law to an exact Fourier calculation at 1,152 points and writes the limiting profiles for six rational reference separations.
* particles.cpp follows the actual rotation until both particles exit or the last requested time passes. Each paired trial uses the same launch for both layouts. The four rows at a given time use the same random samples. Map positions have density proportional to sin(πf). The flow rows reweight by 4 sin(πf)/π and use a uniform fractional first flight for the time clock. Labels 1 through 4 in particles.csv mean cases 1, 2′, 2″, 3. Seeds are in the file. Approximate trajectories can depend on platform arithmetic.
* finite.py computes deterministic case 1 probabilities with rational endpoint comparisons and 160-bit Arb arithmetic. The one-step convention takes exactly T successive collision checks and a uniform first phase. The extra comparison to the paired simulation runs where the times overlap. The 128-bounce point is integration only.
* characters.py tests the projection and opposite-angle identities and the large-prime asymptotic. It also prints the expected residue magnitude in the map-time case for separation 1/5. The maximum error is for the finite coefficient comparison.

All clocks use a unit radius and unit speed. The long-time ratio, finite-time error bound and finite-horizon probabilities are different quantities. The assumed exits stop a point trajectory at its next collision in the opening.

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

## Finite correction, alignment and sign checks

These are the additional checks for (10) to (17) in the extended draft. The finite-time localization and endpoint grouping build on the published Bunimovich and Dettmann work and on Sergaev's November 2026 preprint, sections 2 and 6. The evidence includes the internal prediction plan. Run in this order with assertions on.

```sh
uv run --python 3.12 windows.py
uv run --python 3.12 cross_window.py
uv run --python 3.12 poles.py
uv run --python 3.12 select_sizes.py
uv run --python 3.12 signs.py
python3 rational_rate.py
python3 precision.py
```

* windows.py integrates the linear gap ramps over the disjoint rational windows in the bounce clock for case 1. It finds the two possible slopes for odd periods, and follows the switch at 2d/n for even periods when the two sets of opening copies nearly merge. finite_rate.csv has the actual finite score and the long-time score. alignment.csv compares the changes near perfect opposition against (14).
* cross_window.py also evaluates all possible endpoint-order changes using finite.py, with no window or grouping assumptions. The two interval answers overlap on every case in window_cross.csv.
* poles.py gives interval bounds for the first conjugate pair in (12) and checks the representation against a separate partial sum. The powers 1, 2, 3 in residues.csv designate the three normalized sine powers. The two mixed conventions give the same normalized residue.
* select_sizes.py writes test_plan.csv, following checkpoints.md. The pilot ran before the choice of the grid. The 44 new sizes were selected by formula ahead of the larger calculation. This is an internal plan. Each of the two statistics has its own phase grid. The CSV contents are checked by digest in signs.py.
* signs.py encloses over 1.59 million cotangents or endpoint terms and uses exact integer prefix sums to evaluate (17). In moments.csv the three intermediate sums are rounded for readability and the last two columns are outward bounds. signs.csv records every checkpoint and a directed enclosure for each statistic.
* rational_rate.py can be run by itself with test_plan.csv and signs.csv. It requires only Python 3.11 or later. It constructs the weights with integer and rational arithmetic, using the power series for the cotangent, removes multiples of primes directly and sums the orbit contributions without the prefix trick. The looser enclosures in rational_signs.csv are then compared with signs.csv. Both implementations use the same theoretical gap and density bounds. Agreement is a cross-check of the computations.
* precision.py uses the outward score enclosures and measured sign margins to give sufficient tolerances in tolerances.csv. The last checkpoint can be reversed at the relative perturbation given in precision.log. The bounds allow adversarial directions on each of the four probabilities separately. They exclude geometry and model errors.
