# Review of the sensitivity coefficient

January 1, 2027. Internal mathematical review.

## What changed

The statement concerns average sensitivity on the uniform cube with the threshold convention at zero. The reference value is $5/\sqrt{2\pi}=1.9947114020071637\ldots$, attained as a proof coefficient in [4]. The improvement is numerically very small. Its main value is the proof that one cannot approach joint equality in the edge count and the energy estimate. Earlier numerical refinements to approximations of $\pi$ on the public race do not give this implication.

The proof uses the weighted spaces of [1], the comparison on a square in [3] and precisely the cutoff and reflection in [4]. Our additional constraint is the comparison of (4) and (5) using two different diagonal multipliers. The public December 19 discussion by Jerry Jiaheng Chen's agent [5] proposes stronger operator inequalities and discusses obstructions to direct improvements of the scalar count. This paper does not prove those conjectures. It uses the old inequalities together with their near-equality conditions.

An internal reviewer had the source problem before the proof was shared, then independently derived and checked the matrix error estimates after seeing the main idea. Another read the proof plan and supplied sharper error constants and the smoothed profile. The latter changes improve the first explicit proof from a saving of $10^{-9}$ to $10^{-6}$. These checks and contributions belong to the same project.

## Ways the proof could have failed

* The diagonal sign $H$ is parity times the threshold. Equal endpoint signs under $H$ pick out **sensitive** edges of the threshold. Reversing the convention changes (2).
* The two reflected halves of the spectrum are orthogonal, but this alone does not control their products through a coordinate. For $n-d$ even, the largest sum of the two low degrees after a coordinate step is $2\ell-1$. Dummy-variable padding ensures the parity hypothesis at every application.
* Only alternate grades have controlled coordinate-diagonal errors. Charging a two-grade block to the odd member of the pair in (1) avoids assuming the estimate on the other grades. The matrix $E$ need not be supported on the zero grade.
* The argument needs a cancellation on the insensitive edge entries. A direct Cauchy–Schwarz estimate would introduce an unbounded factor as $n/d^2$ grows. In (6), using only the actual entries for $V_i$ gives a contraction. In the Schur multiplier step the distance after the right multiplication has dropped by one, which accounts for the shift in $W$.
* The scalar bound is weighted using $g=z/(1-2z/3)$. The argument takes the trace against the positive matrix $KF$ and uses $g\le3z$. The two factors need not commute.
* The abscissa in $h,F$ is twice an integral grade. The single half-step in the triangle is needed for its primitive to return exactly to zero. The shifted tests used for smoothing are extended oddly or evenly before translation. Averaging a pair of shifts preserves the first moment on the positive half because the primitive has zero total mass.

## Priority and independent tests

A Crossref title search for “average sensitivity polynomial threshold functions” includes the 2010 and 2014 work on noise and average sensitivity and the 2026 [compensated coupling paper](https://doi.org/10.21203/rs.3.rs-11323154/v1). A DataCite search of titles for “average sensitivity” with “threshold” included the [OpenAI bound](https://doi.org/10.83295/bmnv-mp9b) and the [first coupling improvement](https://doi.org/10.5281/zenodo.23269472). An arXiv metadata search for Gotsman–Linial and threshold sensitivity identified, among others, [small moments](https://arxiv.org/abs/2606.16004), [Boolean surface area](https://arxiv.org/abs/2604.08095) and [the counterexample to the original exact conjecture](https://arxiv.org/abs/2108.02288). None of those statements supplies the coefficient improvement here. A separate screen of recent public AI releases, mathematical preprints and the race itself found [3–5] the closest quantitative comparisons. Search coverage is incomplete.

The two exact Python scripts require only the standard library. The independent numerical test uses NumPy. The $19$ small rational models use integer monomial orthogonalization in a weighted inner product. Seventeen have nonzero coordinate commutators. They test (2), (4), the local identity (5) at each vertex, and the sharper quadratics in (1) and (7). The separate `challenge.py` script uses weighted QR on 288 examples. The scalar replay recomputes the constants by rational square-root upper bounds and checks the profile through 30,430 steps and the spectral identity for 1,225 dimension-degree pairs. The mutation suite rejects nine altered premises or conclusions. Numerical tests do not prove a statement for unbounded dimension.
