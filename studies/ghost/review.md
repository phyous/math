# Adversarial review

## Prior work and contribution

The aperture patterns in [Ding, Noshad and Tarokh, §III](https://arxiv.org/abs/1506.02160) and the one-bit click model and inverse response in [Chan](https://arxiv.org/abs/2208.10350) are established. Our receiver gives zero weight to the origin of the decoding pattern. [Haboba, Rovatti and Setti](https://arxiv.org/abs/1012.3638) study integrated sidelobes of rotated sequences. We study a different statistic, the maximum spurious response to multiple point sources under a nonlinear detector. Searches covered coded masks, saturation, counting artifacts, correlation sidelobes, telescope imaging, arithmetic equidistribution and public research repositories. We have not ruled out equivalent formulations in a different imaging or sequence literature.

[Yelton](https://arxiv.org/abs/1703.10917v5) supplies the isolated-collision test for individual curves. The simultaneous product argument uses that the **same** collision can act trivially on all curves omitting a given site. The horizontal application is related to the circular-walk study in this collection through its use of joint Sato–Tate. The main new calculation here is spatial and unconditional, including the extreme after global noise correlation, the weak-target threshold and the effect of translating overlapping subsets of a physical scene. It uses neither the walk enumeration nor its curves.

## Failure attempts

* Ignoring the mask origin and the points at infinity produces finite errors. Direct integer correlation agrees with curve sums including both corrections. The symmetric two-source control makes the arithmetic law fail in general. At a fixed trial position the conditional conclusion requires separate hypotheses.
* A statement about individual moments would not suffice near a threshold moving with the number of pixels. The error term in (5) uses the product of tensor ranks, independent of power except through that rank. The compensating exponential eliminates its growth in (6). The formula for the moving threshold requires at most a fixed power of log length in frames. Larger frame counts retain only the coarser maximum estimate.
* The decoded pixels share every detector frame. Independent noise at the input does not imply independent noise at the output. We checked the quadratic variance expansion and the off-diagonal squarefree factors separately, then used the high-dimensional Gaussian approximation. With three equally spaced sources, even neighboring **mean** artifacts are correlated under a spatial scan. The direct covariance check recovers this dependence.
* A weak injected source was placed at an original minimum, where it is hardest to see. With the exposure noise averaged away, the recovery margin changed sign on the predicted sides of the threshold. A different decoder could recover fainter targets. The asymptotic median is visibly imperfect at 8,191 cells. The finite Gaussian comparison measures the accuracy of this simulation in aggregate.
* The numerical experiment samples independent binomial pixels, holding flux per frame fixed. An exposure split into shorter frames at fixed total flux changes the answer. The aperture here omits geometric blur, field edges, energy response and inter-frame detector effects. The only empirical data are generated under the model.

## Replay

Run the command in the study guide. The direct numerator uses only the number of open mask shadows. Curve checks, shifted correlations, photon draws and the independent Gaussian calculation are separate. The Lean file covers finite algebra and witnesses. All analytic inputs, source interpretation, distributional limits and imaging claims require review.


## Additional check before inclusion

A second internal reading checked Yelton’s local collision result and the equal-characteristic argument, simultaneous independence, the rank-uniform estimate in the Laplace calculation, the Gaussian comparison with unequal offsets and the injected-source threshold. We tested the predicted shared contribution at adjacent positions and the failure of the fixed-position law under reflection symmetry.


## Second review, 31 December 2026

Two AI-assisted reviews checked this draft and an adjudication combined them. Both reproduced the variances, cumulants and neighbor covariance numerically. No error was found in the limits.

**What changed.** The summary could be read as a limit on the camera. It is a limit on one decoder. We compared two decoders on the same simulated frames. At mask length 16,381 with 59 frames, a source of rate 1.238 divided by the square root of the length was found in 0 of 500 trials by direct decoding and in 499 of 500 after dividing by the click rate of each shadow pattern. The paper now reports this and says so in the abstract. It also warns that the formula with counting noise is asymptotic. For three or four equal sources of rate log 3 it is undefined in every case we tabulated, and at lower rates it can be wrong by a factor of two. [Grove and Saad](https://arxiv.org/abs/2501.13330) are now cited for independent Sato–Tate laws for pairs of families.

**Still open.** We have no usable finite-length formula for several sources, only a finite Gaussian calculation. The second decoder needs the positions of the known sources, and we make no optimality claim for it.
