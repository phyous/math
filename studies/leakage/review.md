# Internal review · 30 December 2026

**Decision** · Candidate sharp information bound. The greedy allocation step is standard fractional knapsack. The distinguishing contribution is a single physical statistic, a matching worst-case extra-energy law for arbitrary forecast messages, and the transition at equal standing losses.

**Prior work** · [Evans et al.](https://arxiv.org/abs/1807.09044) have a forecast-free result for integrators. [Their 2022 paper](https://arxiv.org/abs/2110.08549) models round-trip losses on recharge. [Zachary](https://arxiv.org/abs/2112.00102) discusses scheduling without a running forecast, while the model preceding Eq. 1 sets time-dependent leakage aside. [Öztürk et al.](https://arxiv.org/abs/2311.01614) explicitly use self-discharge in a broader aggregation problem. We also screened aggregation and disaggregation studies, including [Angeli et al.](https://arxiv.org/abs/2111.02395) on charging fleets. Equivalent advice bounds under other terminology remain possible.

**Challenges** · The comparison must keep power limits and both loss rates fixed, vary only the second initial energy, and let the horizon grow. With a finite horizon our finite lower and upper bounds can differ. The continuation family is feasible for every parameter and forces the initial split exactly in the zero-backup case. Each extra bit is an additional factor of two in the number of advance messages. No streaming advice is allowed. The negative construction fails at equal retention as expected.

**Replay** · Exact rational LP vertex tests cover 16,502 cases, including 3,072 feasible cases and points just below their energy thresholds. Tests include all four message budgets on every feasible case, 726 forced-action comparisons, and a finite 17-branch obstruction. Lean proves the allocation rule's quantitative exchange bound and the two-branch separation inequality. No measured site data or independent external review.


## Additional check before inclusion

Checked time-zero units in the two storage budgets. After compulsory discharge, each discretionary unit saves less of the slow store with time, which is exactly the exchange rule required. The counterexamples need arbitrarily long horizons for the sharp limit. The different result at equal leakage and the unbounded first-store capacity in some examples are important restrictions.

## Reassessment · 31 December 2026

The revised argument treats arbitrary fleets. It constructs an order in which every pair of stores changes priority once, then converts a plan into a message of bounded length for any horizon. Without extra energy in the slowest store, the uniform bounds still differ for three or more stores.

The first two-store proof ordered two inactive mixed expressions incorrectly. For remaining energies 30 and 20, powers 10 and 1 and scaled length 1 the claimed ordering reverses, although the total power cap already controls the answer. The revised proof evaluates the three active intervals. The correct-forecast assumption and shrinking peaks in the hard family are essential. The noisy-encoder and finite-grid tests use different comparison classes, spelled out separately.

The priority check covers the integrator papers, heterogeneous flexibility, energy disaggregation, self-discharge and advice for storage scheduling. The two-store result appeared in an earlier version of this study. The fleet theorem and its proof are additions. The closest scheduling model [Zachary](https://arxiv.org/abs/2112.00102) sets time-dependent leakage aside. Priority beyond the sources examined remains uncertain. Finite replays use exact rational arithmetic and include profiles landing at coincident swaps and at slot boundaries.

## Two further adversarial checks

Both reviews checked the sign of the price ordering when rates tie, the finite-horizon limit, jumps across multiple demotions, the late correction for store zero and the lower bound at a sole partial store. One searched for witnesses directly using linear elimination, including coincident reversals. Another replayed the rule for marked and unmarked slots with rational prices. The forecast length estimate survives both checks.

Two routes gave the sharper leading constant with an energy reserve for every store. The proof here uses the simpler one. It assigns the entire slot to the price-order method whenever any two budget envelopes are comparable. Rounding each partial entry independently could require one number too many and could violate a binding power limit. Rounding tails and assigning the final residual resolves both. The sum over possible times must include the integer zero, giving a separate term for the number of marked slots. The budget for additional comparison information is available only when the marked links do not form a spanning tree. The argument remains uniform in the horizon but loses uniformity in the rates.

The later search included finite-preview storage, conversion losses, flexibility aggregation, online covering and packing, advice for allocation problems, and heterogeneous storage with self-discharge. No equivalent sharp bit count was located. The paper distinguishes conversion losses from standing loss and discharge-only control from the representation of rechargeable fleets.
