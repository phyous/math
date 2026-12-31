# Adversarial review

## Closest prior work

[Luger et al.](https://arxiv.org/abs/2102.00007) analyze null spaces for rotational photometry, varying inclination and limb darkening, with a static-surface limitation on pp. 28–29. [Santos et al.](https://arxiv.org/abs/1611.07461) use the latitude-squared shear law and spot periodograms. [Taaki et al.](https://arxiv.org/abs/2601.11737) add astrometry in a model with no differential rotation. Two recent [multiband](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/multiband-stellar-orbit-identifiability/paper.md) and [positive-map](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/stellar-jitter-positive-realization/paper.md) manuscripts explicitly exclude differential rotation. The present inverse problem uses the continuum of latitude frequencies and photometry alone. Searches included stellar light-curve null spaces, differential rotation, non-axisymmetric harmonics, inclination, multiple limb laws and fractional powers in public repositories and the literature. Priority is open.

## Failure attempts

* The shear can be large enough that several orders contribute at the same frequency. Descending from the upper endpoint isolates only an open interval. The proof requires analyticity through the partially visible latitude band, plus a separate argument for the always-visible cap. We do not assume that bands are disjoint.
* A count based on linear equations alone could miss common polynomial factors. The two Rodrigues polynomials have simple interlacing-type roots and the derivative identity excludes shared ones. We also form the full coefficient matrices over rational numbers through degree 22.
* A hidden signed pattern might be impermissible as intensity. Adding small opposite perturbations to a positive constant realizes two positive maps. Direct longitude quadrature verifies cancellation for the first filter, its loss in the second and its loss with a fractional intensity term.
* A fractional exponent alone does not supply an independent equation without a singularity calculation. The term on the less visible hemisphere is analytic in the square root of the distance to the transition, while the more visible hemisphere has a logarithmic derivative. Direct quadrature checks the predicted coefficient. The small-coefficient estimate accounts for the possibility of cancellation by other visible modes.
* Pole-on, equator-on, solid-body rotation and a missing highest longitude order are genuine exceptions or limits to the arguments. The calibration result uses exact local spectral data and a nonzero top order. The numerical root check uses given edge widths, so it is not a noisy estimator. A finite lifetime of starspots, different maps in different passbands or a misspecified limb law could dominate the very small signals.

## Replay

Run **python3 check.py**. Lean checks two-filter algebra, degree-six cancellation, the triangular real count and the tilt inversion identity. It does not formalize harmonic integrals, analytic continuation, the null-space reduction or the norm bounds. The work has no external review or observational validation.


## Additional check before inclusion

We checked the degree and parity reduction, the common-root argument, the logarithmic divergence at grazing incidence and the spectral edge formula. We also checked the scope of Taaki and colleagues’ work on a fixed map without differential rotation. The calibration statement requires a nonzero highest longitude order. It does not cover arbitrary independent brightness maps in different colors.

## Second review, 31 December 2026

Two AI-assisted reviews checked the paper again. Both found the count, the two-filter statement and the edge argument correct, and an independent high-precision rank test matched the count order by order.

What the review found:

* The count of hidden patterns holds only for a linear limb law. The paper did not say so. A numerical test of the quadratic law found nothing hidden at degrees 6 and 8 and one hidden pair at degree 10.
* Three earlier papers were missing. Harmon and Crews (2000) and Roettenbacher et al. (arXiv:1009.2308) already used several filters to improve spot maps. Suto et al. (arXiv:2205.04836) gave the light curve of a small spot on a differentially rotating star.

What changed: the abstract and introduction now credit this work and name the linear law. A new subsection treats the quadratic law. The numerical test had looked at even degrees only. We prove that nothing is hidden through degree 8 and that the first hidden pair is at degree 9.

What is still open: the exact count for every quadratic law, two different quadratic laws, and maps whose contrast differs between filters. We read only the abstract of Harmon and Crews (2000).
