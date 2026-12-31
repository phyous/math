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

## A distribution test beyond the first winding

The finite identity is unconditional. The proposed limiting expression, viewed as a separate analytic function, also has an unconditional factorization. The proof uses signs at points where exactly one product vanishes, and a uniform summable tail to exclude extra zeros. It gives a necessary prediction of the proposed convergence. Nonreal zeros of the finite generating polynomials have to leave every bounded disk at fixed aspect. Three-by-three shows why one cannot impose independent Bernoulli summands on the finite mesh.

The interval calculation in `law.py` checks the roots against the original series with bounded tails. It reuses the stored simulations for a diagnostic across 64 cells. The exact link counts from `zeros.cpp` together with `zeros.py` test 36 rectangles up to width eight. The first nonreal pair in square grids moves outward in the tested range. These small sizes cannot establish a limiting law.

The reflection signs are a separate check. We recomputed the leading groups using `reflection.py` and a fixed starting vector before comparing them. The width-eleven table includes eight positive signs in one sector. Truncating either sign to just seven eigenvalues can change its last entry. Hypothesis (3) concerns signed traces in the limit. The assignment of every individual sign also uses the spectral interpretation. The likelihood checks, finite factorization failures and leading signs leave that identification conditional.

## Alternate derivation of positivity at −1

Starting directly at the bilateral numerator of (4), $a_j(-1)$ repeats $1,-2,1$ in order $j=0,1,2$. Write $t=-\log(u)/8$ and $D(t)=\sum_{n\ {\rm odd}}\exp(-tn^2)$, where the sum is over signed integers. Completing the square gives
$$
\sum_{j\in\mathbb Z}a_j(-1)u^{2j^2-j}=
\frac{u^{-1/8}}2\left[D(t)-3D(9t)\right].
$$
Indeed $4j-1$ covers one of the two sign representatives of each odd magnitude, and divisibility by 3 selects precisely $j=1\bmod3$. Poisson summation on the odd lattice gives
$$
\sqrt t D(t)=\frac{\sqrt\pi}2\prod_{n\ge1}(1-z^{2n})(1-z^{2n-1})^2,
\qquad z=e^{-\pi^2/(4t)} .
$$
Each positive factor decreases with $t$, hence $D(t)>3D(9t)$ at every positive $t$. This proves the strict sign separately from the shifted Gaussian representation used in the manuscript.

It also proves a slightly stronger finite-product fact. At $z=e^{2\pi i/3}$ the angle of $T_m(z)$ is the sum of successive differences of $g(y)=\arctan(\sqrt3/(2e^y-1))$ at consecutive odd multiples of $-\log u$. These positive differences sum to $A_m$ increasing to $A_\infty<g(0)=\pi/3$. The sign of $G_m(-1)$ is the sign of $\cos(\pi/3+A_m)$. The just-proved strict positivity in the limit forces $A_\infty<\pi/6$, hence every $G_m(-1)>0$. With the manuscript's other brackets, all finite-product roots also lie strictly below −1. This concerns the approximating products, which differ from the actual grids.

## Exact tests

The new check in `sturm.py` forms the integer-scaled Laurent product directly, divides by $1+z$ coefficient by coefficient, and converts palindromic pairs by the recurrence for $z^j+z^{-j}$. It uses an exact polynomial GCD and exact real-root counts on $(-\infty,-1)$ independently of the proposed interval signs. Every root was simple and below −1 in 42 combinations of $m=1,2,4,6,8,10,12$ and $u=1/10,2/5,4/5,9/10,99/100,9999/10000$. All coefficients were positive. Run `uv run --python 3.12 sturm.py` to reproduce this check. The test challenges the product theorem only.

An independent AI review also checked the cited untwisted spectrum and caught an important scope issue. Section 3.6 of the cited transfer study assumes scaling limits and section 3.9 uses conjectured selection rules. We now state the full fixed-sector trace hypothesis in the abstract. Verifying just a few of the reflection signs does not establish it.
