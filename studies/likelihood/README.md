# Sharp uniform Wasserstein rates for maximum likelihood in finite Gaussian location-scale mixtures

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/likelihood.pdf) · [Review](review.md) · [Lean](../../formal/Likelihood.lean)

Maximum likelihood stays optimal for average transport distance. When the largest allowed variance reaches twice the smallest, some higher-order losses pay an unavoidable penalty governed by the logarithm of the logarithm of sample size.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py likelihood` and `lean formal/Likelihood.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks exact differential annihilation with repeated and nearly colliding positions, 16 independently integrated Gaussian overlaps, finite directional likelihood maximization and controls at fixed variance.

Dimension, component budget and parameter box are fixed. The theorem concerns global likelihood maxima, allows arbitrarily small weights, and gives asymptotic rates. It does not predict a practical sample size for the effect.

Verifies a finite decreasing-bracket comparison, completion of squares, the pair overlap exponent and the implication from score conditions to likelihood gain. Analytic and probabilistic arguments remain on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
