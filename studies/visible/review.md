# Adversarial review

We checked [arXiv:2606.30132v1](https://arxiv.org/abs/2606.30132v1) at Theorem 1.1 and equation (12) in the PDF. The discrepancy concerns the displayed local vector and its consequence for the intensity. The proof here works directly from finite residue classes. It leaves the existence of pure point diffraction intact. We searched the literature on simultaneous visibility, diffraction of visible points and scaling near zero. Related work includes [the general lattice formula for one viewpoint](https://arxiv.org/abs/1112.1629) and [one-dimensional power-free scaling](https://arxiv.org/abs/1907.04845). A correction or a related result under different terminology could affect priority.

* At prime denominators the two formulas agree. At several composite denominators the missing phase leaves the intensity unchanged. At 15, a direct cell transform and an independent polynomial calculation distinguish them. The cells pass only the primes dividing the local denominator. Squaring the difference of the two numerator values gives five in the cyclotomic quotient, so a global Fourier sign cannot explain this.
* An average treating the phases at different primes as independent for a fixed denominator would be unjustified. The box proof uses periodic functions of three factors, bounds the error per joint residue test, and keeps the shortest side in the estimate. Separately, the numerator (2,1) proves the printed frequency rule would give a different angular conclusion.
* We tested cancellation of a putative zeta pole against all other factors. The possibility of a zero at 3w requires the second minimum-height argument. The correction at 1/3 cannot be discarded, and the reported equivalence concerns a smooth weight on one ray.
* The numerical table uses a restricted denominator window. The theorem about the whole disk uses an infinite tail bound. No inference about a finite optical setup or an observed sample is intended. The paper is a research draft for external review.


## Additional check before inclusion

Two additional internal readings checked the periodic character equation, the average over triples and its remainder, and the noncancellation argument at a zero of least height. We also checked the exceptional factor at prime two and that the local zero condition cannot hold on the boundary line. The comparison refers specifically to version 1 of the preprint.


## Second review, 31 December 2026

Two AI-assisted reviews checked this draft and an adjudication combined them. Both confirmed the corrected local intensity by direct sums at composite denominators, and one checked the sieve over three factors, including its remainder.

**What changed.** The missing inverse in [Kumar and Ospina, Theorem 1.1](https://arxiv.org/abs/2606.30132v1) is now presented as an erratum-sized correction that the main result needs, not as a headline. On 31 December 2026 arXiv still listed only version 1. The paper now credits [Keraitis (28 November 2026)](https://doi.org/10.5281/zenodo.24634041), whose section 8 shows concentration on rational rays near the origin for k-free points of the square grid as k grows. The new content is that two viewpoints at fixed depth leave a single axis, with two explicit coefficients and an off-axis bound. The section on the Riemann hypothesis now opens by saying that it is a reformulation and gives no information on the hypothesis.

**Still open.** The off-axis bound is an upper bound. The paper does not claim that its power of the logarithm is best possible.
