# Adversarial review

## Earlier result and revised claim

The initial finite-track claim is **superseded**. [EDGE-Public, Appendix B, Theorem 2.1](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/wave-lens-finite-track-nonuniqueness/paper.en.md) already gives arbitrary finite straight tracks, the product cancellation and physical realization, even with prescribed finite source derivatives. Its Lemmas 3.2–3.3 use a core close to critical density. We credit that method. The new claims are two parallel open segments at one lens strength with a **one-sided transverse convexity assumption** and no exterior prior, and worst-case failure under arbitrarily small relaxations at arbitrarily low density. Appendix C of that collection uses different information, namely normal derivatives on one track and a bound on component count. Appendix A also treats strength diversity. GitHub searches included source tracks, parallel tracks, subcritical amplification, convexity and wave-optics lens nonuniqueness. Further prior art could still exist.

## Attempts to falsify the boundary

* Compact density alone does not imply identical exterior potentials. We reconstruct slice measures via the absolutely calibrated time distributions and Laplace transforms. The first nonzero odd exterior coefficient would force the same next coefficient to equal two different numbers. Assuming away exterior differences would lose this step.
* A competitor with multiple wells could defeat the endpoint proof. Any critical value strictly above its minimum would violate the locally Lipschitz common sublevel length. Flat minima do not enter the argument. Once the tails match, the last differing sublevel gives the same secant slope at both tilts, which is impossible.
* The continuum qualifier matters. Of all permutations of seven delay samples of a convex parabola, two give identical histograms at both tilts 0 and 2. Their linear interpolants already differ in sublevel length at level 1, giving 2 and 13/12. This is a warning about discretization, without implying that those interpolants are gravitational lenses.
* Low density bounds the Hessian trace. It cannot enforce the sign of either eigenvalue. For the refined switch we check four intersecting directions exactly at twelve on-track and two off-track points with radii in ratio $2^{1028}$. The four lower signed moments vanish off-track and the leading one equals the factored prediction. The density and curvature margins follow from the analytic transition bounds, with no sampling of the vast annuli.
* Requiring uniformly small shear as well as small density would remove the negative examples. Their scales grow exponentially in reciprocal density per level. We do not infer practical ill-conditioning from exact nonuniqueness alone.

## Additional background

[Meena 2024, §5](https://arxiv.org/abs/2409.00145) argues that any local degeneracy can be broken in wave optics. The paper's point-mass-plus-sphere example visibly changes the arrival-time histogram. We preserve it exactly. This limits the generalization and leaves that specific example intact. [Liesenborgs & De Rijcke 2012, §3.1](https://arxiv.org/abs/1207.4692) address local mass changes in geometrical optics. [Chen et al.](https://arxiv.org/abs/2408.03856) discuss transformations such as global rescaling. [Turyshev & Toth](https://arxiv.org/abs/2108.07172) infer aspects of projected moments from diffraction. The local examples here keep the complex amplification, source coordinates and frequencies fixed. Searches included wave-optics lensing degeneracies, arrival-time contours, lens inversions and switching components. Priority is open.

## Checks

* A mere relabeling of delay bins could require negative mass. For a single source, perturb only a strictly positive patch using a sufficiently small incompressible flow. For the smaller parallel-track example we explicitly generate the background using nonnegative annular mass. Independent numerical integration of the logarithmic kernel checks its sign and normalization at three points. Bounds on the perturbations keep total density nonnegative. A compact potential perturbation integrates to zero change in total mass.
* Extra geometric images would invalidate a local degeneracy. The one-source rearrangement acts where the delay gradient is nonzero. The parallel-track example bounds the horizontal gradient below the smallest target coordinate in every changed disk, and both potentials agree elsewhere.
* For the three-line example the complete rational delay histograms agree at 12 source positions. Flipping one patch sign defeats all 12 checks. Going off the lines gives a nonzero integral difference around 0.0001268294. Two direct quadratures agree to relative error below one part per million and independently reproduce the exact product formula. The low-frequency coefficient proves that this is a real distinction.
* A claim extending to an open area of sources would fail. With compactly supported potential difference, a single absolutely calibrated complex frequency over such an area already forces equality. The practical limitations include noise, unknown source-dependent phase, source distance, model priors and large extent of the special multi-track examples.

## Reproduction

Run `python3 check.py`. The explicit numerical variant uses a finite-smoothness cutoff and a sharp-edged annular quadrature check. The theorem separately constructs smooth compact profiles. Lean verifies the equations for the two forced tilts, flat direction, signed product and exact scalar margins. It does not verify the distributional, exterior asymptotic, geometric or analytic arguments that produce those equations. No external review or observational identification is claimed.


## Additional check before inclusion

After finding the earlier finite-line result in EDGE-Public, we removed the general ambiguity from the novelty claim. We compared its single-line transverse derivatives and varying strengths with the value-only two-segment theorem. We checked the Laplace inversion, the leading and next terms of the exterior expansion, the common endpoints at the last differing level, and the separation of transition annuli that controls both Hessian eigenvalues.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper independently and an adjudication compared them. Both accept the two theorems. The adjudication rederived the slice lemma, the tail step and the last-level argument and found no gap. The first version missed two earlier papers on the negative side. [Tsuzurugi](https://doi.org/10.5281/zenodo.24812030) proved exact ambiguity on any finite set of lines on 26 November 2026. The same version has pairs with density strictly below one for finite sets of source positions, and the version of 4 December extends that bound to whole lines. [Tao](https://hexagonmath.org/abs/2612.05774) proved it for one line and for concurrent lines on 22 December. We read both papers in full for this revision.

What changed in the paper:

- The abstract, the main section and the comparison with prior work now say that ambiguity on finite sets of lines was known. Only the two-track uniqueness theorem and the simultaneous control of curvature at low density are claimed.
- The single-source rearrangement, the open-region uniqueness and the low-frequency order are credited to Tsuzurugi as well.
- A new remark explains why the parallel geometry matters. Tsuzurugi's reflection construction gives strictly convex lenses that agree on two perpendicular lines.

Still open: independent expert review, any statement for noisy or finite data, and how often such ambiguities occur in realistic lenses. The gap to the earlier work is narrow. Uniqueness on one line from the value and the normal derivative was already in EDGE-Public, Appendix C.
