# From a stable deterministic Navier–Stokes collapse to almost sure finite lifetime under one additive Brownian force

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/noisy.pdf) · [Review](review.md) · [Lean](../../formal/Noisy.lean)

If the reported stable deterministic collapse exists, one generic spatial pattern driven by a single Brownian motion causes finite-time loss of regularity with probability one, even from rest and at arbitrarily low noise strength.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py noisy` and `lean formal/Noisy.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact rational Fourier tests check 612 output modes and detect 12 omitted terms. Nine adaptive probability trees test overlapping trial windows, with 30 offset checks. An energy cycle tests how close the waiting-time bound can be.

The transfer assumes the deterministic stability property reported in OpenAI's Paper V. We have not verified that construction. Generic means a dense countable intersection of open sets. The proof concerns maximal strong solutions and gives no numerical waiting time.

Six proofs check the projected cutoff algebra, occupation bounds and a finite adaptive tree version of the weighted survival estimate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
