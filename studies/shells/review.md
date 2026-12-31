# Review of the square-class obstruction

**Review scope** The proposed result is an infinite extension, not the previous finite numerical sweep. Pache's [Lemma 24 and Proposition 26](https://hal.science/hal-00004264v1/file/harpacven.pdf) already supply a weighted theta series and a test to 1,200. [Bannai and Miezaki](https://arxiv.org/abs/1004.1520) discuss this question in the third remark of §7. They treat two-dimensional lattices. [Work on D4](https://arxiv.org/abs/2303.09000) treats a different dimension and moment. We searched citing papers, arXiv and OpenAlex for cubic shells, harmonic strength, Lehmer-type nonvanishing and theta series. We found no equivalent statement for these ternary square classes. This was a targeted search.

* The tempting parity argument breaks when a prime divides both the squarefree part and the scale. A separate descent and the nonzero prime coefficients are needed. If one inserts a zero even coefficient artificially, the second term of the ramified sequence vanishes. The exception in the theorem cannot be skipped on recurrence grounds alone.
* Checked the line count and the degree of homogeneity against direct signed sums. At three the two local terms differ by 81. Changing the symbol sign, the neighbor multiplicity or the exponent on the return term fails these comparisons. Prime two has its own reduction.
* Validated the coefficient sieve with different products in products.py. The comparison uses Pache's formula and an additional modular-form product. The proof only needs the nonzero residues from check.py. The FLINT computations are not formal proofs. A second unconditional route to the first million coefficients by signed triple counts is also available in this project's preliminary calculations.
* A positive-weight counterexample at squared radius nine rules out an extension to arbitrary weights. No universal three-dimensional nonexistence claim, practical lower threshold or implication about a full gas solver follows.


## Additional check before inclusion

Rechecked the powers of p in the neighboring-lattice count, including the vectors divisible by p. Six signed images of the first imaginary unit give equal sums by permuting the three imaginary coordinates. An additional reading found no missing shared-prime case. The fourth-moment obstruction disappears on the radius-three example when the sampling probabilities change.

## Reassessment · 31 December 2026

The neighbor identity is a classical Hecke relation. The narrower contribution is the parity test together with a certified range of starting classes, which it extends to every integer enlargement.

An independent convolution of weighted theta series tested the recurrence through norm 200,000 for the applicable odd primes. A nonempty shell is necessary throughout. We leave the general squarefree case open.
