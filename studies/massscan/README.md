# Full-spectrum stability and finite-window instability in layered mass-to-flavor neutrino tomography

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/massscan.pdf) · [Review](review.md) · [Lean](../../formal/Massscan.lean)

In an ideal model with distinct mass gaps, one neutrino spectrum fixes the order and density of a bounded number of layers. Stable recovery needs signals down to arbitrarily low energies. A limited energy range can hide large changes in thin layers.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py massscan` and `lean formal/Massscan.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

A separate three-state calculation recovered the heights of three layers within 0.00002 in model units, despite two exact frequency overlaps. We also checked the rapid loss of contrast in a limited energy window.

One known incoming mass state, coherent propagation, fixed mixing and a bounded count of constant layers. Mass gaps must be distinct and a detector coefficient nonzero. Both hold automatically for two masses. Stable recovery uses the entire positive inverse-energy axis, which means arbitrarily low energies, and we do not compute its constants. We make no detector sensitivity claim.

Checks the layer sum, removal of a known frequency collision, the parity bound on expansion order and example constants. The analytic estimates are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
