# Internal adversarial review

The absolute and squared endpoints are published results in [Dasgupta et al.](https://arxiv.org/abs/2002.12538) and [Esfandiari et al.](https://arxiv.org/abs/2107.00774). We adapt their tied-coordinate example and random cut. [Gupta et al.](https://arxiv.org/abs/2304.09743) also discuss broader powered losses. We target exact two-center prices for all powers, the transition above two, and the growth in the power. Existing work under another loss convention could narrow that novelty.

A lower bound with fixed, externally supplied centers could fail after refitting. We use heavy anchor points to force the limiting centers and check a finite five-coordinate example, including all possible cuts and a quantitative bound on refitting. The resulting fourth-power loss exceeds 13.47999, ruling out extrapolation of the factor $1+2^{p-1}$ beyond two.

Every accepted cell of the upper certificate uses an integer polynomial test. The code uses monotonicity rather than interpolation between tested points. Lean proves the quartic residual and rational tangency test. The continuous optimization and limiting example are separate written proofs. The theorem concerns a supremum over dimensions and allows weights.


## Additional check before inclusion

We checked both ends of the threshold interval, the direction of the inequality when clamping a feature to one, and the heavy-anchor limit needed when centers can be refitted. The cost uses sums of coordinate powers without a final root. Taking that root or restricting the input dimension changes what the ratios mean.
