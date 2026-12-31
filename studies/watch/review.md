## Scope of the claim

A rank calculation on an unmeasured Hamiltonian would be insufficient on its own. Losses can change from pass to pass and the no-click state changes after a projection. The proof first excludes *norm-preserving* blocks using a product of amplitudes. Finite-dimensional compactness over all allowed loss patterns then forces contraction of actual no-click trajectories.

[Thiel et al.](https://arxiv.org/abs/1906.08112) explain dark states under repeated fixed monitoring. [Li et al.](https://doi.org/10.1109/TAC.2026.3698015) report exact minimum control-node counts on a torus in their abstract. We do not claim the static rank threshold as new. The full text of that paper was unavailable in this review. Searches included moving detectors, first-detection quantum walks, graph observability, torus-grid controllability and spectral degeneracies. The candidate contribution is the adversarial-loss theorem and shortest adjacent tours, particularly the all-budget even-size classification. A robust node-selection result in control theory could overlap some fixed-mask subcases. No external peer check is claimed.

* The initially plausible four-step ladder on a three-by-three torus fails on the additive eigenspace. The corrected minimum is five. On the four-by-four torus the odd redundancy exception follows from intersecting diagonal supports.
* The five-by-five nine-step route is certified by all 54 full-rank restrictions modulo 11. More generally, a zero modular minor would be inconclusive: on side 11 a small reduction prime loses rank, whereas a larger prime verifies the complex claim. Only nonzero minors are used as certificates.
* Sampling at half pi makes three energies indistinguishable. The resulting exact dark state is confirmed by propagating in real space. Matched tests with unit lag and with varying omissions show attenuation, consistent with the proof.
* The period is the route length. It does not bound the expected number of measurements on a useful scale. The formal file checks the odd-size algebra, and counting steps in the even strip and small obstructions. The finite masks and quantum propagation have separate scripts.


## Additional check before inclusion

We tested the distinction between changing skipped measurements and lost readouts. The proof for changing skips works because the product has a unique least-frequency term, and each finite admissible block therefore contracts. We checked the edge cases at side lengths three through nine, including the impossibility of an odd nine-step route on odd grids of size at least eleven.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper independently and an adjudication compared them. Both found the proofs complete. An exhaustive search found no shorter routes on small grids.

What changed in the paper:

- [Ruge Lin](https://github.com/GoGoKo699/Quantum-First-Detection-Cadence/blob/eb6571c7d9d23aceec3bbcd0931f648e38697a76/science/footprint.md) is credited for the count of $2n-2$ fixed sites on even grids, public since 3 December 2026. The first version did not cite it. The connected route, all odd grids and all results with skipped checks are not in that file.
- A new section gives a lower bound on the waiting time. An explicit energy state vanishes on eight of the ten visits of the shortest route on an odd grid. With Gao's bound for repeated projections this shows that on a 101 by 101 grid the route needs more than 39 million ticks on average from a random site, and more than 78 million when one particular check is skipped on every pass. We checked the state, the inequality and the numbers again before adding them.
- The abstract now says that ten steps describe one pass of a route that must be repeated.

Still open: upper bounds on the waiting time, routes whose length grows with the grid, more than one skipped check on odd grids, and independent expert review. The question was posed by us and concerns eventual detection only.
