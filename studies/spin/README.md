# Two Lorentzian drives

The argument, hypotheses, exact field normalization and limits are in note.md. All scans are reproducible offline with a C++17 compiler, Python 3.12 and the indicated Python packages. The commands below use uv to retrieve dependencies. Keep assertions enabled. Files with the same names are regenerated, so use a fresh copy for reproduction.

```sh
shasum -a 256 -c SHA256SUMS
c++ -O3 -std=c++17 -pthread series.cpp -o series
c++ -O3 -std=c++17 -pthread center.cpp -o center
c++ -O3 -std=c++17 -pthread column.cpp -o column
./series > scan.csv
./center > center.csv
./column > column.csv
uv run --python 3.12 polynomial.py
python3 check.py
uv run --python 3.12 motion.py
```

- scan.csv contains the asymmetric model at the three launch times 0, 1, −2 plus parallel controls at 0 through 10,000. Each of a,b,c,d is the residue of the plain pth derivative, before division by p factorial. Each first field records an offset 0 to 3, or −1 if none.
- center.csv uses real Bloch evolution at the common peak, for perpendicular and parallel axes. prob_p and prob_p_plus_2 record reduced derivatives, not the probabilities at two times. A nonzero residue is equivalent to a denominator hit. The det field is that of the propagator derivative inferred from the Bloch derivative at this symmetric point.
- column.csv uses a separate complex Schrödinger column, normalized powers through p−1, followed by the residual at order p with the Wilson factor −1. The two launch-zero experiments are identified by center = 0, 1.
- polynomial.py builds all polynomial entries in the right-product recursion, checks the commutator, degree, support and evaluation, and writes poly.csv. Degree −1 denotes a zero polynomial. These 331 cases include the centered exception at 5,351. The much larger offset exception at 91,331 is checked by two series methods and three starts with the no-zero lemma. We did not form its entire matrix polynomial.
- check.py compares all outputs and uses the separate unreduced integer recurrence in pilot.py. It checks the specific offset scalar requiring four tests and the centered probability through order 10,701. Its expected output is check.log.
- motion.py compares numerical probabilities from a complex adaptive ODE solver and ordered exact rotations. The parallel experiment also has an elementary reference solution. motion.csv stores the probabilities used in the figure.

The widths were chosen to allow both controls and a delayed example. These are constructed models, with no hardware measurements. The analytic claims are proposed and the infinite-prime statement is conditional.

The source file used to identify the hypothesis has SHA-256 7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d. See the pinned links in the note. The source proof was not replayed here.
