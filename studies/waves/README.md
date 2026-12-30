# Single-shell angular rules

Start with shell81.csv for the 102 signed integer directions and rational weights. Divide each vector by nine before computing angular functions. The weights sum to one. For other cutoffs, rules.csv lists one representative per orbit, its total mass and the weight for each distinct signed permutation. Divide the integer vector by the square root of the shell index. These are coefficients for quadrature and recovery of a bandlimited function.

Read note.md for the assumptions. Use a copy of the extracted files, uv, Python 3.12 and assertions enabled. The main tests read the included exact evidence. They do not run an optimizer.

    uv run --python 3.12 proof.py
    uv run --python 3.12 independent.py
    uv run --python 3.12 numeric.py
    python3 shells.py
    uv run --python 3.12 scan.py

To redo the search itself, run the following in a **second** working copy. It overwrites witness.jsonl. Then repeat the tests above. Solver versions can change a witness when multiple solutions are available. The programs stop on failed exact checks.

    uv run --python 3.12 find.py 20

- design.py generates orbits and uniform moments of invariant polynomials. Running it directly performs a small independent subset search through cutoff six.
- witness.jsonl is ordered by shell n, then by lowest unsettled cutoff L. Each record contains n, L, kind, and data. A rank record certifies an overdetermined system. A separator provides integer coefficients in ascending order of 2i+3j and then j for the invariant generators in the note. Subtract the uniform integral to get the zero-mean polynomial. A weights row gives the positive masses of lexicographically ordered orbits with coordinates in nondecreasing order.
- proof.py checks all 13,200 certificates with exact integers and rational arithmetic, producing optima.csv. Min and max relative weight compare to 1/N. The variance ratio is for a scalar mean at equal independent error variance.
- independent.py imports neither design.py nor proof.py. It counts points using a second enumeration and the divisor formula, then recomputes moments in a Cartesian basis. It writes rules.csv and shell81.csv.
- numeric.py checks against normalized real harmonics via SciPy and tests one leakage case and noisy means. It writes mixing.csv and the two 25-by-25 heatmap matrices. Positive and negative m use real and imaginary components, respectively. The table's leakage is the largest singular value of the coupling from degree L+2 to the recovered band. Machine roundoff and random draws may vary.
- shells.py generates moments.csv by an integer enumeration. It also certifies first equal-weight shells for strict thresholds on the squared-norm error using signs of leading principal minors. scan.py computes floating point eigenvalues for the comparison in frontier.csv. This last file includes running records and two fixed examples from the physics paper.

The minimum-shell calculation does not rely on any new conjectural inputs. The statements for all sufficiently large squarefree shells in note.md are conditional.
