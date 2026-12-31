# Internal review · 30 December 2026

**Decision** · Candidate theorem on the growth of an ideal thermal rectification ratio with the number of distinct polynomial laws. No record for physical materials is asserted.

**Prior art checked** · [Shih et al.](https://doi.org/10.1038/srep12677) derive the two-segment affine limit three and a nonlinear limit based on material extremes. [Sadat and Le Dez](https://arxiv.org/abs/1808.06593) treat a more restrictive bilayer. [Du et al.](https://doi.org/10.1088/1674-1056/acc78c) study multi-segment effects including geometric changes. [Yang et al.](https://doi.org/10.1103/PhysRevE.98.042131) consider nonlinear heterojunction temperature laws in their abstract, which uses another ratio convention. We focus on degree and catalog size, allow arbitrary repetitions, and do not infer a conflict with those results. Equivalent optimization bounds could exist in another materials literature.

**Attacks** · Splitting a material into more pieces must not count as extra laws. The argument groups all its disjoint intervals before applying the lower bound. Dividing each layer equation by its own material maximum does not change the ratio of the sums because the same scaled lengths appear in both directions. Odd degree needs separate handling because roots outside the active range can approach an endpoint. The middle-half argument removes that loophole. The affine and positive Bernstein subfamilies supply boundary cases. The four-layer permutation test checks ordering effects and reverse symmetry. Lean checks the full quadratic forward integral inequality on rational partitions and the reverse formula.

**Scope** · The construction depends on progressively smaller conductivity minima. At N = 4 the raw material contrast is 148, and a direct flux ratio a little over 21 does not violate a universal contrast ceiling. The result is a mathematical design criterion. No devices were built or tested.


## Additional check before inclusion

Checked that the length weights cancel only after each conductivity is normalized consistently in both directions. The proof groups repeated materials before using the integral lower bound. The interior-band argument for odd degrees removes one root outside the operating interval. The four-layer ratio needs material contrast of 148 and ideal contacts.

## Reassessment · 31 December 2026

The result is a sharp growth exponent for a growing library of polynomial laws. The linear ceiling of three follows from earlier bounds. Unbounded growth requires the conductivity contrast itself to increase without limit.

We checked the affine substitution in the bounds of Lv and the EDGE manuscript. EDGE also gives the optimum as a scalar root for a specified finite library. Here the question is how that optimum can grow across libraries of bounded polynomial degree. No assertion of material availability is made.
