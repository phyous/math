# Full-spectrum stability and finite-window instability in layered mass-to-flavor neutrino tomography

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/massscan.pdf) · [Review](review.md) · [Lean](../../formal/Massscan.lean)

In an ideal model one neutrino spectrum reveals the order and density of a bounded number of layers. Even layers that leave the same frequency in the signal can be separated. A limited energy range can hide large changes in thin layers.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py massscan` and `lean formal/Massscan.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

A separate three-state calculation recovered the heights of three layers within 0.00002 in model units, despite two exact frequency overlaps. We also checked the rapid loss of contrast in a limited energy window.

One known incoming mass state, coherent propagation, fixed mixing and a bounded count of constant layers. Stable recovery uses the entire positive inverse-energy axis. We make no detector sensitivity claim.

Checks the layer sum, removal of a known frequency collision, the parity bound on expansion order and example constants. The analytic estimates are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
