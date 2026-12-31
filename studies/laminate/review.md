# Internal review · 30 December 2026

**Decision** · Candidate computational minimum and inventory for a restricted, physically motivated plate model. The 128-ply design is compared to ordinary 48-ply stacks only after specifying the extra stiffness-profile requirement.

**Closest work** · [York](https://doi.org/10.2514/6.2008-1940) treats classical fully isotropic laminates and discusses prior 48-ply four-angle examples preceding Table 1. [Garulli et al.](https://doi.org/10.1016/j.compstruct.2018.05.120), particularly §§2–3, develop group search and superposition for classical coupling and homogeneity. [Buhler et al.](https://arxiv.org/abs/1912.03491) study equal power sums for two classes. Searches on composite stacking, graded stiffness, Prouhet partitions and equal power sums could miss a four-way arithmetic classification. A 2026 SSRN title on equal sums of consecutive integers was indexed without accessible content in the metadata inspected. Priority remains unresolved.

**Challenges** · Angular averaging is sufficient for a full tensor, but necessity requires both generic harmonics. Nonzero extension-bending coupling is possible under asymmetric depth changes. Counting orientations alone misses the fourth moment. The 48-ply control fails for a quadratic multiplier. The winner fails at sixth moment, so the proposed robustness stops at cubic order. A prohibition on all right-angle jumps would rule out every shortest design here.

**Replay** · The C++17 inventory uses triangular numbers and their squares. A development cross-check directly enumerated odd squares and fourth powers and independently checked the residual fourth group. Both produced 29,505 unlabeled partitions at 128 plies and zero at all smaller admissible sizes. An independent Python calculation integrates the physical thickness intervals and tests all 24 angle assignments of the winner. Lean checks the witness, with enumeration and the engineering reduction outside its scope.


## Additional check before inclusion

We checked that the final group follows by subtraction, the opposite-angle objective is invariant up to three possible pairings, and the bit and moment bounds fit their types. A separate Gaussian quadrature over the whole stack and 97 in-plane directions in crosscheck.py confirmed the new stack’s angular invariance under an asymmetric cubic drift. The comparison stack lost both coupling and bending balance.

## Reassessment · 31 December 2026

Higher-order isotropy conditions already appear in Montemurro’s work. The result here is an exhaustive minimum within a restricted design class. Allowing 0.2% variation in the example metric makes 48 layers sufficient.

We reoptimized the thinner comparison instead of using only the first conventional control. A separate enumeration compares exact and near balance, including the case of no right-angle interfaces. Rational integration on the reported stacks checks the numbers. The 128-ply result concerns exactness for all cubic profiles. It gives no ranking of real parts and no mechanical strength test.
