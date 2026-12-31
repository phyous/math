## Adversarial audit

- Guyon et al. [1] treat finite stellar size and modal removal. Xin et al. [2,3] optimize modes for resolved stars and information measures. Trzaska and Ashok [4] study physical Zernike sorting. The claimed advance is a sharp asymptotic certificate under a different objective, with unknown brightness anywhere in a disk and minimum planet throughput at every azimuth. We found no matching extremal constant in those papers. Priority is open.
- The lower bound allows all positive contractions, arbitrary partial transmission and coherent mode combinations. Restricting the competitors to exact rejection of low orders would have missed the cancellation mechanism. The polynomial projection proof handles all five azimuthal modes and the construction shows attainability in the limit.
- Exact rational dual and primal certificates avoid reliance on a nonlinear solver. A direct pupil integral checks the Bessel normalization. Finite-radius calculations show a lower improvement than the limiting coefficient and severe sensitivity to radius underestimation. The finite samples do not certify extrema.
- The stellar field is an incoherent sum of plane waves. We optimize a single separation ring with no requirement to localize the planet, no bandwidth and unrestricted passive mode mixing. Practical filters may be limited by achievable phase precision, wavefront drift and photometric noise. A laboratory realization or sensitivity prediction remains untested.


## Additional check before inclusion

We checked the allowed radial powers in all five blocks, the exact-rejection comparison and the direction of the dual bound. To keep denominators consistent, the replay now compares both filters at the same oversized edge. In the smallest table example the adapted design leaks about 32 times its own intended maximum but the comparison filter leaks another factor 4.573 at that edge.

## Reassessment · 31 December 2026

The improvement over a design for a uniform disk is about 2.23 in limiting worst-case leakage. A comparison only to exact rejection makes the gain look much larger. At the tested radii even that higher leakage is small against the stated planet example.

A separate reanalysis enclosed both optimal values at four nonzero radii under the exact optical model. The dual test keeps the omitted cross terms via an inequality for the whole residual vector. The feasible side bounds power between sampled positions by polynomial subdivision. The interval tests use rounded solver results only as witnesses, including a direct check on planet throughput. For the uniform-disk comparison we replaced a discretized numerical optimizer with least squares and a rational bracket for the common multiplier. The exact rejection and uniform-disk designs address different constraints.
