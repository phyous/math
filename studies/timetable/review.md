# Internal review · 30 December 2026

**Decision** · Candidate answer to the XP question in [Lindner and Reisch, §4.2.2](https://doi.org/10.1007/s10951-021-00719-1). The vertex-cover and tree-depth upper bounds are unconditional. The matching exponent barriers require the stated sparse exponential-time hypothesis. We do not claim priority over work beyond this search.

**Prior art** · The W[1]-hardness and modular gap-list construction in [1] are established. The spanning-tree structure of timetable vertices is explicit in [Bortoletto et al.](https://doi.org/10.1007/s00454-024-00686-2). Our use of signed paths, the per-depth length charge and the grouped reduction are the proposed steps. Reviewed related 2025 work on multiperiodic schedules, split closure and column generation. Checked titles of citing works indexed by OpenAlex, and zbMATH title searches for periodic timetabling and event scheduling. Not all theses or recent preprints were available.

**Attacks** · Anchoring timetable representatives in a box could introduce irrelevant tight constraints. The proof anchors one real potential per component and allows all other real lifts. Different boundary assignments might otherwise have incompatible extensions. Using one global optimal tight tree gives a shared witness, and every accepted table join defines a feasible phase assignment. A naive common path length bound would lose a factor of depth. Each link is instead charged to its child in the induced chain tree. Independent sets outside a cover can have high degree and parallel activity bounds, both of which are retained.

**Controls** · Both solvers match exhaustive enumeration on 480 instances. The lower-bound list test covers all nonempty subsets through period eight and 119 packed examples. The theoretical reduction removes parallel edges by subdivision, adding only one depth. The implementation tests the equivalent parallel-interval form. Lean proves the local gap, list and length claims.


## Additional check before inclusion

We checked the depth charge when paths overlap and the fixed-wrap linear program without representative box constraints. The separate crosscheck.py compares the two solvers against a finer half-step grid on 95 cases with rational weights, longer wrap ranges and cross-links. All agreed. The lower bounds are conditional.


## Second review, 31 December 2026

Two AI-assisted reviews read the paper again. Both rebuilt the vertex-cover algorithm from the prose and matched exact solvers at periods far beyond enumeration, one of them on 378 instances against a constraint solver at periods up to 2^31-1. Both reported the same gap: the tree-depth dynamic program was only sketched, and had been checked only by reimplementation. One review implemented the chain tables separately, including a version with unequal event periods, and agreed with a second solver that eliminates phases by the generalized Chinese remainder theorem and uses no decomposition at all, on 2,477 instances, 1,578 of them with more than one period and 769 with a period above 2^128. That review also sharpened the depth charge from $2^{d-j}+1$ edges to $2^{d-j}$ and gave an instance that attains it with 256 edges.

What changed here. The depth charge is now stated as $2^{d-j}$ edges, with the counting argument and the attaining example, and with a note that the replay and the Lean file enumerate with the weaker budget $2^{d-j}+1$, which is still an upper bound and so loses no witness. The chain tables are now written as a recurrence with a correctness argument in both directions. The step both reviews missed, that each candidate list contains the restriction of one common optimal witness, is now proved from the link tree and the depth charge. A last check found that a first version of this text gave the table entries a meaning they do not always have, since an entry away from the witness can exceed its best completion. The entries are now defined by the recurrence alone. With the sharp budget $2^{d-j}$ the tables matched full enumeration on 315 small random instances, one of them infeasible.

Still open. The new tree-depth argument has not been read by an independent person. The lower bounds stay conditional on the sparse exponential-time hypothesis. There is still no demonstrated speedup on a real railway network, as the paper says. A separate scope check, which is not part of this paper, found that the algorithms extend to any two event periods and that feasibility is already NP-complete when event periods are unrestricted and only two events are central.
