# A sharp transverse curvature threshold for two-track wave-optics lens recovery

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/lensmap.pdf) · [Review](review.md) · [Lean](../../formal/Lensmap.lean)

We show that two parallel paths can pin down the map if travel time curves upward across them. Allow even a tiny downward bend, and two different mass maps can give identical signals along as many straight paths as we choose.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py lensmap` and `lean formal/Lensmap.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Earlier work had already shown ambiguity along any finite list of straight paths. We checked that construction and extended it to very low surface density. We also found a false match using just seven samples, a warning that the positive result assumes continuous data.

Ideal calibrated signals at every frequency and one source distance. The ambiguous examples can require enormous lenses. We give no noise guarantee or estimate of how often the ambiguity occurs.

Verifies the conflicting secant and exterior coefficient equations, the flat-direction matrix identity, the alternating cancellation and numerical margins. The analytic proofs are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
