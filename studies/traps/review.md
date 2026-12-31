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

## Second review, 31 December 2026

Two AI-assisted reviews checked the paper again. They expanded the energy identity and the equality chain by hand and reproduced every table entry from the definition of the process over all 35,960 layouts. They found no error.

**What it found** · The main step is a known method that the paper did not name. Bounding an energy by a polynomial that interpolates the potential, for a whole class of potentials at once, is the linear programming and interpolation method of [Cohn and Kumar](https://arxiv.org/abs/math/0607446), used for codes by [Cohn and Zhao](https://arxiv.org/abs/1212.1913). At ordinary steps the mean-time bound then takes only a few lines. The density of one detector per $2d$ sites was chosen because the bound is attained there.

**What changed** · The abstract, the proof section, the related work and the public summary now credit the method and say why this density was chosen. We claim as new its use for detection times, the equality conditions across powers, restart rates and response budgets, and the comparison at every deadline for ordinary steps. No theorem or table changed.

**Still open** · The best layouts at other densities. The all-deadlines comparison is proved here only for the ordinary walk. An earlier result in terms of weighted energies or discrete capacity could still overlap.
