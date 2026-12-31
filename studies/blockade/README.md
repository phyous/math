# A positive leakage profile for forward scattering in the PXP chain

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/blockade.pdf) · [Review](review.md) · [Lean](../../formal/Blockade.lean)

A shortcut treats a row of quantum atoms as if it followed one path. We calculated how strongly the full model pushes it off that path. Halfway through, doubling the row roughly doubles the squared strength of that push.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py blockade` and `lean formal/Blockade.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Direct spin flips and backward projections through 18 sites check the counting method. Exact sums at up to 192 sites test the limiting formula. The relative squared error falls like the reciprocal of the chain length.

We quantify a single action of the Hamiltonian for a standard model with adjacent excitations forbidden. Predicting a full return also requires knowing how the omitted states evolve.

Checks the variance from any number of local rearrangements, a tile-count identity and a series subtraction. The limiting calculation is a written proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
