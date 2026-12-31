## Adversarial audit

- Latitude blindness of an edge-on thermal map is known [1]. We checked whether a full spectrum plus exact local energy balance might remove it. The Planck moments recover the projected heat distribution, leaving precisely the latitude assignment in this model. The extremal rank matching optimizes over this unknown distribution. Fixed-marginal directional transport is prior work [2].
- The closest physical comparisons include constrained latitude structures in Morris et al. [3], a longitude-dependent reflector in Heng et al. [4] and the spectroscopic phase-curve analysis in Splinter et al. [5]. We found no matching all-map extremal result in them. A literature search cannot establish priority.
- The most extreme pair includes zero-temperature patches. Requiring all local albedos to lie between 0.1 and 0.9 still permits a gap above nine percentage points. Direct angle quadrature reproduces both spectra, and a changed viewing latitude separates them. Exhaustive finite assignment at eight ranks tests the analytic reduction.
- The integer certificate checks trigonometric brackets independently of the floating-point root finder. The proof uses the dark nightside to invert projected brightness and excludes occultation mapping. The outgoing blackbody and incident-light streams have separate optical properties in this idealization. No quantitative extrapolation to a real atmosphere, telescope or sample of planets is justified.


## Additional check before inclusion

Checked the energy weighting and recovery of latitude-averaged moments from the derivative jumps of the visibility kernel. Matching ranks in increasing order minimizes the cost because the reciprocal factor decreases. The constructed maps preserve the distribution at each longitude. The dark nightside and lack of eclipses are essential.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper independently and an adjudication compared them. Both accept the theorem. A linear program over unrestricted maps and a separate quadrature both reproduce the value 0.1299. The first version missed the closest earlier work. [Cowan, Fuentes and Haggard 2013](https://arxiv.org/abs/1304.6398), section 4.6 and Appendix B, already show an edge-on, tidally locked planet with Bond albedo 0.25 that has the reflected phase curve of a uniform planet with albedo 0.20.

What changed in the paper:

- The abstract, the setup and the closing section credit the 2013 paper as the source of the ambiguity. The study is presented as its sharp limit.
- A new section computes the limit when only reflected light and total heat are measured. It is 13.37 points, so complete spectra lower the worst case by only about 0.4 points. The short proof was added in this revision, and we checked the value with a discretized calculation and a linear program.
- The same section notes that equal reflected curves already force equal total thermal curves in this model. Adding up reflected and emitted power therefore does not expose the 2013 example.

Still open: independent expert review, and whether anything comparable holds with eclipses, heat transport or an atmosphere. The 13-point number is a worst case that needs perfect mirrors next to perfect absorbers. It is not an error bar.
