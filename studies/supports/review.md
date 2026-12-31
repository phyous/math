# Internal adversarial review

- [Orsolino et al.](https://arxiv.org/abs/1903.07999) and [Vallinas Prieto et al.](https://doi.org/10.1109/LRA.2022.3184806) treat contact feasibility with more realistic limits. Trimmed convex regions are established in [multivariate statistics](https://doi.org/10.1007/978-3-642-57678-2_36). The contribution sought here is optimum placement with errors, a quantitative loss bound for uneven spacing, and the two limiting directions for general caps. A prior optimization theorem for trimmed regions or circular point configurations could narrow the novelty.
- We allowed arbitrary cyclic gaps, including repeated locations. For the general-cap upper bound, an interior point may lie beyond its assigned side of the midpoint. A tangent for positive angles alone would be insufficient. The reflection and endpoint tests in the proof handle negative angles and clipping.
- A simple contact hull ignores individual force limits. We instead enumerated all force vertices for every surviving set in the test examples. Rational squared distances on a hexagon give a positive value for one failure and exactly zero for two. With fractional caps, testing just one orientation misses the minimum in one of the two sixteen-contact controls.
- The half-cap variance penalty was challenged on 128 nonuniform layouts with explicit adverse errors. In 106 cases the upper bound on the guarantee remained positive and met the logarithmic inequality. This check uses floating point. The theorem is analytic.
- A contact controller unable to redistribute load after faults, or a plate with compliance, may give a different result. This is a statics model with ideal independent force control.


## Additional check before inclusion

We checked the order of decisions. Forces can change after the two failures and all placement errors are known. For the general-cap proof we tested the supporting tangent at the clipped end and on the reflected side. Neither arbitrary fixed forces nor a flexible board is covered.

## Reassessment · 31 December 2026

Equal spacing is uniquely optimal for movable vertical supports with a half-load cap and a positive guaranteed radius. The formula is a short consequence of averaging for this ideal static model.

The cap applies to each contact separately and the forces can be chosen after the failures and placement errors are known. The proof of uniqueness requires a positive optimum. At eight contacts with two failures the formula gives 0.353553 without placement error and about 0.277816 with five degrees of error. A fixed elastic force distribution would be a different problem.
