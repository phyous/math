# Pauli tomography by recursive support estimation and complementary Hamming slices

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/tomo.pdf) · [Review](review.md) · [Lean](../../formal/Tomo.lean)

At rank equal to the square root of the dimension, a new reconstruction method lowers the known exponent for the number of copies from about 2.48145 to 2.28574. A separate limit on what any method can learn improves the high-rank end of the comparison.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py tomo` and `lean formal/Tomo.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

Tests 70 simulated prefix trees and 510 compressed blocks, 405 adaptive two-copy trees, harmonic bases through ten sites and finite group counts through 68,800 sites. Rational bounds bracket the exponent constants.

Each copy is measured in local Pauli bases with the full outcome retained. The exact intermediate exponents, the value of adapting later settings and the practical speed of reconstruction remain open.

Proves the cancellation identity on finite incidence lists, the accumulated support error on binary trees and the weighted count of Pauli strings matching each setting.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
