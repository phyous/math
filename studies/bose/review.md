## Adversarial review

**Existing work.** Lemm and Siebert use a gap to control interacting ground-state condensation. Sun [2] studies macroscopic marked cycles, and the fluctuation literature [3, 4] analyzes ensemble dependence. Our problem excludes the ground state in both records and asks for their joint extremes on a logarithmic scale. We checked the source articles, related arXiv and Crossref records and public working repositories. General occupancy and logarithmic structure results may admit other applications here. We make no external priority claim.

**High multiplicity and rounding.** We count orthogonal modes including multiplicities, rather than combining equal energies. Rounding the centering of a maximum changes its limiting exponent by a fixed factor. The theorem keeps integer thresholds and makes no unqualified continuous limit claim. The finite example has unequal joint and product probabilities.

**Rare energy levels.** A weak spectral limit alone is insufficient. The real spectral window narrows as the area grows. We checked the imaginary-axis bound with the constant eigenvalue temporarily present, then removed it. Condition (10) detects subedge contributions without a uniform pointwise exclusion. For instance, a hypothetical added level at inverse log area would have a nonvanishing exceedance probability and would violate the gap assumption. This stress test is about spectra and makes no assertion of surface realizability.

**Conditioning.** The independent geometric distribution is an auxiliary law. At the crossover the event imposing fixed particle number has probability bounded away from zero but can remove a large fraction of configurations. The factorization argument controls this conditioning. The unboundedness of an occupation is handled by a geometric tail moment. The estimate does not cover densities far below criticality.

**Source and validation limits.** We used the proposed classical Selberg bound for the wider family, independently of the established examples. The checks of the plane integral are numerical normalizations. They are not simulations on actual arithmetic surfaces. We make no claim that the proposed bound is necessary. A separate bound on how many low eigenvalues occur could also give (10). The transfer from the upstream theorem is not part of the local Lean file.


## Additional check before inclusion

A second internal reading checked the shrinking spectral window, the contribution of low modes, the joint exceedance and the particle-number conditioning. We checked the inverse-log-energy stress case and the finite seven-particle counterexample to exact independence. No experiment or compact-surface simulation is claimed.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper independently and an adjudication compared them. Both found the theorem correct. The heat constant, the overlap bound, the conditioning step and the exact test (10) were derived again. They differed on importance. One would have dropped the paper as standard tools applied to a question we posed ourselves. It stays as a small complete theorem with an unconditional family of examples.

What changed in the paper:

- The abstract, the theorem section and the numerical section now say that independence holds only in the limit and that the limit is very slow. In a model spectrum the two records have correlation 0.57 at area 100,000 and still 0.38 at area $e^{20}$. We computed the table from an exact formula for independent modes, and a separate calculation reproduced every row. A direct simulation confirmed the value at area 100,000.
- The advice to people who simulate such gases is withdrawn. It does not apply at sizes a computer can reach.
- Holzmann and Krauth (1999), Eq. (11), is credited as the source of the factor that separates the two records.

Still open: one review drafted an argument that the law holds on all congruence covers of a fixed compact arithmetic base without Selberg's conjecture. It has had no outside review and is not used in the paper. No compact surface has been simulated. Independent expert review is pending.
