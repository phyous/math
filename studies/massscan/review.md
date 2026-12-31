# Adversarial review

## Prior work

The leading jump picture is established in [Bakhti and Smirnov](https://arxiv.org/abs/2001.08030), after equation (14). A two-state endpoint expansion appears in [Soga, §1](https://github.com/gawakkyu0603-bit/physics/blob/45d8049d06cdaa5d3c3a410281b73fd03e710cf7/OpenRSI-Physics/physics-commons-pc91110/solution.md). The new claims are the full half-line two-sided norm comparison with no layer spacing condition and the fixed-layer finite-window exponent obstruction.

Two public reports by Zhang and Cui matter here. The [finite-layer result](https://github.com/DelicateNorman/two-flavor-profiles/blob/7712f072ae1785c58886f95e32b0c264b1db5487/proof.tex) treats flavor incidence and retains a reversal ambiguity. Its finite-band example allows unbounded layer counts. We adapt its antipodal argument to shrinking slabs, matching low spectral derivatives and using the mass eigenstate entrance and the parity of probabilities. The [smooth mass-incidence problem](https://github.com/DelicateNorman/neutrino-matter-ambiguity/blob/31f0ff2330e13a5419d71ecfe5d34b3502d1742b/proof.tex) has different regularity assumptions and reports exact ambiguities at maximal mixing. Our constants depend on the maximum number of layers. Searches covered geotomography, attenuation, neutrino inverse scattering, finite layers, mass-to-flavor signals, Lipschitz recovery and public working repositories. Priority is open.

## Failure attempts

* Different gaps can produce the same observed frequency. We peel the smallest remaining product of gap and distance and subtract all its known companions. Direct three-state evolution tests exact collisions at two frequencies. Equal active gaps and zero terminal coefficient are excluded, so we do not rely on division through a cancellation.
* Analytic continuation yields no quantitative stability on a bounded interval. The antipodal examples permit strong cancellations with a fixed layer count, and a three-piece control gives fourth-order signal loss. Uniform estimates from finite-band data based on (1) would be incorrect.
* Shrinking interfaces defeat a rank test at fixed endpoints. We explicitly analyze weakly disappearing normalized differences. After rescaling the leftmost energy-carrying interval, either the outermost support edge or an isolated translated Fourier component survives. This handles several simultaneous scales without a lower bound on their ratios. The single pulse energy limit supplies a separate numerical control.
* The full-band measure is unweighted inverse energy. Detector response, a mixed source and unknown energy calibration change the observation model. No laboratory or field validation is implied.

## Replay

Run **python3 check.py**. The direct diagonalization is independent of the large-frequency expansion and its tests include reversal. Lean checks exact telescoping, phase isolation, the parity inequality and numerical constants. Functional analysis, perturbation theory and Borsuk–Ulam are not formalized.


## Additional check before inclusion

We separately checked the sign of the single-transition expansion, the derivative argument for a shared interface, and the two rescalings in the lower bound. At the detector the largest active gap controls the edge of the rescaled transform. Farther out the smallest gap isolates the first interval. We checked the parity and degree argument for the fixed-count finite-window obstruction. The full-band theorem integrates over all positive inverse energies.

## Second review, 31 December 2026

Two AI-assisted reviews checked the paper again. Both found the concentration argument, the parity step and the degree count correct.

What the review found:

* The distinct-gap and nonzero-coefficient conditions were in the paper but not in the public summary. The summary also did not say that stable recovery uses arbitrarily low energies.
* At maximal two-state mixing the finite-window limit is worse than the paper stated. Profile pairs exist whose signals differ only at order $\epsilon^{2N-2}$, so the exponent ceiling is $1/(4(N-1))$ and not $1/(4\lceil N/2\rceil)$.

What changed: the abstract and the public summary state both conditions and the need for unlimited low energies. A corollary with a short proof adds the lower ceiling at maximal mixing. We checked the reflection identity behind it numerically, and a separate high-precision run gave the predicted orders 6 and 8 for four and five layers.

What is still open: computed constants for the full-spectrum estimate, any positive exponent on a finite window, and stability when gaps coincide or the detector coefficient vanishes.
