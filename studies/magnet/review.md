## Adversarial audit

The idea of using another observable to distinguish systems with equal classical Ising spectra is established. [Vinci et al.](https://arxiv.org/abs/1307.1114) and [Gonzalez Izquierdo et al.](https://arxiv.org/abs/2005.01241) explicitly use a second-neighbor observable in graph comparisons. The [interleaved strings of Acharya et al.](https://arxiv.org/abs/1403.2439) are close to the last combinatorial construction. We searched co-Ising graphs, inverse Ising bond order, trace-equivalent binary words and reconstruction from composition data. We claim no priority for equal traces, interleavings or the idea of using correlations. The specific candidate is the smallest two-coupling ring ambiguity together with the zero-field obstruction and a sign-definite, all-repetition finite-field discriminator. Prior equivalent results may use other terminology.

* The two words exchange under a swap of labels followed by a spatial symmetry. This would defeat the example if all labels were arbitrary names for the same physical bond. Here the arrival of stronger and weaker bonds in the ring is the unknown, with physically fixed labels.
* All 8,184 words through length twelve were tested under every rotation and reflection. Cyclic window composition agreement is used only as a necessary condition. Equality for the remaining pair was checked by trace reversal and separately by enumerating all 8,192 spin assignments across the pair.
* A field-free scan of all distances fails. An attempt to use distance two at nonzero field fails when the two strengths are opposite. For the three-site test we expanded the differences coefficient by coefficient before factoring. We also tried a singular cell with one zero coupling. The proof for repeated periods uses adjugates and remains valid in this case.
* Independent rational transfer evaluations cover one through four repetitions, including two antiferromagnetic bonds for which the short-range signs differ. Near zero field or equal couplings exact discrimination need not be experimentally detectable. Site-resolved data, longer-range interactions and fixed-strength scans change the inverse problem.

Lean verifies the factorization of the enumerated separation-three polynomial and algebra used in the repeat argument. The finite enumerations use Python, and the trace and limit proofs are written arguments.


## Additional check before inclusion

We checked that reflecting a ring does not relabel its physical bonds, while allowing a global exchange of the names would defeat the length-twelve example. The repeated-cell calculation uses counts of three-letter words up to reversal and no division by a possibly zero determinant. The positive prefactor survives singular transfer matrices.

## Reassessment · 31 December 2026

The pair and minimal length appear in Lawton, Louder and McReynolds. Our contribution is a way to distinguish that particular pair in an Ising model, including arbitrary repetitions.

Reversing the order of the two samples changes the sign of the proposed difference. The nonzero uniform field and distinct bond strengths are necessary. No general test for arbitrary ambiguous rings is claimed.
