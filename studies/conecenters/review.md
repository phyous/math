# Adversarial review

## Which conjecture?

The [published article](https://content.ems.press/assets/public/full-texts/serials/jst/7/4/15151/online/10.4171-jst-185.pdf) has a one-way containment in Conjecture 3.2 on page 1046, then “if and only if” in Conjecture 3.3 on page 1047. The preprint uses 4.2 and 4.3. We disprove only the added sufficient direction, interpreted literally for nontrivial families as in Proposition 2.11. This could be an unintended strengthening in the text. Our result proves the necessary containment for all sets including the specified type of cone. We do not claim to settle the general one-way problem.

[Greilhuber’s Theorem 1](https://arxiv.org/abs/2407.07039) is indispensable. It supplies the two possible degrees, and does not address the placement of extra receivers or the support threshold. We specialize to Euler’s number by integer minors, making the counterexample explicit. Searches covered harmonic cones, Paley–Wiener nodal sets, spherical means and injectivity, and public working repositories using Agranovsky, Greilhuber and the conjecture numbers. Priority remains open.

## Attacks

* Isolated points could be viewed as an artifact of the wording. The union with the entire intersecting line is connected, algebraic and still contains both forcing points. Direct Helmholtz separation proves the obstruction for analytic frequency families without a convention about distributions.
* A single frequency can miss a mode at a Bessel zero. Both coefficients vanish on a whole interval near zero, which suffices by analyticity. Using two generic angular samples at just one frequency would be inadequate.
* Equal radius alone or equal product alone does not make two nonzero-product receivers redundant. The two Taylor orders separate these cases. The replay tests each failure by direct angular integration. The common zero-product case is different and allows any radii.
* A formal Bessel cancellation might require a noncompact object. We use actual compact ball densities and radial smoothing. The case of equality of object radius and receiver radius distinguishes functions from distributions. Omitting square integrability in the support-bound claim gives a counterexample in the paper itself.
* The transfer matrix is singular at the square root of 63. A pointwise inverse would be invalid. Removing short intervals and using the finite Fourier support retains a fixed fraction of the total energy. This bound is restricted to the exact cone null space. It is not a stability theorem for a noisy full reconstruction.

## Replay

Run **python3 check.py**. Independent finite ranks, angular quadrature, a true two-center determinant, two failed cancellations and band separation at the boundary all pass. Lean checks algebraic elimination, the Taylor constants, the transfer matrix determinant and squared norm, and the numerical margins. Harmonic analysis, the all-degree theorem, support bounds and analytic continuation are outside the formal check. No external validation is claimed.


## Additional check before inclusion

The published text of Agranovsky’s Conjecture 3.3 on p. 1047 says ‘if and only if’. We checked the two points (1,0,0) and (1,1,2), the line through them, and the full-rank argument specializing Greilhuber’s Theorem 1. This refutes sufficiency as printed for nontrivial families. The one-way Conjecture 3.2 remains open in general.
