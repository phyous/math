## Assessment

This is an exact finite identity and a separate, falsifiable continuum prediction. Equation (3) is an explicit additional hypothesis. If reflection above the lowest state differs from alternating signs by level, the continuum numbers, exponents and wide-strip normal law would need revision. The finite diagram formula is independent of this assumption.

### Closest literature

The observable and prior measurements belong to [Pruessner and Moloney](https://arxiv.org/abs/cond-mat/0310361), §3.7. We checked the literature on Möbius percolation, winding distributions, Potts strip transfers, annulus and crosscap partition functions and papers citing this study. [Chang and Shrock](https://arxiv.org/abs/cond-mat/0404524) already provide the reflected Potts trace, and [Morin-Duchesne et al.](https://arxiv.org/abs/1701.08167) give the untwisted percolation characters. A [recent preprint on the torus](https://doi.org/10.5281/zenodo.25576209) also reports a cluster-count law on a different surface. No equivalent was located for the full distribution of one- and two-turn clusters on this band. The extension of known trace methods to an independent winding marker is a possible priority risk. We make no claim to a first proof of reflection parity or universal scaling.

### Adversarial tests

* We first looked at a pilot on a square and a strip of aspect one half. Its output only reported whether winding occurred. We specified the sector prediction before fresh tests at ratios 1, 2, 4 and 8, including separate winding counts. The full set of 400,000 new samples uses fixed seeds in sample.cpp. The first two rows of sample.csv also use this implementation for exhaustive counts. Run `python3 check.py --sample` to regenerate and compare all rows.
* On the small graphs the diagram result matches traversal of every edge subset. Omitting the seam reversal on the three-by-three graph changes the distribution. Even the finite square of width four has winding probability 0.363746, which is close to the cylinder *limit* by chance. One small width would be a misleading test. Large-sample comparisons include finite-width shifts and ordinary sampling error.
* The checker compares the two analytic representations at 320 points. This validates normalization and signs within numerical resolution. It cannot confirm the scaling hypothesis, because both representations assume it. Rare high-winding cells have little statistical power. We inspect cells of expected count at least ten and flag discrepancies above four binomial standard errors plus 2/W as a conservative diagnostic. The term 2/W has no status as a proved error bound.
* The five effective decay rates in the original paper must be compared using their finite aspect ranges. Over those ranges the formula predicts shifts in both directions. Its prediction at two windings is about 5.834 over the range and 6.283 in the limiting regime. The contrast is useful even without claiming to reconstruct the original regression exactly.


## Additional check before inclusion

Checked that one trip and two trips use the winding convention of the comparison paper. The reflecting endpoint requires a stay at zero. The first two terms produce the stated recurrence and the parity asymptotic uses the next Gaussian term because the first coefficient vanishes. The continuum percentages remain predictions until the reflection rule is justified.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper again. Both accept the finite formula as proved and found no earlier formula for this distribution. Pruessner and Moloney measured it and wrote that the Möbius strip still awaited analytical treatment. The percentages are a different matter. They depend on the reflection rule in (3), and the public summary only said so in its last line.

What changed. The abstract and the public finding now state that condition next to the number. We added a direct test of the rule. The commuting transfer and reversal matrices were diagonalized at widths six through eleven, in the sectors with zero, two, four and six defects. The lowest levels carry the assumed signs and multiplicities, up to level six with no defects. The calculation is described in the paper and is not part of check.py.

Still open. A proof of the reflection rule at every level. Without it the limiting percentages, the exponents and the central limit law remain conditional.
