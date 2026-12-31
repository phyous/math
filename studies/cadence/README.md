# Three daily visits

Read the [revised paper](paper/paper.tex) and [earlier work and scope](review.md) before consulting the original working note. The analysis separates an idealized theorem from a simulation using catalogue periods and durations. plan.md records the catalogue comparison chosen before retrieval. No formal verification or priority finding is implied.

## Reproduction

Use C++17, Python 3.12 and uv. Scripts with inline dependency declarations use NumPy or SciPy. The downloaded CSV files are the reference run. Recompute in a copy to keep them.

```sh
shasum -a 256 -c SHA256SUMS
c++ -std=c++17 -O3 extrema.cpp -o extrema
./extrema >extrema.csv
python3 fourier.py
python3 survey.py
uv run --python 3.12 compare.py
uv run --python 3.12 second.py
uv run --python 3.12 blocks.py
uv run --python 3.12 catalogue.py
c++ -std=c++17 -O3 verify.cpp -o verify
./verify >checked.csv
uv run --python 3.12 popcheck.py
uv run --python 3.12 sensitivity.py
uv run --python 3.12 ranges.py
c++ -std=c++17 -O3 ranges.cpp -o ranges
./ranges >ranges.csv
uv run --python 3.12 ranges.py --check
c++ -std=c++17 -O3 -pthread vertices.cpp -o vertices
./vertices >extreme-boxes.csv
c++ -std=c++17 -O3 -pthread cross_vertices.cpp -o cross_vertices
./cross_vertices >cross-boxes.csv
python3 threshold.py
python3 scale.py
```

- extrema.csv contains reduced common denominator, count of sorted triples, min and max fractions, example observation times h/m and j/m, and ties. Extrema tests run inside the C++ program, so keep assertions on. For m at most 543 the score is bounded by m to the fifth power, safe with the indicated 64-bit integers. fourier.py uses a different formula for denominators up to 32 and checks the exact tail constants.
- surveys.csv contains exact one-event values and rigorous bounds for three events on uniform frequencies from w to 1. All probabilities are fractions of one. Relative cuts compare to the exact value or the full bounding interval for even spacing. The comparison routine splits the frequency axis anywhere the order of event endpoints could change. It uses rational breakpoints and floating-point quadrature of piecewise linear functions. The nine cases are listed in compare.log.
- blocks.py is the separate five-day experiment in the note. blocks.csv compares the exact sum of the two layouts for 12 widths to the short formula, then extends the short formula to inverse width 250,000. actual.csv gives finite surveys under the quadratic density, plus the uniform control. Both integrate over frequencies and phases with rational frequency partitions and floating-point polynomial integration. The script also checks the projected coefficient formula for real and complex characters and the exact moments through denominator 400. It does not reuse the NASA catalogue.
- contrast.csv contains the separate exponential-prior comparison in exponential.md. second.py compares a direct sum of geometric series with the convolution calculation at seven sizes and four rates, then continues the fast calculation. The limiting constant uses the first term of the small-argument expansion beyond 200,000. These are numerical checks, not enclosures.
- population.csv contains the planet-level simulations. summary.csv gives means and one-deletion bounds. checked.csv is the independent tally in units of 10 to the minus 11 hours of possible transit phase. Its first column is the 1-based data row after the header in ps.csv. The last columns use separate orbit numbers. sensitivity.csv records 24 additional schedules of each type, with identical timing draws applied to all planets for a given schedule. The recorded fixed-seed randomized baseline uses NumPy PCG64 seed 3036.

## Catalogue input

The frozen ps.csv is from the NASA Exoplanet Archive Planetary Systems Composite Parameters table, retrieved 30 December 2026. SHA-256 is 85d78b9afdfbafe3a0b9a5fa5341c9cf7dc1c8f40282528873b8825a5fa99606. A new query may differ as the archive updates. No network requests are needed for reproduction once Python dependencies are installed.

```sh
curl -fsSG 'https://exoplanetarchive.ipac.caltech.edu/TAP/sync' \
  --data-urlencode 'query=select pl_name,pl_orbper,pl_orbperlim,pl_trandur,pl_trandurlim,tran_flag from pscomppars where tran_flag=1 order by pl_name' \
  --data-urlencode 'format=csv' -o ps-new.csv
```

The table had 4,833 unique names. We required both limit flags to be zero. Period is in days and duration in hours. The baseline has 3,477 objects. We use only these measured parameters. The archive is not an unbiased population sample.

This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program.


## Error ranges

This stress test follows the main analysis. Read error-plan.md. The NASA table ps-errors.csv was retrieved 30 December 2026 and has SHA-256 fd0458fbb16fcdf5977f8715a55fe545c917e393876a3b987f5c9668dd529623. Use the same TAP request with this query to retrieve a later version.

    select pl_name,pl_orbper,pl_orbperlim,pl_orbpererr1,pl_orbpererr2,pl_trandur,pl_trandurlim,pl_trandurerr1,pl_trandurerr2,tran_flag from pscomppars where tran_flag=1 order by pl_name

Period errors are in days, duration errors in hours. The error ranges are a deterministic stress test. Their interpretation as independent rectangular choices is a modeling decision. Code checks all original columns row by row. The integer units below apply to periods as well as durations after conversion.

1. ranges.py writes rectangles.dat in units of 10^-11 hours, skipping unavailable errors per component and clipping three duration minima at zero. The bit mask indicates availability (1 period, 2 duration, 3 both). ranges.cpp builds valid bounds on misses with period-normalized inner and outer windows and evaluates nine endpoints and centers per object as preliminary witnesses. Its CSV values are integer billionths of probability, rounded down except the upper envelope which rounds up. sensitivity-box.csv summarizes these initial loose bounds. The nine vertices use row-major order from (lower period, lower duration) to (upper period, upper duration) with nominal in the middle.
2. vertices.cpp evaluates the full arrangement with a sorted third-cycle sweep. cross_vertices.cpp uses labelled windows and separate candidate generation on all objects that the interval method could not immediately settle. Integer products use 128-bit arithmetic where necessary. The extrema CSV columns ending in n and p give the exact fractional advantage n/p. The physical period and duration are the p and d fields divided by scale in units of 10^-11 hours.
3. threshold.py rechecks nominal results against checked.csv, tests the two grids and emits certified.csv for each subpopulation and reversal.csv with the 33 changes. Reverse means that uneven observations have higher miss probability. Exact period and duration columns of reversal.csv are in units of 10^-11 hour divided by unit_denominator. The decimal period in days is for reading. Deltas are fractions and columns ending in pp are percentage points. Fractions of a percentage point can have different signs under rounding.
4. scale.py varies the common fraction of each positive and negative permitted deviation, using the locally built vertices executable and the same zero certificates. Its bounds in scale.csv concern the minimum mean advantage in percentage points. With outer rounding a positive value certifies the sign for all inputs. With inner rounding a negative value certifies an actual reversal.
