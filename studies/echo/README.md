# Echo · same-frequency waves and paired sensors

Work from a copy of the directory. Use Python 3.12 with uv and keep assertions enabled. No network data are needed after installing the Python packages. Each script names its dependencies inline. The full numerical matrices are computed locally and are not supplied as opaque binaries.

    export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3
    python3 geometry.py
    uv run --python 3.12 classify.py
    uv run --python 3.12 ramification.py
    uv run --python 3.12 independent.py
    uv run --python 3.12 certify.py
    uv run --python 3.12 experiment.py
    uv run --python 3.12 counter.py
    uv run --python 3.12 steer.py

The order matters as later checks read earlier output. All CSV files are included. Floating point rank and condition estimates can differ between libraries, especially in ill-conditioned controls.

## What each run does

1. geometry.py finds the first ten prime values of a² + M(M+1) with positive integer a near sqrt(M(M+1)), searching alternately down and up from M. It uses trial division. It checks all 1024 cosets and every one of the 1048576 matrix identities exactly. sites.csv holds the upper half-plane transformation for each detector. angles.csv records each rotation through its cosine. Signs and column masks put the first prime in the least significant bit.
2. classify.py enumerates three primitive field possibilities under the correspondence in note.md. It checks the squared volume inequality exactly, uses elementary symmetric mean bounds, necessary power-sum conditions, derivative discriminants, polynomial discriminants and Sturm chains, and factors integral polynomials with FLINT. Printed counts start with candidates after the coefficient and total-ramification bounds, followed by those sent to the discriminant test, those with positive discriminant divisible by the proposed field discriminant, those with square quotient, those totally real and those irreducible. trial4.csv gives the three survivors for total ramification, with coefficients constant first, polynomial discriminant and hypothetical lattice index. trial5.csv is deliberately empty. The smaller quartic case must be empty.
3. ramification.py tests every coset required for the two local maximality checks. Multiplication by the defining root is represented by its integral companion matrix. Division by r of a proposed integral lattice element requires divisibility by r^k of characteristic coefficient k. The middle polynomial fails the cubic resolvent check instead.
4. independent.py searches wider boxes by taking the resultant with the formal derivative as a polynomial in the constant term. It uses the other trace sign, no moment or derivative screening, and separate SymPy root counting, maximal orders and Galois group calculation. This implementation shares the mathematical bounds, and SymPy can use FLINT as a backend. It is a cross-check within one investigation.
5. certify.py uses 160-bit real and complex ball arithmetic, explicit series remainders and operator norm bounds. It verifies the inequalities used at the axis and diagonal without computing a large floating point matrix. It deliberately uses only the first seven Fourier coefficients. It does not establish the general one-quarter correspondence.
6. eigenwave.py computes small Fourier coefficients from ideal classes. experiment.py recovers all sign choices from actual bottom rows and checks primality again using FLINT. It applies the projections to 63 perturbed examples with 3200-bit ball arithmetic and compares them with the disk rotations. A singular value decomposition tests the full finite system. strength.csv is the diagonal singular spectrum. progression.csv uses increasing initial subsets of the ten primes. outcomes.csv includes the center and axis controls. noise.csv contains 256 trials at each noise level, with standard deviations relative to a single wave's central amplitude and coefficient vectors normalized to Euclidean length one.
7. counter.py changes the displacement direction and the number of raw measurements, and compares stacked readings to differences. An axial stack can have a numerical rank that depends on tolerance. Only the half-differences and centers have certified rank here. The random direction controls use seed 728509. steer.py computes the interactive graphic. Each row ends with the first 16 by 16 matrix corner, row-major. The figure reports the full 1024 by 1024 system. Intermediate angles are numerical estimates. All slide positions use the same disk radius of 1/20, except the separate center case.

See note.md for the exact statement, the status of each part of the argument and prior work. The level is exceptionally large. The projected matrix identities let the simulations work with a small number of coordinates even at this level.
