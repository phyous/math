# How much harder is it to recover the mixing angle with one more signal?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#icarotation) · [Full paper](../../docs/papers/icarotation.pdf) · [Source](../../studies/icarotation/paper.md) · [Lean](../../formal/Icarotation.lean)

**117 · Signal separation · Minor · 11/20** · Research draft awaiting independent review

The exact exponential rate agrees with the November conjecture. A pilot can learn the unknown kurtosis while retaining the sharp sample requirement, even as the signals approach Gaussian distributions.

## What we found

With two sensors and equally spaced mixing lines, adding one independent source eventually multiplies the observations needed to recover their common rotation by about 10.69 in the benchmark case with excess kurtosis four.

[Xiao et al., Appendix A.7, conjecture on page 17](https://arxiv.org/abs/2611.11852v1)

**Written proof · Partial check**

Integration and Hermite coefficients test constants in the asymptotic argument. The sample estimate concerns a specified estimator with evenly spaced planar directions.

## Why it matters

The mixing angle is uniquely identifiable in principle. As more sources overlap, every fixed-order moment eventually loses all information about that angle.

**Potential impact 11/20** · Research 2/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

The sharp exponential sample law with its leading factor settles the proposed exponent for the existing estimator. Exact planar spacing and the specified source family restrict transfer.

This proves the proposed sample exponent, determines the correction and confidence constant, and shows a pilot can learn the unknown signal kurtosis at no asymptotic loss.

## Connection to the release

A local limit theorem, Plancherel's identity and a three-dimensional Laplace expansion resolve the sample exponent and the multiplicative constant together.

## Proof and calculations

Average the squared Fourier difference over imaginary shifts. The weight is fixed by a tilted covariance, and the only maximizing frequency up to symmetry has strictly negative curvature. A two-angle test and the previous radial estimator then agree in their limiting success probability.

Compares 308 complex products, 54 Hessian entries and 31 leading Hermite coefficients. Sixteen radial integrations reproduce two published benchmarks and test six additional cases. Twenty small perturbations test using an estimated kurtosis.

[Read the argument](../../studies/icarotation/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the rotation subtraction, radial polynomial recurrence, a derivative sign identity and rational inequalities giving strict curvature.

* [Icarotation.lean](../../formal/Icarotation.lean) — `sq_nonnegative`, `rotation_difference`, `power_sum`, `radial_sign`, `curvature_margin`, `hessian_bound`, `strict_contraction`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The source family, source count, common column norm and exact spacing are known. The explicit exponential formula takes fixed positive kurtosis. The estimator also works with unknown kurtosis but does not prescribe when to stop sampling.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
