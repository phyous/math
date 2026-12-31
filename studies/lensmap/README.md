# A sharp transverse curvature threshold for two-track wave-optics lens recovery

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/lensmap.pdf) · [Review](review.md) · [Lean](../../formal/Lensmap.lean)

We prove that two parallel paths pin down a lens’s mass map if travel time curves upward across them. Tsuzurugi showed that different maps can agree along any finite set of straight paths. We show this even for very thin matter with only a tiny downward bend.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py lensmap` and `lean formal/Lensmap.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

We checked the earlier switching construction and extended it to very low surface density with controlled bending. A mirror argument from Tsuzurugi's paper shows that two paths at right angles are not enough, even for a true bowl. We also found a false match using just seven samples, a warning that the positive result assumes continuous data.

Ideal calibrated signals at every frequency and one source distance. The ambiguous examples can require enormous lenses. We give no noise guarantee or estimate of how often the ambiguity occurs.

Verifies the conflicting secant and exterior coefficient equations, the flat-direction matrix identity, the alternating cancellation and numerical margins. The analytic proofs are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
