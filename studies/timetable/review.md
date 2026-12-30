# Internal review · 30 December 2026

**Decision** · Candidate answer to the XP question in [Lindner and Reisch, §4.2.2](https://doi.org/10.1007/s10951-021-00719-1). The vertex-cover and tree-depth upper bounds are unconditional. The matching exponent barriers require the stated sparse exponential-time hypothesis. We do not claim priority over work beyond this search.

**Prior art** · The W[1]-hardness and modular gap-list construction in [1] are established. The spanning-tree structure of timetable vertices is explicit in [Bortoletto et al.](https://doi.org/10.1007/s00454-024-00686-2). Our use of signed paths, the per-depth length charge and the grouped reduction are the proposed steps. Reviewed related 2025 work on multiperiodic schedules, split closure and column generation. Checked titles of citing works indexed by OpenAlex, and zbMATH title searches for periodic timetabling and event scheduling. Not all theses or recent preprints were available.

**Attacks** · Anchoring timetable representatives in a box could introduce irrelevant tight constraints. The proof anchors one real potential per component and allows all other real lifts. Different boundary assignments might otherwise have incompatible extensions. Using one global optimal tight tree gives a shared witness, and every accepted table join defines a feasible phase assignment. A naive common path length bound would lose a factor of depth. Each link is instead charged to its child in the induced chain tree. Independent sets outside a cover can have high degree and parallel activity bounds, both of which are retained.

**Controls** · Both solvers match exhaustive enumeration on 480 instances. The lower-bound list test covers all nonempty subsets through period eight and 119 packed examples. The theoretical reduction removes parallel edges by subdivision, adding only one depth. The implementation tests the equivalent parallel-interval form. Lean proves the local gap, list and length claims.


## Additional check before inclusion

We checked the depth charge when paths overlap and the fixed-wrap linear program without representative box constraints. The separate crosscheck.py compares the two solvers against a finer half-step grid on 95 cases with rational weights, longer wrap ranges and cross-links. All agreed. The lower bounds are conditional.
