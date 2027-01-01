## Adversarial review

The sign proof must cover a real interval for every support size. An exploratory four-term-order polynomial in dimension 53 with coefficients $(264,-76,115,-3,3)$ has a negative spherical mean and passes several finite samples. On support parameter $s=14$ it is negative at $x=1/4$ despite positive values at zero and one. The replay keeps this failure. The accepted forms pass exact subdivision in Lean and Python and a separate rational Sturm test. This includes repeated roots and the axis.

Rounding is particularly dangerous for the 27-coordinate construction. The smallest positive orbit mass is about $0.00004141$. Exact elimination from an individual monomial calculation gives all four positive rules, including all lower moments. The Lean certificates instead multiply out integer identities for the symmetric monomials. The supplementary seven-degree calculation uses interpolation and is checked on dimensions 53 through 499.

The published [Tanino et al. article](https://doi.org/10.5802/alco.441), especially Definitions 2.2 and 2.19, Theorem 3.1 and Problem 6.1, fixes the positivity and shape conventions. [Sawa and Xu](https://arxiv.org/abs/1108.3385) treat the one-exceptional-orbit method. Our obstruction applies regardless of orbit count, and their lower-dimensional constructions respect these limits. We searched zbMATH for corner vectors, spherical cubature and hyperoctahedral rules. OpenAlex reported three citations to the 2025 article, but its citing-work list was unavailable within the public query limit. The journal's citation widget listed none. A later independent answer remains a priority risk.

These limits do not apply to other shapes or negative weights. Signed cancellation is exactly what the separating argument rules out for a positive measure. Exactness of a high-degree rule need not imply economical sample count.


## Additional check before inclusion

We checked why normalizing the projected points preserves their permitted shape, why the two homogeneous substitutions cover the entire positive quadrant, and why rotation matrix entries and degree-two quaternion products give each other. We also checked the three-coordinate obstruction at degree 18. The proof assumes positive weights and the specific restricted shapes.


## Second review, 31 December 2026

Two AI-assisted reviews checked this draft and an adjudication combined them. Both rebuilt the exclusion certificates in exact arithmetic and found them correct. The answer to Problem 6.1 stands.

**What changed.** The first version presented the whole table as new. It was not. The paper now says, row by row, what was known. The dimension-three row belongs to [Heo and Xu, Theorem 2.1 and Table 2.1](https://doi.org/10.1090/S0025-5718-00-01198-4), including the obstruction polynomial. Degree 13 in dimension four was reached by Tanino et al. Sawa and Xu reached degree 11 in ambient dimensions 4 through 24 and degree 9 up to dimension 45. While making these corrections we also opened [Bajnok, Proposition 19](https://arxiv.org/abs/2406.04023). It already gives the degree-seven rules in every dimension, so our construction for dimensions 53 and higher is a restatement. The new constructions are degree 11 for dimensions 25 through 27 and degree 9 for dimensions 46 through 52. We checked Sawa and Xu's rules in dimensions 24 and 45 exactly. The abstract now says that weights are positive, and the paper cites [Hoegfeldt](https://doi.org/10.5281/zenodo.25694383) for concurrent work on orbit counts with weights of either sign.

**Still open.** Hoegfeldt's file is restricted, so we rely on its public abstract. We found no structural reason for the thresholds at 27 and 52. The certificates came from a search.

## Scope of the checks, 1 January 2027

The paper now gives three explicit sums of nonnegative terms for the obstruction in four coordinates. The result `StudyCorner.obstruction` excludes a finite positive solution to the displayed ten moment equations with arbitrary nonnegative real ratios. The reduction to those equations uses the written symmetry and integration arguments. In the other dimensions Lean checks finite integer certificates. It does not formalize the passage from subdivision to a continuum or the projection argument.

A second [reconstruction](challenge.py) uses power sums and groups repeated coordinate indices by set partitions. It shares only the list of nodes with [the original calculation](check.py). It tests all projected moments and the exact normalization in 74 cases and rejects a deliberately incorrect tilt that still has total mass one.

## False variants and limits, January 1, 2027

We changed two endpoint dimensions, one obstruction coefficient and an interpolation node. A separate change uses the wrong radial power in projection while preserving total mass. Positivity, the sign of the obstructing moment and the higher projected moments detect the errors. These finite checks do not establish the projection theorem for arbitrary dimensions.

From the repository root, run `python3 scripts/mutations.py corner` to test the [deliberate changes](mutations.json) on disposable copies.
