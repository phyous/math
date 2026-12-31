## Adversarial review

We checked the general-demand model against Heßler and Irnich, Lüke et al., and Dunn. We compared the publisher abstracts for Irnich and Lüke's multiblock branch-and-cut method and the related traveling purchaser papers by Ravi and Salman and by Xiao et al. The claim concerns a bit-polynomial approximation with arbitrary binary stock and exact fulfillment, for fixed width and number of product types. A result for general multiple-quota tours or a general bounded-width covering theorem might preempt priority. We make no priority claim.

The most dangerous relaxation counts the same shelf twice or grafts an extra component with nowhere to attach. Each shelf has one charge node. A separator carries the full selected-vertex mask as well as parity and connections. Completing a positive alternative with the other base realizations proves both coverage and attachment. A further issue is that extreme points in the compact formulation need not visibly have sparse support. The proof decomposes first and then takes a basic solution on the explicit support.

An independent walk search on a ladder agreed for all 19 visited sets. All 662 extra-fragment tests succeeded after doubling. Adding fragments once failed in 42 cases. We also exhibit a large gap before partitioning and check the cardinality gadget by unrestricted subset search on 64 graphs. These tests do not execute a full-scale PTAS. Lean checks the final arithmetic. The connectivity and complexity proofs require ordinary mathematical review.


## Additional check before inclusion

We checked why separator labels keep the alternative walks attached, how the relaxation avoids counting a shelf twice and why the count of extra walks is at most the number of product types. In the two-product lower bound we checked the digit sizes, the no-carry condition and both ways of returning from stock depth. The argument is about worst-case complexity. No production speed comparison is claimed.


## Second review, 31 December 2026

Two AI-assisted reviews split on this study. Both accepted the hardness half, which was reproduced independently: the carry-free digit encoding was checked against brute-force clique detection on all 64 labeled four-vertex graphs, and both reviews computed the same aisle gap $(20r-1)(n+r)$. Both also reported that the general approximation scheme rests on two steps that nobody has verified. One review could neither verify nor test them. The other gave an argument for the recombination step, that every joint completion shares the depot so the union of the chosen realizations is connected, and that a vertex with positive expected coefficient is counted once, which rules out double counting. That is progress on the gap but not a proof, and no test in the replay reaches the general statement. Both reviews identified the single-product case as the exact bounded-treewidth orienteering of Ren and Salavatipour with cost bucketing.

What changed here. The abstract, the theorem and the relaxation section now mark the decomposition of the linear program and the recombination lemma as arguments rather than finished proofs, and state that the general scheme is conditional on them while the hardness half and the single-product case are not. Ren and Salavatipour are credited by name and date, in the abstract, in the comparison section and at the single-product step, with only the bucketing and the binary stock state claimed as ours.

Still open. Written proofs of both steps. Until they exist the headline should be read as a hardness result plus a conditional scheme. No production comparison is claimed and the separator enumeration may be expensive.


## Follow-up on the two missing steps

The manuscript now proves both steps. Lemma 1 works with transition masses, including the partial cost on each internal edge. The invariant is exact equality of all residual edge marginals and of node totals, even when the residual is less than one. Crucially a node has one parent. An arbitrary collection of pairwise consistent marginals on a cycle would not suffice.

For Lemma 2 we tried to disconnect an added fragment by keeping its edges far from a cut. Replace just that piece in the base. The accepting walk after substitution connects the fragment to the depot, and the augmented support contains its whole path. Counting by piece alone would still be wrong. Selection is charged at exactly one node for each shelf. A shelf selected with positive probability there occurs on the base or on at least one substitution. This also handles a selected boundary shelf with no incident edge in that piece.

Run `python3 decompose.py` for the independent reconstruction and shared-shelf tests. The finite tests and Lean lemmas have different scopes. The proofs in the paper still require external review.

A separate AI review tested all 531,441 multiplicity assignments on the complete bipartite graph with three hubs and three leaves, with a triangle added on the hubs. The labels and direct traversal test agreed on 18,424 accepting routes. In `joins.py` the doubled alternatives preserved the necessary support and parity in 231,012 single changes and 968,496 double changes. Adding just one copy failed 124,716 of the single tests. The labels must store the partition. Merging all active hubs without a connectivity test could accept a doubled hub edge together with a disconnected doubled spoke. This exercise concerns the combinatorial part of the proof.
