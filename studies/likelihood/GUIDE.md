# When does a likelihood fit miss a rare Gaussian component?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#likelihood) · [Full paper](../../docs/papers/likelihood.pdf) · [Source](../../studies/likelihood/paper.md) · [Lean](../../formal/Likelihood.lean)

**59 · Statistical inference · Significant · 14/20** · Research draft awaiting independent review

With k available components, the penalty starts at Wasserstein order 4k minus 2 for mean or joint recovery, and 2k minus 1 for covariance recovery. At and above that order p, worst-case expected distance is proportional to (log log n divided by n) raised to 1/(2p). Below the variance threshold the minimax rate holds for all fixed finite orders.

## What we found

Maximum likelihood stays optimal for average transport distance. When the largest allowed variance reaches twice the smallest, some higher-order losses pay an unavoidable penalty governed by the logarithm of the logarithm of sample size.

[Zhang · uniform likelihood risk](https://arxiv.org/abs/2612.49006)

**Written proof · Partial check**

The differential identities handle selected near-collisions. The sharp statistical threshold needs control of an entire mixture class and a global likelihood maximizer.

## Why it matters

A fit with a fixed number of components can use one to explain extreme observations and miss a real, rare group. Which losses detect the damage depends on how heavily they penalize moving a little mass a long way.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

A sharp threshold identifies when maximum likelihood loses its best possible accuracy for mixtures. Researchers can tell which kinds of error trigger that change. The loss grows slowly and the result assumes a fixed dimension.

The result identifies when a standard statistical fit pays a logarithmic penalty and shows that the effect remains even for a global optimum.

## Connection to the release

Distinct Gaussian score directions become nearly uncorrelated as their variance approaches twice the baseline variance. A recent transport theorem by Haocheng Zhang turns likelihood control into a sharp statement about the estimated mixing law.

## Proof and calculations

An ordinary differential equation controls the spatial variation of nearly cancelling Gaussian densities. A grid and polynomial sign counting give an upper bound matching the likelihood gain available from many almost uncorrelated perturbations near the critical variance.

Checks exact differential annihilation with repeated and nearly colliding positions, 16 independently integrated Gaussian overlaps, finite directional likelihood maximization and controls at fixed variance.

[Read the argument](../../studies/likelihood/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies a finite decreasing-bracket comparison, completion of squares, the pair overlap exponent and the implication from score conditions to likelihood gain. Analytic and probabilistic arguments remain on paper.

* [Likelihood.lean](../../formal/Likelihood.lean) — `upper_chain`, `square_completion`, `overlap_gap`, `lower_sum`, `rare_component_gain`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Dimension, component budget and parameter box are fixed. The theorem concerns global likelihood maxima, allows arbitrarily small weights, and gives asymptotic rates. It does not predict a practical sample size for the effect.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
