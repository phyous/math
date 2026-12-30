# Shape fitting in two-dimensional simulations

Read note.md for the exact population, tolerance, coverage proof and conditional extension. All work was done on model lattices. No real crystals were tested. Work in a copy of the unzipped folder. Use Python 3.12, a 64-bit C++17 compiler, Node and uv. Keep assertions enabled.

## Finite certificate

    python3 centers.py
    c++ -std=c++17 -O3 enclose.cpp -o enclose
    c++ -std=c++17 -O3 -pthread grid.cpp -o grid
    ./enclose < centers.dat > bounds.csv
    ./grid < centers.dat > grid.csv
    python3 refine.py 18 > contenders.dat
    ./enclose < contenders.dat > refined.csv
    python3 certificate.py
    python3 test_exact.py
    node verifywidget.cjs

The witness lists and initial cutoffs were selected after exploration. No statistical holdout is required for the finite comparison because each competing list has an enclosing upper bound. Optimality is restricted to the specified population, budget and cost (number of distinct sizes). We do not optimize atom count, physical energy or running time.

- centers.py implements inverse images of triangular shape with exact fractions. Its first 51 groups are the marked regions for each size in ascending order. The remaining groups are requested measurements. Duplicate center pairs are removed before rounding.
- enclose.cpp computes inner and outer intervals over vertical slabs. A tick in bounds.csv or refined.csv is 1/(2^30 * slabs) units of unnormalized area. The unit of each outer box in grid.csv is 1/grid². All integer square root approximations are checked by multiplication on both sides of the root. Coordinate products stay within signed 64-bit bounds for these inputs.
- grid.cpp forms the bitwise union on every size list and records outer box counts for the 34 contenders and the largest discarded count in each group. Rows labeled tested report numbers of lists. refine.py reads the resulting contenders. certificate.py checks counts and gaps and writes optimal.csv. It relies on the coverage programs to have correctly computed the bounds. It is not a formal proof verifier.
- test_exact.py checks all sizes on 100 rational parent shapes by forward Gram reduction versus direct inverse disk inequalities. match.js is the calculator from the page. verifywidget.cjs compares it to a different modular reduction.
- In the calculator the first vector is horizontal of length one. The second has the specified length and angle. Output edge pairs are integer coordinates in that basis. Any tied cell may be displayed.

## Scale experiment

    c++ -std=c++17 -O3 -pthread scan.cpp -o scan
    ./scan 4096 8 > cells.csv
    uv run --python 3.12 energy.py

scan.cpp draws one fixed set of parents and compares prime bands to the largest prime allowed. The cell id is the same across budgets. Four named controls have negative ids. Indices -4, -3, -2 and -1 denote square, triangular, golden rectangle and one sheared parent. For branch b=p take p*z. Otherwise use (z+b)/p. Cells are selected by distance. energy.py evaluates an equal-area inverse-cube image sum for these shapes using its Bessel expansion and checks the reference against the exact triangular Dirichlet-series product. The scale experiment is a floating-point illustration. Platform differences can affect tied branches. The median-ratio bootstrap uses 600 paired resamples. Treat these as summaries of model variability only. Population coverage for 449 and for the prime band at P=400 comes from the separate geometric enclosure above.
