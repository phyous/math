# Internal review · 30 December 2026

**Decision** · Candidate structural hardness result. The exact reduction should receive independent mathematical review.

**Novelty boundary** · [Wallisch et al., Section 5](https://arxiv.org/abs/2607.07600) identify feedback edge number as a structural direction. [Khodabakhsh et al.](https://arxiv.org/abs/1711.03517) already established uniform-data hardness. [Ito et al.](https://arxiv.org/abs/2412.14583) discuss Chiba’s earlier treewidth-two reduction with nonuniform loads. The proposed contribution is a parameter-linear reduction at **unit** loads and resistances under the stronger restriction on the number of extra edges. The earlier treewidth result, as described by Ito et al., does not give this. Targeted arXiv and Crossref searches on DNR, electrical flows over spanning trees, parameterized complexity, feedback edge number and treewidth did not identify an equivalent proof. The Japanese thesis was not consulted directly. Priority remains open.

**Potential objections and tests**

- An omitted source spoke could otherwise rebalance hub loads. Signed currents across every layer show a penalty larger than the entire internal cost allowance. Enumerations of 1,539 and 2,184 spanning trees on the small graphs include all missing-spoke cases.
- A path may give all its load to one end. Those two choices cannot be deleted by fiat. The distinct tags and a guard larger than the sum of all raw choices exclude both options in any balanced solution. All 4,096 relation systems on a binary triangle were checked without suppressing end choices.
- A single linear sum can let two unequal labels imitate two equal labels. The counterexample 0 and 2 averaging to 1 is included. The second moment and positive weights exclude that failure. The finite-list Lean proof checks this implication, the tag equation and the layer identity.
- The construction expands all weights into unit vertices. Every expansion is polynomial in the explicitly listed class and relation data, although enormous in practice. The full three-class census tests the balance interface, not the expanded networks. A literal two-class graph verifies an accepted tree with all 1,136 nonroot demands equal to one.

The result concerns exact optimization for the abstract model. No ETH-based time claim, physical switching advice or conclusion about a specific distribution network is made.


## Additional check before inclusion

Checked the setback caused by a broken supply branch. At every layer a disconnected prefix supplies only its remaining internal vertices, while the suffix has nonpositive outward flow. The imbalance therefore persists for the full branch length. The tag and digit bounds exclude the two easy ways to produce spurious solutions. This is a worst-case hardness result. It leaves fixed-size grids and special layouts open.
