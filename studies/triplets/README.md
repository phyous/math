# A lower bound of 0.392 for the spin-one Haldane gap from paired excitations

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/triplets.pdf) · [Review](review.md) · [Lean](../../formal/Triplets.lean)

For every spin-one antiferromagnetic Heisenberg ring of at least 2,304 sites at unit coupling, the gap exceeds 0.392. The proof allows odd lengths and any rotation of the closing bond.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py triplets` and `lean formal/Triplets.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 windows.py && python3 sharp.py && python3 finite.py && python3 sector.py && python3 mesh.py && python3 determinants.py && uv run --python 3.12 cold.py && uv run --python 3.12 challenge.py && uv run --python 3.12 pi_words.py && uv run --python 3.12 tinywaves.py
```

Independent checks used explicit spin states, determinant expansions, 2,097,152 parameter boxes and a different contraction for 990 trial energies. The short replay uses saved contractions and earlier thermal estimates.

The best numerical estimate for the infinite chain is near 0.41048. This lower bound leaves a gap to that estimate. For ordinary rings shorter than 2,304 sites we prove a weaker bound above 0.32.

StudyTriplets.cubeCap and dominant bound sums of cubes. StudyTriplets.convexBudget handles a convexity step under explicit hypotheses. The spectral argument and the 0.392 certificate are outside these Lean results.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
