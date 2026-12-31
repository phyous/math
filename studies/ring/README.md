# Circular walks · reproduction

Work in a fresh copy of this directory. Python 3.12, uv and a C++17 compiler suffice. All programs are deterministic. Keep assertions enabled.

    python3 frob.py
    c++ -O3 -std=c++17 -pthread survey.cpp -o survey
    ./survey 1000000 6 > survey.csv
    uv run --python 3.12 check.py
    python3 stats.py

The included survey.csv allows rechecking the proof, frequencies and direct counting controls without running survey.cpp. The second numeric argument sets the thread count. No personal or observational data are used. See note.md for the claim and its conditions.

- frob.py enumerates fields of orders p, p² and p³ using explicit quotient rings of degree at most three. It counts squares, determines the first three power sums of Frobenius and recovers its degree-six polynomial by Newton identities and the functional equation. small.csv includes those power sums and the quotient polynomials, with coefficients in increasing order of degree. The program searches for a common auxiliary prime above 31 and tests irreducibility by gcd.
- check.py builds the local polynomial coefficients again using Euler products and resultants via FLINT, and checks the witnesses by factoring modulo 131. It independently verifies the set of eligible primes, all parity and size constraints, multinomial counts and circular dynamic-programming tests. It uses no complementary substitution in the direct tests.
- survey.cpp sums quadratic characters directly, pairing reciprocal polynomials to reduce work. The entry for jump a is the home count excluding the all-stay route, reduced to a signed residue. In increasing order a=1,2,3,4,5,6 these also give the home counts for 1,2,3 followed by the opposite-space counts for 3,2,1. The all-seven route is excluded from each opposite count. The division in the modular remainder helper uses a floating estimate followed by exact integer correction. At p<=10^6 and product below p² the quotient estimate is within one. The program checks Weil and parity bounds.
- stats.py derives theory moments by exact determinant expansion, enumerates the empirical sign patterns, both with and without trivial paths, and reports pairwise statistics. signs.csv excludes the trivial paths. The positions in the pattern use the same order as survey.csv. The two frequency columns have different denominators. Zero entries are not assigned a sign. moments.csv uses all rows, including zeros. pairs.csv conditions only the sign comparison on its pair being nonzero.

No fit to the numerical histogram enters the proposed proof. Reported empirical frequencies are descriptive, without an assumption that observations across primes are independent random samples.
