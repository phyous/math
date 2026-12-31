# Internal review · 30 December 2026

**Decision** · Candidate with an analytic finite bound, a separate limit theorem and exact numerical controls. External review is still needed.

**Comparison** · Lakhotia et al. [Tables V–VI and Section IX.B](https://arxiv.org/abs/2208.01695) report a link-failure trajectory selected for its median disconnection ratio. Their observation at 55% breakage motivates the question. The calculation here certifies an ensemble probability for independent failures, so it neither repeats that sampling rule nor proves a statement for exactly 55% of links chosen uniformly. [Isham et al.](https://arxiv.org/abs/2608.27253) study deterministic diameter via polarity quotients. Searches of arXiv and Crossref on random subgraph diameter, polarity, PolarFly and fault tolerance surfaced classical diameter literature and related deterministic constructions. They did not identify this finite bound or this limit for the stated host. The classical Bollobás article was identified by DOI metadata. Its full text was unavailable for comparison. No global priority claim follows.

**Checks and adversarial cases**

- Treating every backup route as independent would miss common first and last hops. The proof conditions on them and discards interiors intersecting the endpoint neighborhoods. The two discarded matchings may be dependent, so the Cauchy–Schwarz step is essential.
- Direct graph enumeration checked the entire 492,528-pair census at order 993. The script audited 12,512 sets of competing routes, and tested every pair in all 512 subgraphs at order seven. The probability sums matched a hypergeometric calculation in exact arithmetic. The Lean certificate independently checked a rounded, common-denominator upper bound for the 55% case.
- A trial with retention 0.35 showed the danger of using the asymptotic limit as a finite predictor. The formula suggested about 78% success, while all 150 seeded finite networks missed the target. This example stays in the paper. The finite guarantee uses no such substitution.
- If a uniform random router loses every link, matching the same per-link marginals still allows certain disconnection. Independent link survival is a substantive hypothesis. No shared outage, routing software or throughput result is claimed.

The strongest remaining risks are an overlooked dependence in the matching argument, omission of a class of overlapping paths in the asymptotic proof, or earlier work under a different name for the polarity graph.


## Additional check before inclusion

Checked that shared first and last links are exposed before treating the remaining routes as independent. For the separate limiting claim the marked-path argument gives an exponential bound at one extra hop, sufficient even after summing over all pairs. The example with one isolated router prevents a claim based on marginal failure rates alone.

## Reassessment · 31 December 2026

The finite reliability bound is for one layout under specified failure laws. The limiting threshold and Poisson count follow the template of Bollobás’s 1981 diameter theorem.

Charging rare low-degree events once and recovering disjoint routes improves the independent 45% retention bound from 93.30% to 97.30%. It is still conservative. A seeded simulation found 19,701 successes in 20,000 trials, and a separate implementation found about 98.47% over 3,000. Neither simulation proves a guarantee. The new fixed-quota comparison conditions only on exposed edges and uses nonpositive covariance for disjoint remaining blocks. A shared outage can defeat both laws.
