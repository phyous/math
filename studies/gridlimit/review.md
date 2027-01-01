## Review of the finite grid obstruction

Checked January 1, 2027. The problem here is the finite statement in the [verifier](https://github.com/bigospeedrun/verifier/blob/main/challenges/other-unit-distance-grid/Statement.lean). A separate solver received that statement and the public proofs, then froze its argument before seeing this manuscript. It independently obtained the edge criterion, both minima, the common-line comparison and the rank increase on any subset. The further review covered the minimizer formula and the erasure theorem.

### Where the claim differs from earlier work

* [Rohan Arun](https://github.com/rohanarun/unit-distance-grid-refinement/blob/c7005415a88d4195d41fa4c7ec14665364de225f/proof.tex) already gives the $6$ by $5$ construction, the parameter count and nonconstant scalar motions on two near misses. [Max Petersen](https://github.com/bigospeedrun/verifier/issues/257) proves the upper bound in Lean. Our contribution includes the smaller-grid field models and the extension to arbitrary pairs. The argument would be redundant if one of those earlier proofs had shown every individual edge can vary over the cycle field. We found no such result there.
* The joint matrix and the square-class argument have precedents. We read OpenAI's separate odd valuations and the [pseudorange paper, Theorem 1 and p. 9](https://arxiv.org/abs/2401.05025). The latter explicitly describes the same union of a distance and a graphic matroid for additive clock measurements. The question here is relative algebraic dependence with different radicals and a choice of constant field. The extra incidence rows enforce which labels may vary.
* We searched arXiv under unit distances, private valuations, grids, pseudorange and conic rigidity, coordinated frameworks, matroid union and sparsity. We also checked Crossref, DataCite, GitHub, the competition entries and recent AI research indexes. [Bolker and Roth](https://doi.org/10.2140/pjm.1980.90.27) and Laman are classical inputs to rigidity arguments. The sparse block technique is also classical. We found no prior determination of the cycle-field ranks or an impossibility proof below 30 under these quantifiers. The search is incomplete.

### Attempts to falsify the result

A first objection was that a positive dimension count allows some labels to stay algebraic. We required a separate derivation test for **each** edge. Equation (4) supplies it even when the total relative transcendence degree is one. The model takes the cycle field only after choosing the roots. It would not answer a different question with a predetermined $k$ or a height realization.

We checked the full locus list. The right equation may be reducible when the left side is the plane. Only the first coordinate and distinct centers enter the divisor proof. A horizontal left line against a plane is allowed, and the off-locus argument still works. The common unit hyperbola is excluded precisely where the discriminant in §2 vanishes. A square relation over the coordinate field would persist over the enlarged field used to isolate one row. No independence over the cycle field was inserted into this step.

A first citation for matroid partition covered repeated copies of one matroid. The revised argument proves the required version for distinct summands with dummy vectors and quotient spaces. We checked that two choices of original rows in the determinant expansion cannot use the same monomial once all added rows are forced into the incidence part.

We tested the flexible case separately. The maximal Laman-tight blocks can share vertices. The proof bounds the **sum** of their orders and only uses disjointness of their edges. For erasures the merged size need not be the actual number of vertices in the union. The capacity inequality applies to the numerical size, and equality in the final edge count forces a single block.

### Replay

The initial small-prime loss in §7 was on a $5$ by $6$ shape with two disjoint missing pairs. The explicit tree partitions for this shape check all edge increments by a different method. At the final prime the log-differential checks and the combinatorial tests agree. The first negative-control run detected ten of twelve changes at their specified guards. Changing a chord sign escaped the rank checks. We added a test that every cycle must annihilate a pure vertex gradient. Removing differential normalization initially tripped a different guard and now fails a local recovery identity. The revised suite detects twelve of twelve including eight changes to coverage, ranks or thresholds. These are checks of particular consequences and implementations.

The 13 Lean statements cover parts of the counts and the capacity summation. They give no formal proof about fields, matrices of differentials or Laman's theorem. The complete-grid minimum matches a verified score. No new competition entry or asymptotic unit-distance improvement is claimed.
