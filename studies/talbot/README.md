# Shortest phase-accurate Talbot returns and the disappearance of exceptional windings

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/talbot.pdf) · [Review](review.md) · [Lean](../../formal/Talbot.lean)

For nine waves, a repeating pattern can return in 244 wavelengths instead of 2,028. We found shorter paths for eleven and thirteen waves too. For fifteen or more, the usual sequence of phase turns wins.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py talbot` and `lean formal/Talbot.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The exact search considered 1,142,245 extensions of partial phase sequences. A second method reproduced the first nine bandwidths. Increasing the phase tolerance to 9° can bring the shortcut back.

We require every order to return within 3.6° of the central phase. The result assumes scalar monochromatic light and an infinite periodic field with a fixed number of consecutive orders. Real materials and finite apertures are outside the model.

Checks the four exact feasible designs at 9, 11, 13 and 15 orders, including their active boundaries, and two polynomial identities. The optimality search and analytic extension are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
