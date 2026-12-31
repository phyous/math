# Internal review · 30 December 2026

**Original scope** · The first version covered the unit-demand reduction. The new results on approximation, line limits and the two-load boundary are discussed below.

**Initial comparison, superseded below** · [Wallisch et al., Section 5](https://arxiv.org/abs/2607.07600) identify feedback edge number as a structural direction. [Khodabakhsh et al.](https://arxiv.org/abs/1711.03517) already established uniform-data hardness. [Ito et al.](https://arxiv.org/abs/2412.14583) discuss Chiba’s earlier treewidth-two reduction with nonuniform loads. The proposed contribution is a parameter-linear reduction at **unit** loads and resistances under the stronger restriction on the number of extra edges. The earlier treewidth result, as described by Ito et al., does not give this. Targeted arXiv and Crossref searches on DNR, electrical flows over spanning trees, parameterized complexity, feedback edge number and treewidth did not identify an equivalent proof. The Japanese thesis was not consulted directly. Priority remains open.

**Potential objections and tests**

- An omitted source spoke could otherwise rebalance hub loads. Signed currents across every layer show a penalty larger than the entire internal cost allowance. Enumerations of 1,539 and 2,184 spanning trees on the small graphs include all missing-spoke cases.
- A path may give all its load to one end. Those two choices cannot be deleted by fiat. The distinct tags and a guard larger than the sum of all raw choices exclude both options in any balanced solution. All 4,096 relation systems on a binary triangle were checked without suppressing end choices.
- A single linear sum can let two unequal labels imitate two equal labels. The counterexample 0 and 2 averaging to 1 is included. The second moment and positive weights exclude that failure. The finite-list Lean proof checks this implication, the tag equation and the layer identity.
- The construction expands all weights into unit vertices. Every expansion is polynomial in the explicitly listed class and relation data, although enormous in practice. The full three-class census tests the balance interface, not the expanded networks. A literal two-class graph verifies an accepted tree with all 1,136 nonroot demands equal to one.

The result concerns exact optimization for the abstract model. The original review made no ETH-based time claim. The approximation lower bound is part of the later revision. The model gives no physical switching advice.


## Additional check before inclusion

Checked the setback caused by a broken supply branch. At every layer a disconnected prefix supplies only its remaining internal vertices, while the suffix has nonpositive outward flow. The imbalance therefore persists for the full branch length. The tag and digit bounds exclude the two easy ways to produce spurious solutions. This is a worst-case hardness result. It leaves fixed-size grids and special layouts open.

## Reassessment of the unit result

The original classification alone is close to prior work. Blažej et al. (MFCS 2024, Theorem 17, Theorem 31 in arXiv:2404.18968) describe hard equitable connected partitions with one anchor per part. Signed terminal flows on long equal spokes can enforce their size conditions directly. The comparison in the paper also works when sizes differ by one. This is why we assign no separate impact to that observation. The direct construction has a second use. It counts solutions and keeps the number of excess edges linear in the number of pattern edges.

## New claims checked on 31 December 2026

We returned to the question in Wallisch et al., §5. The first positive result came from looking for an algorithm for the same loss where the reduction had seemed to rule one out. A connected network without leaves and with one common demand gives a run of integer splits on every broken chain. A capacity constraint cuts the run down to an interval. In contrast, an internal load just slightly larger can destroy the run. We challenged whether any two fixed sizes suffice for hardness. The two-path construction does this for every rational pair. The larger coprime integer must be used as the grid size. Taking the smaller one would fail for loads one and two.

Tests deliberately include cuts on the source spokes, nonuniform desired currents across different spokes, loops after suppression of degree-two vertices, zero loads, repeated prefixes and infeasible current limits. In the numerical approximation tests, some rounded solutions really are worse than optimal. Rounding must use both endpoints of each bin. With one arbitrarily chosen endpoint, the first-order term need not cancel. There is no current-limit guarantee for this scheme.

We checked Marx, Corollary 6.3 for the ETH consequence, and compared arXiv, Crossref, DataCite and recent public research-board leads using combinations of distribution network reconfiguration, loss-minimizing spanning tree, cyclomatic number, feedback edge number, parameterized complexity and arXiv:2607.07600. No matching result was identified for the approximation or two-load theorem. Separate work on equitable and edge-constrained partitions is credited in the paper. Searches are incomplete. We have not checked every regional thesis or code repository and make no priority claim.

## Independent challenge of the additions

A second derivation used two variables for currents on the long paths and solved for their values at each cut pair. It checked all combinations of which paths are opened, including the supply paths. For each first cut and pair of paths it suffices to check the available values nearest the minimum in the second variable, since loss is a convex quadratic. The six instances include nonconsecutive demands and the largest one represents 16,998,976,818 trees. Of 400 separate approximation tests, 236 produced a strict gap and all stayed within the allowed error. The review also checked that a zero flow can be chosen for each broken chain even with multiple zeros. An interval of line limits alone cannot create a hole in a run.

## Additional check of capacities

Another internal review traced the midpoint residues, the cancellation over the full spoke, the integer circulation and the approximation proof. It led to the uniform-limit test. All lines at the source are simultaneously saturated without bypasses. The balance argument requires every target to be a multiple of the load difference, achieved by scaling the original lists before the two-step construction. With extra direct edges the old first-edge argument no longer holds, so the cost gap charges any use of a direct edge. Ten tests with explicit spanning trees include feasible and infeasible cases, with and without those edges. An FPT approximation obstruction on promised feasible inputs uses growing resistance, and the general approximation result assumes no caps.
