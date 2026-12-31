## Adversarial audit

The strongest overlap came from a different field. [Zhang et al., Lemma 2, (39)–(40)](https://arxiv.org/abs/2401.00194v2) give the same scalar ring threshold in modulo sampling of periodic bandlimited signals. We dropped any novelty claim for that threshold. [Baake and Sumner, §5](https://arxiv.org/abs/1903.08736) treat circulant embedding. [Bauer, Seifert and van der Meer](https://arxiv.org/abs/2412.15642) treat generator ambiguity and entropy-production inference from a transition law, including a spacing criterion and enumeration of admissible branches. We searched stroboscopic Markov networks, sampling costs for detecting irreversibility, circulant generators, and robust periodic modulo sampling. The contribution we retain is a sharp cost comparison for a specified testing experiment, an explicit finite separation, and a phase-error law with matching bounds on general abelian jump sets. These checks cannot exclude an equivalent result under other terminology.

* Rate ambiguity alone would not establish a lower bound for detecting a strong current. The finite hard pair has a 3:1 directional bias, identical total activity, exactly matched slow modes, and a directly bounded chi-squared divergence. The error target is per hypothesis. The independent Poisson convolution agrees with the predicted near-coincidence.
* The asymptotic proof permits different unknown total rates in the null and the alternative. It uses both magnitudes and phases. Assuming unit magnitude after normalizing the observed eigenvalues would give a spurious noise estimate. Even with exact phases, finite estimates of a strongly damped mode are costly.
* Choosing the next measurement adaptively cannot bypass the lower bound because the conditional information per allowed delay is uniformly small. Taking measurements sooner than the stipulated minimum would change this conclusion.
* The exceptional rings at 3, 4 and 6 sites show that the one-delay sample estimate cannot hold for every size. Allowing arbitrary delays gives a different test. Weak currents, spatial heterogeneity, or uncertain time stamps lie outside the guarantees.

Lean checks a trigonometric reduction as a ring identity, the final budget arithmetic after clearing denominators, and the exact last-generator and radius statements. The probability and Diophantine arguments are written proofs. The replay includes rational enclosures of the finite constants, direct folding of Poisson counts and integer elimination of forbidden frequencies.


## Additional check before inclusion

Rechecked the eight-site frequencies. The first and third modes acquire whole turns, so only the second pair contributes to the probability difference. The divergence bound excludes 60 trillion readings while the two-delay bound uses 180 million at each delay. The comparison assumes a known activity ceiling and exact timing.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper independently and an adjudication compared them. Both found the proofs correct after rechecking the uses of the Hoeffding, Pinsker, Parseval, Roth and Dirichlet arguments. They differed on importance. One would have dropped the paper because the practical advice is old. It stays as a small result about cost.

What changed in the paper:

- Singer and Spilerman (1976) are credited with the remedy, a further reading at a time that is not a multiple of the sampling interval.
- A public manuscript of 24 November 2026 is credited with the six-cycle exception among homogeneous rings of length five or more.
- Tao Lin's work of 20 December 2026 is credited with asking for the sample cost of one off-grid measurement, for a pair of diffusions. We read only its abstract.
- The claims are now limited to the sample rates on rings and the classification of jump sets on finite abelian groups.
- The eight-site figures of 60 trillion and 360 million are described as loose bounds. Normal approximations put the needs near 270 trillion and five million. These are estimates.

Still open: exact constants, sensors with position errors or timing errors, rings that are not homogeneous, and independent expert review.
