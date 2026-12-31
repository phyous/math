# Sharp frequency-derivative requirements for radio transmission through folded plasma shells

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/plasma.pdf) · [Review](review.md) · [Lean](../../formal/Plasma.lean)

We built two model atmospheres that give the same radio measurements at one frequency. The same optical condition occurs 766 meters higher in one of them. We proved how changes with frequency can reveal the difference.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py plasma` and `lean formal/Plasma.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The two synthetic atmospheres have identical timing at the reference frequency. For one shallow ray, a one-percent shift gives a first-order difference of about 45 trillionths of a second. We checked the reconstruction with 59 exact examples and integrated the two ray paths directly.

Synthetic model, spherical symmetry, no magnetic field and continuous angular coverage. The small signal is a first-order estimate at fixed ray parameter. Noise and real atmospheric structure may swamp it.

Checks the three-layer reconstruction, the sign of the separating moment through a factorization, and the three-variable Vandermonde determinant. The analytic inversion and ray integrations are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
