# Adversarial review

## Prior work changed the claim

The first question was whether every path can mix under a random time. Kang had already answered it negatively and provided a general spectral criterion. We independently arrived at several noiseless families before finding their coverage by previous papers, including the [complete classification claims for A60](https://github.com/jpbruneton/open_quantum_problems/blob/d68c1bb267d008830a1a835ff752b54993f17d71/docs/reviews/2026-12-17-literature-update.md). We excluded those results. The new claim is a threshold for a Gaussian error added independently to any programmed time. The [Quantum4242 supplement](https://github.com/Quantum4242/path-uniform-mixing-classification/blob/c0e1f43f125be06b5c2e1a58767e40931906c808/publication/supplement.md) mentions separate conditional noise results. We did not see a matching critical limit in the checked sources. A search across public working notes is incomplete and external priority remains open.

## Attempted failures

A positive semidefinite target need not be a correlation matrix of signs. The proof constructs bounded block totals, controls their integer rounding, then pays for the residual with random matchings. A separate failure is possible if selected phases determine one omitted frequency or lock together a pair. Direct integer elimination found 16 zero or duplicate residual columns at modulus 323 when we excluded only one digit pair per prime. Two pairs survive the tests. Two internal reviewers examined the selection argument and the noise extension. The cosine condition uses the programmed moment in equation (2), while the full measurement condition in (1) includes the error.

The independent numerical checks use cyclotomic remainders, exact inclusion counts and integer moment bounds. We removed a zero coefficient that had been treated as a possible pivot during development. The series tail is applied only after multiplying by the same denominator used for the polynomial. We checked both the unrounded test polynomials and the integer witnesses. Lean proves the comparisons for the latter. The analytic comparison with the integral operator is in the manuscript.

## Scope

The proof does not give the exact threshold of any particular short chain. Positive-time programming can require extremely large times. The model folds signed time at zero. A clock that instead discards or truncates negative samples can behave differently. No physical device has been tested.


## Additional check before inclusion

We compared against the separate claims to the noiseless classification, including the Lean repository associated with problem A60. We have excluded that classification from our contribution. Two internal reviewers checked the construction after the change of question. A second calculation using numerical quadrature agreed with the rational bracket at 32, 64 and 128 nodes.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper independently and an adjudication compared them. Both agree that the theorem is correct as stated. One recomputed the threshold as 0.48484623706558 and rederived the noise factor and the positivity obstruction. A separate linear program over actual observation times found exact schedules at noise 0.45 to 0.47 for 6, 7 and 10 sites and none at 0.55 or 0.60 for 6 and 7 sites.

What changed in the paper:

- The abstract, the theorem section and the limitations now say that the limit concerns exactly equal odds. A short added calculation shows that a long spread of observation times keeps the odds within total variation $1/n$ of uniform at any noise level.
- Corollary 5 of the Quantum4242 manuscript of 27 November 2026 is quoted with its bound, a standard deviation of at most $1/(25\sqrt N)$. It is the closest earlier result.
- The paper of 12 December 2026 on an unknown readout delay is credited. Neither review had listed it at first.

Still open: whether the same threshold holds on every length that can mix without noise. One review proposes a proof, and the linear program found exact schedules at noise 0.47 on 8 and 26 sites, which lie outside the families covered here. That proof has not been checked by a second reader and the paper does not use it. Independent expert review is also pending.
