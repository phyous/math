# Adversarial review

## What the result challenges

[Meena 2024, §5](https://arxiv.org/abs/2409.00145) argues that any local degeneracy can be broken in wave optics. The paper's point-mass-plus-sphere example visibly changes the arrival-time histogram. We preserve it exactly. This limits the generalization and leaves that specific example intact. [Liesenborgs & De Rijcke 2012, §3.1](https://arxiv.org/abs/1207.4692) address local mass changes in geometrical optics. [Chen et al.](https://arxiv.org/abs/2408.03856) discuss transformations such as global rescaling. [Turyshev & Toth](https://arxiv.org/abs/2108.07172) infer aspects of projected moments from diffraction. The local examples here keep the complex amplification, source coordinates and frequencies fixed. Searches included wave-optics lensing degeneracies, arrival-time contours, lens inversions and switching components. Priority is open.

## Checks

* A mere relabeling of delay bins could require negative mass. For a single source, perturb only a strictly positive patch using a sufficiently small incompressible flow. For many lines we explicitly generate the background using nonnegative annular mass. Independent numerical integration of the logarithmic kernel checks its sign and normalization at three points. Bounds on the perturbations keep total density nonnegative. A compact potential perturbation integrates to zero change in total mass.
* Extra geometric images would invalidate a local degeneracy. The one-source rearrangement acts where the delay gradient is nonzero. The multi-track construction bounds the horizontal gradient below the smallest target coordinate in every changed disk, and both potentials agree elsewhere.
* For the three-line example the complete rational delay histograms agree at 12 source positions. Flipping one patch sign defeats all 12 checks. Going off the lines gives a nonzero integral difference around 0.0001268294. Two direct quadratures agree to relative error below one part per million and independently reproduce the exact product formula. The low-frequency coefficient proves that this is a real distinction.
* A claim extending to an open area of sources would fail. With compactly supported potential difference, a single absolutely calibrated complex frequency over such an area already forces equality. The practical limitations include noise, unknown source-dependent phase, source distance, model priors and large extent of the special multi-track examples.

## Reproduction

Run `python3 check.py`. The explicit numerical variant uses a finite-smoothness cutoff and a sharp-edged annular quadrature check. The theorem separately constructs smooth compact profiles. Lean verifies the signed product and exact scalar margins. It does not verify the area-preserving flow, Poisson equation, lens assumptions or analytic continuation. No external review or observational identification is claimed.


## Additional check before inclusion

Checked the local nonstationary condition, the disjoint supports of the radial transitions and the factor 1/2 converting Laplacian to convergence. The eight-patch example uses finite smoothness. The separate existence argument permits smooth cutoffs. The calibrated open-area uniqueness argument exposes the essential restriction to selected tracks.
