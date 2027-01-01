# A lower bound of 0.266 for the spin-one Haldane gap from excited-state trials

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/triplets.pdf) · [Review](review.md) · [Lean](../../formal/Triplets.lean)

A computer-assisted proof gives a gap above 0.266 for every periodic spin-one antiferromagnetic Heisenberg ring with at least two sites and unit coupling. At 132 sites or more the same bound allows any spin rotation on the closing bond.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py triplets` and `lean formal/Triplets.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 windows.py && python3 sharp.py && python3 finite.py && uv run --python 3.12 challenge.py && uv run --python 3.12 pi_words.py
```

We regenerated the thermal and trial data. Independent checks covered short rings and 78 large-ring residues. The replay below verifies the supplied numbers. See §§9–11 for regeneration.

The numerical estimate for the infinite chain is about 0.41048. We give a lower bound. Our short-ring calculation leaves twisted rings below 132 sites open.

StudyTriplets.cubeCap and dominant prove the cubic estimate. StudyTriplets.convexBudget extends the grouping argument given two convexity inequalities. The spectral proof, trial calculations and propagation remain separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
