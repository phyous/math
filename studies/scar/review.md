## Adversarial review

Ren, Hallam, Ying and Papić [1] already give the target orbit, the algorithm and numerical convergence evidence. Their Fig. 2 uses a two-site repeating cell, and their energy control differs from our local idealization. We claim a rate for all independent site perturbations in a specified projection scheme. ArXiv, Crossref and GitHub searches on ScarFinder, arXiv:2504.12383, spin-one XY scars, projection and convergence led to work on low variance near a scar momentum [2], perturbations [3] and projective measurements [4]. Public research proposals on lifetimes and level spacings in PXP chains also address different observables. We found no matching all-time operator estimate. Related results in variational dynamics under different terminology remain a priority risk.

- A uniform change of the product-state parameter is invisible to the leakage operator. The real part changes the energy and the imaginary part shifts the phase. Keeping this mode would give exactly zero decay. We exclude precisely these two real directions.
- A bound using the norm of the full Hamiltonian grows with ring size. Even a size-independent error of order three per iteration would cost too much over the slowest mode's lifetime. The proof uses an overlap count on two-site defects, energy factors on both sides of the remainder and a summation by parts for the rotating terms.
- We checked the local formula against the full Hamiltonian at four phases, the projection derivative against alternating site maximization, and the half-time against full propagator matrix elements. For six sites at step 1/80 the operator norm crossed one half after 8,874 steps, compared with 8,872.28 from the leading formula. At a step eight times larger the maximum operator discrepancy exceeded 0.10.
- Lean verifies finite algebra only. Neither the numerical tests nor the theorem show convergence from an arbitrary start, convergence with finite numerical precision or physical stability against perturbing the Hamiltonian.

References are numbered as in the paper.


## Additional check before inclusion

We checked the Hamiltonian and the repeating two-site restriction in the ScarFinder reference. We recomputed the energy differential, overlapping-bond bound and telescoping estimate. The moving-frame calculation keeps the terms coupling different magnetization sectors. The half-time law is for a transverse infinitesimal perturbation of a search algorithm with exact evolution and projection.
