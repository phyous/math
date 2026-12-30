# Route counts and the Dirichlet Riemann hypotheses

The technical argument is in note.md. Use a clean copy of this folder for reruns. All data are generated locally. No web queries are required after installing the tools. Files marked small and large are in ordinary decimal notation. Numbers in square brackets are ball enclosures with an absolute radius.

## Small grids

The compiler needs C++17 with GMP and the GMP C++ wrapper. For Homebrew installations add the include and library flags for the output of brew --prefix gmp. The two longest runs below can take several minutes.

    c++ -O3 -std=c++17 paths.cpp -lgmpxx -lgmp -o paths
    c++ -O3 -std=c++17 all_directions.cpp -o all_directions
    ./paths 240 1 0 > run1.0.csv
    for r in 0 1 3 ; do
      ./paths 320 4 "$r" > "run4.$r.csv"
      ./paths 1024 4 "$r" > "long4.$r.csv"
      ./all_directions 1024 "$r" > "check4.$r.csv"
    done
    for r in 1 2 ; do ./paths 125 3 "$r" > "run3.$r.csv" ; done
    for r in 1 2 3 4 ; do ./paths 125 5 "$r" > "run5.$r.csv" ; done
    for r in 1 3 5 7 ; do ./paths 125 8 "$r" > "run8.$r.csv" ; done
    python3 compare.py

paths.cpp takes the maximum coordinate, modulus and class. Modulus one is unrestricted. Class zero at modulus four means both even residues combined. The program counts all prefixes in the lower half of the direction square and pairs them with the reflection of a complementary prefix. The diagonal direction is handled afterward. Increasing loop order allows unlimited uses and decreasing order permits at most one.

all_directions.cpp takes the maximum coordinate and the modulus-four class. It multiplies the full set of generating factors in a different order. Unsigned 32-bit addition is intentional. This check cannot detect a difference divisible by 2^32. compare.py can run immediately on the supplied results and also counts small grids with recursive slope comparisons. It writes exact.csv. The Mellin_sum column is a simple double-precision sum of the partition contrast at the approximate saddle. The residual is not used to fit any exponent or estimate any large count.

## Large grids

Use uv and Python 3.12. Keep assertions enabled. Each script declares its numerical dependencies.

    uv run --python 3.12 large.py
    uv run --python 3.12 large.py --check
    uv run --python 3.12 bounds.py
    uv run --python 3.12 gauss.py

- large.py evaluates the log partition functions and moments on a vertical Mellin line. It produces giant.csv, including limits on the log base ten of C1/C3. The check mode changes precision, step, height, vertical line, the representation of beta and the decomposition of the restriction factors. Output is check-giant.csv.
- bounds.py checks overlap, numerical inequalities for endpoint conditioning and the amplitude of a simple pole. It can use the supplied CSV files.
- gauss.py performs a separate Gauss–Legendre calculation of the log contrast and means on a third line for the two examples, using the alternate representation by Hurwitz zeta. The three integrations share FLINT/Arb and the Mellin identity. They are not three external reviews. gauss.log gives the original output.

The code verifies arithmetic in the argument. It does not machine-check the proof. The unproven generalized Riemann hypothesis enters the growth ceiling. It is unnecessary for the finite comparisons or the oscillation lower bound.
