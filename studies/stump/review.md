# Internal adversarial review

The absolute and squared endpoints are published results in [Dasgupta et al.](https://arxiv.org/abs/2002.12538) and [Esfandiari et al.](https://arxiv.org/abs/2107.00774). We adapt their tied-coordinate example and random cut. [Gupta et al.](https://arxiv.org/abs/2304.09743) also discuss broader powered losses. We target exact two-center prices for all powers, the transition above two, and the growth in the power. Existing work under another loss convention could narrow that novelty.

A lower bound with fixed, externally supplied centers could fail after refitting. We use heavy anchor points to force the limiting centers and check a finite five-coordinate example, including all possible cuts and a quantitative bound on refitting. The resulting fourth-power loss exceeds 13.47999, ruling out extrapolation of the factor $1+2^{p-1}$ beyond two.

Every accepted cell of the upper certificate uses an integer polynomial test. The code uses monotonicity rather than interpolation between tested points. Lean proves the quartic residual and rational tangency test. The continuous optimization and limiting example are separate written proofs. The theorem concerns a supremum over dimensions and allows weights.


## Additional check before inclusion

We checked both ends of the threshold interval, the direction of the inequality when clamping a feature to one, and the heavy-anchor limit needed when centers can be refitted. The cost uses sums of coordinate powers without a final root. Taking that root or restricting the input dimension changes what the ratios mean.


## Second review, 31 December 2026

Two AI-assisted reviews confirmed the fourth-power constant by routes that share no machinery with the paper. One ran an independent optimizer and got 13.48025159. The other certified it with a single affine lower bound for $B$ on the whole interval plus Bernstein-basis subdivision over 4,215 intervals, with a rational witness 13.4802515860036, avoiding the quartic tangency code entirely. The two values agree to nine digits and lie inside the paper's certified interval from 13.4802 to 13.4803. Both reviews called the result correct but narrow. One noted that the lower construction needs very heavy anchor points. The second review found the missing reference.

What changed here. Gamlath, Jia, Polak and Svensson, 30 June 2021, are now cited in the precedents section as the nearest prior work for general powers. They use the same cost, a sum of coordinate $p$th powers with no outer root, and prove $O(k^{p-1}\log^2 k)$ and $\Omega(k^{p-1})$ for $k$ clusters and every $p\ge1$. At two clusters these bounds leave the constant undetermined. The abstract now states the cost convention, and so does the public summary. The summary also says that the factor of three for squared error was proved earlier, by Esfandiari, Mirrokni and Narayanan.

Still open. Two clusters is the case where the random-coordinate argument of Esfandiari, Mirrokni and Narayanan needs no machinery that depends on the number of clusters, so the step from their argument to the sharp constant is the contribution, and for powers above two that constant is an opaque number. Nothing here says what happens for three or more clusters, or under a cost with the outer root taken.
