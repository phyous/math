# When do random products of frequencies reveal a whole signal?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#polyspectra) · [Full paper](../../docs/papers/polyspectra.pdf) · [Source](../../studies/polyspectra/paper.md) · [Lean](../../formal/Polyspectra.lean)

**68 · Signal processing · Significant · 14/20** · Research draft awaiting independent review

Some instruments combine several frequencies of a signal in a single reading. If you pick combinations at random, a few frequencies can keep getting missed. We found that, for long signals in this model, the last missing frequency is usually the last thing standing in the way of recovery. Shuyang Xu proved a result of this kind earlier in 2026 for a model where each slot has its own list of values. Most of our method is already there. We treat one shared list, real signals and lost samples.

## What we found

For long signals sampled uniformly at random, recovery usually becomes possible exactly when the last frequency first appears. That takes a logarithmic factor more samples than a published conjecture proposed. We extend earlier theorems by Shuyang Xu and others.

**Written proof · Examples only**

A short signal refutes a finite sufficiency claim. The threshold for long signals needs a separate random sampling proof under a shared list of observations.

## Why it matters

The result tells us how many random measurements to budget and how much extra coverage is needed if some are lost. For real signals, opposite frequencies count as a pair.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The last missing frequency sets the asymptotic recovery threshold for shared lists and disproves a smaller sample conjecture. Much of the method comes from Xu. Noise and spectral zeros remain outside scope.



## Connection to the release

Independent of gln. We answer the uniform-sampling version of Conjecture 5.1 of Bendory, Edidin and Kreymer. They do not say which random law they mean, so other ways of sampling stay open.

## Proof and calculations

Each measurement constrains how the candidate frequencies can change together. We prove that almost all of them must follow the same shift rule. If only a few frequencies break that rule, a random measurement will usually single one of them out. That forces it back into agreement.

We found a seven-frequency example where every frequency appears but a sign is still ambiguous. At first coverage, 37 of 40 trials succeeded for complex signals of length 96, compared with two of 40 at length 12. The guarantee concerns the limit as signals grow.

[Read the argument](../../studies/polyspectra/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks three abelian-group identities, two singleton count inequalities and a covered seven-frequency counterexample with an extra sign ambiguity.

* [Polyspectra.lean](../../formal/Polyspectra.lean) — `singleton`, `movePair`, `telescope`, `countIndicators`, `coveredException`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Uniform ordered entries of fixed order at least three, with or without replacement. Asymptotic, noiseless, nonzero Fourier coefficients. Small cases can fail even after coverage.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
