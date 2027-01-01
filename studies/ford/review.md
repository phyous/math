## Adversarial review

**Prior result.** We checked Verjovsky [3] §§3, 5 and 6, including the signed observable, the small-step second-difference theorem and the explicit open mean-square problem. The conjecture concerns a single scan, not its change. The exact joint formula in (1), its coefficient for all mixtures and the long-step criterion are the contributions proposed here. The chord representation, its relation to RH and the idea of resolving rational frequencies through a square-root cutoff are earlier work. Searches of arXiv, Crossref and GitHub for the paper, Ford-disk density, smoothed totient sums and mean squares yielded no direct match. Related arithmetic error terms make priority uncertain.

**Hardest analytical step.** Simply retaining frequencies below a chosen denominator would ignore a tail whose cumulative absolute size can be large. Separation at fixed numerator and dyadic denominator gives a bound before reducing fractions. We checked the powers of the numerator in both norm terms. Replacing finite numerator multiples by an infinite series is a different error. It is controlled after reduction using the smaller frequency spacing. Both errors are multiplied by at most a square root of a logarithm in the passage to a second moment. The proof requires the logarithmic margin in the stated range.

**Potential cancellations.** Removing the denominator with two-adic valuation four gives the wrong signed variance. The Lean calculation uses the original dilation multipliers. Direct finite Ramanujan sums in Python and a truncated divisor calculation check the reduction. The Mellin filter roots are outside the open strip containing shifted zeta zeros. The long-step reversal uses injective translations with possible gaps, allowing repeated visits in a block. It would be invalid to assume disjoint forward images.

**Finite resolution.** Midpoint integration converged poorly at singular cell edges. We changed variables separately in every cell, then varied quadrature order. An early test at spacing twelve showed a large difference between the small-window mixed moment and the limiting series. Keeping that case, we compared an accelerated chord calculation against direct summation and then enlarged the observation window. The discrepancy shrank from about 0.026 to below 0.00074. These checks expose normalization mistakes. They cannot certify the growth of the window or RH. No outside review of this manuscript is assumed.


## Additional check before inclusion

A second derivation recovered the dilation table, the coprime correction, the one-sixth correlation, the ratio of standard deviations and the lower-bound coefficient. We checked the derivative estimate against the published version, the logarithmic margin on the frequency tail, the backward-orbit count and the strip containing all possible poles. The full conjecture about the original, undifferenced signal is not resolved by these arguments.


## Second review, 31 December 2026

Two AI-assisted reviews checked this draft and an adjudication combined them. Each rebuilt the frequency weights and the matrix independently and got the same entries, and a direct chord scan agreed with the frequency sum.

**What changed.** The abstract now says that [Verjovsky's Conjecture 6.1](https://arxiv.org/abs/2612.09915v1) is not proved and that taking differences is what makes the problem tractable. It also says that one sixth belongs to his four-height filter. A new remark shows this. Zero mean and compact support fix two of the three factors of the filter. With the third factor removed the same calculation gives a correlation of about 0.367. The paper now cites two complementary criteria for the Riemann hypothesis on Ford-circle data, an [rStation paper of 15 November 2026](https://rstation.ai/problems/riemann_hypothesis/papers/161/v1) and [Romero (26 October 2026)](https://doi.org/10.5281/zenodo.23674086). Heath-Brown's 2016 paper was already cited for the derivative estimate.

**Still open.** The asymptotic for the undifferenced mean square is untouched. The equivalence with the Riemann hypothesis says nothing about whether it holds.

## False variants and limits, January 1, 2027

The matrix replay reconstructs the filter by multiplying its three linear factors. It derives the two rows by testing divisibility before reducing each dilated frequency. Splitting a numerator into an odd part and a power of two then gives the mass of the primitive shell. A direct cubic-weight sum over 32,768 numerators checks this proportion.

Two coordinated changes alter a divisor weight or the two-adic averaging factor together with all the local matrix and correlation assertions that would otherwise conceal the change. The new calculation detects both. Other changes target the filter, a diagonal entry, the correlation and the numerator condition. Neither the growing-step asymptotic nor the analytic cancellation of oscillatory terms follows from the finite replay.

From the repository root, run `python3 scripts/mutations.py ford` to test the [deliberate changes](mutations.json) on disposable copies.
