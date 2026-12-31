## Adversarial checks

[Delabays et al.](https://arxiv.org/abs/1512.04266) and [Dénes et al.](https://arxiv.org/abs/1801.03028) analyze winding and saddle states. [Coletta et al., §V and Fig. 4](https://arxiv.org/abs/1605.07925) give an odd-multiple-of-$\pi$ reclosing criterion in a loaded loop at a stationary open state. We checked these sources and searched for interrupted oscillator rings, phase slips, critical clearing times, twisted-state selection and control. We did not locate this calculation for a still-relaxing path. The contribution is the unique separating duration and timing law for this specified transient. The general reclosing mechanism is established work.

* Rounding the pre-closure angle to the nearest turn gives the wrong answer throughout an interval whose length tends to $3/4$. The replay explicitly tries restoration 0.1 and 1.4 coupling times before the midpoint. The final states differ. Tests integrate the original node equations after closure until every principal difference lies in a provably attracting interval.
* Heat diffusion alone neglects two effects. The lattice dispersion and sine nonlinearity shift the open crossing by an order-one constant. The unstable defect after restoration supplies a separate order-one advance. A spectral projection with a norm uniform in ring size controls the nonlinear remainder. The unstable direction is localized within a few sites.
* A single numerical bisection could miss multiple transitions. The expanding cone on differences of nearby reconnecting trajectories proves uniqueness for sufficiently large rings. We do not infer a uniform finite-size cutoff from the experiments.
* The next correction is relative to the exact crossing in the nonlinear path. The absolute outage prediction has only $o(1)$ remainder. Numeric bisection and quadrature are checks, without interval-certified ODE errors.

The Lean file verifies the cleared recurrence for the localized mode, two telescoping moment identities, the profile and timing coefficient identities and the cone arithmetic. The estimates, invariant sets and nonlinear convergence are written arguments. The result is confined to identical, inertia-free oscillators with a fixed initial winding and instantaneous bond switching.


## Additional check before inclusion

We checked the opening path expansion, signs of the cone and the reconstruction using the localized mode. The geometric sums give 3/4 and 27/8. Reinsertion into the projected equation gives 9/32 for the next relative correction. The more precise error concerns the difference between the two times, not the absolute duration.

## Second review, 31 December 2026

Two AI-assisted reviews checked the paper again and agreed with it. A separate integration of the oscillator equations for one initial turn gave advances of 0.7492 at 64 oscillators and 0.7498 at 128, heading to 0.75. The rule for a settled chain, that the boundary sits at an odd multiple of $\pi$, is due to Coletta and colleagues and is credited.

What changed: nothing in the paper. The public finding now says that the result is for large rings.

What is still open: a ring size beyond which the result is guaranteed, and the effect of unequal oscillators, noise or inertia. The advance is of order one against an outage time of order $n^2$.
