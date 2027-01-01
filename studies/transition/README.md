# Sharp joint kernel laws for prescribed alternating Gram entries and Lagrangian intersections

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/transition.pdf) · [Review](review.md) · [Lean](../../formal/Transition.lean)

For square matrices over a fixed odd finite field, the joint law of both kernels approaches the unrestricted law uniformly exactly when the allowed pairing degree falls below half the dimension by a growing gap. Bases of shared Lagrangian subspaces have a different sharp error rate.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py transition` and `lean formal/Transition.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 frames.py && python3 parity.py && python3 challenge.py
```

All 531,441 matrices of size four by three over three elements were tested against signed moments under 64 prescriptions. Additional checks count exact two-path distances, alternating types and geometric tails.

The field is fixed as dimensions grow. Longer matrices have additional hypotheses. At T = 4n the square threshold can fail even at degree below n/3.

Lean proves the signed Gaussian recurrence cancellation, truncation bound and exponent comparisons. Counting subspaces, the Fourier identity, transfer estimates and probability laws are proved in writing.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
