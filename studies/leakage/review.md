# Internal review · 30 December 2026

**Decision** · Candidate sharp information bound. The greedy allocation step is standard fractional knapsack. The distinguishing contribution is a single physical statistic, a matching worst-case extra-energy law for arbitrary forecast messages, and the transition at equal standing losses.

**Prior work** · [Evans et al.](https://arxiv.org/abs/1807.09044) have a forecast-free result for integrators. [Their 2022 paper](https://arxiv.org/abs/2110.08549) models round-trip losses on recharge. [Zachary](https://arxiv.org/abs/2112.00102) discusses scheduling without a running forecast, while the model preceding Eq. 1 sets time-dependent leakage aside. [Öztürk et al.](https://arxiv.org/abs/2311.01614) explicitly use self-discharge in a broader aggregation problem. We also screened aggregation and disaggregation studies, including [Angeli et al.](https://arxiv.org/abs/2111.02395) on charging fleets. Equivalent advice bounds under other terminology remain possible.

**Challenges** · The comparison must keep power limits and both loss rates fixed, vary only the second initial energy, and let the horizon grow. With a finite horizon our finite lower and upper bounds can differ. The continuation family is feasible for every parameter and forces the initial split exactly in the zero-backup case. Each extra bit is an additional factor of two in the number of advance messages. No streaming advice is allowed. The negative construction fails at equal retention as expected.

**Replay** · Exact rational LP vertex tests cover 16,502 cases, including 3,072 feasible cases and points just below their energy thresholds. Tests include all four message budgets on every feasible case, 726 forced-action comparisons, and a finite 17-branch obstruction. Lean proves the allocation rule's quantitative exchange bound and the two-branch separation inequality. No measured site data or independent external review.


## Additional check before inclusion

Checked time-zero units in the two storage budgets. After compulsory discharge, each discretionary unit saves less of the slow store with time, which is exactly the exchange rule required. The counterexamples need arbitrarily long horizons for the sharp limit. The different result at equal leakage and the unbounded first-store capacity in some examples are important restrictions.
