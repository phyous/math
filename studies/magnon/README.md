# A unique quadratic magnon minimum with positive one-site spectral weight in a gapped Heisenberg chain

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/magnon.pdf) · [Review](review.md) · [Lean](../../formal/Magnon.lean)

In the infinite spin-one Heisenberg antiferromagnet, the lowest magnetic excitation occurs only at momentum π. It reaches the full gap as one spin-one triplet. Its energy rises quadratically nearby, and a single spin couples to it with positive weight.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py magnon` and `lean formal/Magnon.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && python3 challenge.py
```

Ten small rings were diagonalized. A separate exact calculation checked 13,020 Taylor coefficients for comparisons of heat operators on short open chains.

A spin-zero excitation could have the same minimum energy. The theorem gives no numerical curvature, residue or interval width and does not cover arbitrary interactions.

StudyMagnon.opposing proves the finite overlap obstruction. StudyMagnon.doubling and curvature verify the finite polynomial comparison and integer consequence for (19). The spectral assertions remain written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
