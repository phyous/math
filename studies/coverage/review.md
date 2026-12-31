## Adversarial review

A public repository search changed the scope. Ari and BarisLabs give the exact minimax formula for k at most 4n/15, with the same center replacement strategy. Stone's one-hop proof uses fractional budgets for a related asymptotic problem. We credit these directly. The new statements here are the exact formula at all budgets, its additional extremal family and a matching stability theorem. We also checked Yu, Blair et al., Case et al. and Das. A sharp coverage theorem stated in alternative partial-domination notation could affect novelty.

The sparse formula overestimates attainable coverage by nine at 100 vertices and 39 choices. The high-budget branch is also needed to handle odd orders. Every split preserves at least three vertices per block. Orienting the three-vertex path at its middle avoids a spurious zero-priced replacement. Unused slots cover at least one new vertex until all vertices are reached. The matching estimate uses a concrete matching inside these blocks and is valid if the original graph has additional edges.

All subsets of all unlabeled trees on 4 through 13 vertices passed the minimax and matching checks. On all 26,704 connected labeled graphs on six vertices the pointwise bounds passed independently. The atom-based construction also met its guarantee on 1,840 larger instances. No claim of independent human review or priority.


## Additional check before inclusion

We traced the exact range of the earlier result in the pinned BarisLabs proof. We checked the three-vertex root convention, truncation for each remainder modulo five, the integer step after an unaffordable replacement and the matching implication at equality. In particular odd orders need a distinct full-coverage branch.
