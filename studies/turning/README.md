# A sharp upper bound and stable violations of the single-scalar capacity ceiling in coupled holographic wall response

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/turning.pdf) · [Review](review.md) · [Lean](../../formal/Turning.lean)

In a classical gravity model, two interacting fields can produce more than 2.8 times the fluctuation ceiling for one field. Changing how the fields respond to a disturbance can cross that ceiling while preserving the background, entropy and energy transmission.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py turning` and `lean formal/Turning.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

Exact arithmetic certifies a ratio above 2.8131 and encloses the sharp constant. Direct elimination independently checks 180 coupled finite systems, including both signs of the corrected response.

This proves a continuum response theorem for classical gravity with prescribed boundary conditions. The examples allow large potential derivatives. No nonlinear replica saddle, dual quantum theory or all-sector stability is established.

Seven lemmas verify the central resolvent and response algebra, the sign of a nonlocal term, the finite test and the last numerical inequality.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
