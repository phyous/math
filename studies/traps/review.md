## Why this survived the checks

The original idea was to rank target lattices under changing jump lengths. A tiny reversal between two handpicked lattices on its own would leave the global optimum open. We instead proved an all-placement theorem and found a different density where even the global winner must change.

[Mavroforakis et al.](https://arxiv.org/abs/1509.02533) optimize absorbing sites with restarts on general graphs. [Tzou](https://arxiv.org/abs/2504.12084v2) compares small targets for continuum fractional search, and [Michelitsch et al.](https://arxiv.org/abs/1707.05843) analyze the fractional dynamics. Efficient open domination and directed-edge entropy bounds are established methods. Our candidate contribution is the sharp resolvent bound, equality characterization across powers and rate budgets, and the ordinary all-deadlines comparison. Search terms included average trapping time, absorbing random-walk centrality, efficient open domination, fractional random walks and multiple-target placement. Earlier results phrased as weighted energy minimization or discrete capacity could still overlap.

* A spectral bound would fail if optimal source weights could be negative. They are normalized detector fluxes by the maximum principle, also at zero discount by compactness.
* The graph must allow the covering. A nonbipartite graph pays a strictly positive spectral penalty even when it has the right size. Shared neighbors and adjacent marks appear as explicit nonnegative terms.
* Even a discounted-time optimum does not automatically imply pointwise survival optimality. The stronger result uses separate integer degree and entropy arguments and applies only to the ordinary walk with hard absorption.
* Direct killed equations on all 395 symmetry classes on an eight-by-four torus agree with the theorem. Integer walk counts check 21 deadlines. The five-by-five reversal uses exact outward intervals over every layout class and a separate numerical equation solve. The shift in best time there is less than 1%, so it is primarily a counterexample to an unrestricted rule.

This is a model result with no experimental or outside peer validation. Lean checks the polynomial and degree identities described in the manuscript.


## Additional check before inclusion

Independently enumerated the four solutions on the even squares and their four opposite-color translations. Checked positivity of the energy weights and the need for a bipartite graph at equality. The all-deadline statement applies to the ordinary walk. The 5-by-5 counterexample prevents extending this design rule to every density.
