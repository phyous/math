# A fast dynamo with identity ideal evolution and sharp regularity thresholds for retracing flows

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/reciprocal.pdf) · [Review](review.md) · [Lean](../../formal/Reciprocal.lean)

In a periodic box a single flow can amplify a magnetic field exponentially even as resistivity approaches zero. Every particle retraces its path each cycle. The construction needs motion on arbitrarily fine scales.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py reciprocal` and `lean formal/Reciprocal.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact rational Fourier sums with a bound on all omitted paths certify 13 growing axial modes of one smooth example at fixed resistivity.

This is a prescribed flow without magnetic back-reaction or walls. The fast example contains infinitely fine spatial scales and has a discontinuous derivative along a circle. The growing seed can depend on resistivity.

Seven proofs check the determinant and its error radius, return parity and geometric tail, separation of frequencies and a fourth-power energy inequality.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
