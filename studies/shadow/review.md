# Adversarial review

## Closest prior work checked

[De Mooij, Watson & Kenworthy, equations (1)–(3)](https://arxiv.org/abs/1709.00680) use the relevant quadratic, rigid-rotation model and resolve ring structure with parameter fits. The distinction here is a sharp unrestricted strip count, the order-seven result for the brightness kernel, and a continuum bound on a near-degenerate pair of patterns. [Tada, §3.2](https://arxiv.org/abs/2608.13163) studies photometric projection ambiguities, including multiple wavelengths. [Eftekhari et al.](https://arxiv.org/abs/1804.01490) treat Chebyshev sampling of discrete positive measures. The general sign-change argument is classical. Targeted arXiv and Crossref searches included Doppler shadow, rings, Rossiter–McLaughlin, silhouette, limb darkening and bounded moments. Priority remains unverified.

## Attempts to break the claim

* A uniform star and reflection across the equator are exact failures, so the theorem requires nonuniformity and a known half-plane. Symmetric opposite velocities do not count twice.
* At eight weights the sufficient positivity margin changes sign. We stop the full-range count at seven. We found no counterexample at eight from this test alone.
* Removing one measurement gives actual ambiguity by signed integrals of disjoint bands. For one opaque chord, two positions agree with a competing opacity and a third separates them by about 0.0000114. The direct code constructs that competitor rather than assuming it.
* A six-position null vector from a separate high-precision solve led to the rounded seven-band example. Exact rational Bernstein bounds cover every position in the specified range. Direct circular-arc integration across 1,501 positions agrees with the polynomial to absolute error below one quadrillionth. The change to a linear law raises the discrepancy at x = 0.75 to 8.76 × 10⁻¹¹. It remains small. No claim is made for every law or for partial occultation.
* Noisy deconvolution, finite exposure and spatially varying line shapes can defeat recovery. [Gonçalves et al.](https://arxiv.org/abs/2603.13463) provide an observational reason to take this caveat seriously. The construction uses a controlled shape with seven straight bands, without claiming real planets look like that.

## Recheck

Run `python3 check.py` for the rational bound and independent analytic integral tests. The Lean certificate checks the Wronskian polynomial factorization, the six sufficient positivity margins, the next negative margin and a change of variables. The analytic determinant argument, model assumptions and polynomial approximation are outside Lean. Internal review leaves the paper open to independent checks.


## Additional check before inclusion

Checked the sign-change count for two interval sets and the null vector of integrated band measurements. A separate 80-node Gauss–Legendre integration over each interval at 2,417 positions found a maximum absolute difference of about 2.170 × 10⁻¹². The uniform guarantee comes from the rational certificate. It would be incorrect to describe these two masks as exactly indistinguishable.

## Reassessment · 31 December 2026

The count uses the classical theory of Chebyshev systems and bounded-density moments. The restriction to three intervals was unnecessary. The revised proof gives all finite counts and sharp error exponents for resolved profiles.

The original margin fails at order eight, so extrapolating that proof is unsafe. The new argument uses the strict sign of a derivative moment matrix and applies the Wronskian criterion twice. Checking collisions of interpolation nodes requires the multiplicity form of the criterion. The near-degeneracy is a separate uniform calculation, and no inverse stability after arbitrary blur follows.
