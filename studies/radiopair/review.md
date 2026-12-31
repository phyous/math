# Adversarial review

## Prior art

[Beniamini & Kumar](https://arxiv.org/abs/2609.31842) distinguish phase and group delay, derive near-fold scaling for Gaussian lenses and discuss coherence limits. [Jow & Pen](https://arxiv.org/abs/2110.07119) analyze image delays and lens dimensionality. [Shi & Xu](https://arxiv.org/abs/2104.00940) recover deflections from caustic slopes. [Guo](https://arxiv.org/abs/2611.38098) obtains a finite-band relation for delay drifts across source positions. The proposed contribution concerns a specific exceptional regime, an exact midpoint criterion and a constructive lens with stationary fringes. The usual generic nonzero-deflection result survives. Searches included zero-delay plasma lenses, folding of radio images, group-delay fringes and chromatic astrometry. Priority requires external review.

## Falsification attempts

* With nonzero fold deflection the leading term in (3) cannot cancel. With zero deflection, a change of the local quadratic coefficient from 2/3 to 0.68 produces 53.33 ns of relative delay in the example. This marks a special geometry.
* Equality in one channel might imply identical phases or persist throughout the band. Exact rational evaluation on twenty distinct source positions verifies unequal phases. The direct two-ray delays change sign across the channel. Numerical differentiation of the phase agrees with the group-delay subtraction.
* A ray prediction could be invalidated by diffraction. A tapered local integral at five frequencies agrees to a normalized amplitude residual below 0.000019, with a separate grid refinement check. This does not include the rest of a screen, a finite source or an instrumental response. At the fold itself the two stationary points merge and the ray expression fails.
* The statement concerns equal group delays at one frequency. Pulse templates averaged across a broad band need not coincide. Interference requires sufficient coherence.

Run `python3 check.py` for exact samples, ray roots, numerical derivatives, phase-cycle displacements and the diffraction check. The Lean certificate proves polynomial identities only. The continuum fold geometry needs separate mathematical review.


## Additional check before inclusion

Checked the opposite plasma signs in the phase and group delays. The explicit profile has derivative t + (a−1)t² in the stated coordinate and gives the same group delay for both signs at a = 2/3. A deformation to 0.68 restores 53.33 ns of difference at the example position. Timing equality here is restricted to a specific channel.

## Reassessment · 31 December 2026

The example keeps the two arrival times equal at a fixed frequency across a whole interval of source positions. Ordinary lenses can produce equality at an isolated position.

Beniamini and Kumar and Guo cover the generic delays. The construction works backwards from a condition on the separation of two images in a one-dimensional lens. The diffraction check tests a model prediction.
