# Analytic ground-state transport and exponential local determination for interacting spin chains

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/gapped.pdf) · [Review](review.md) · [Lean](../../formal/Gapped.lean)

In a translation-invariant spin chain with finite-range interactions and a unique uniformly gapped ground state on every large ring, the series for the energy per site and local expectations converge in a common neighborhood independent of ring length. Perturbations can vary from site to site. Local expectations retain this property on the infinite line.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py gapped` and `lean formal/Gapped.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Two finite interacting examples match independent rational series through degree six. A separate program checks 290,564 choices of creation supports and 504,616 bounds on changes in interval length.

The proof gives no numerical radius, does not cover degenerate ground spaces and does not assert analyticity of ordered excitation energies at crossings.

StudyGapped.connected_join, size_join, extension and oscillation prove the connected-cover bound in Lemma 3 for a fixed exterior pattern. The inverse estimate, convergence and ground-state results remain written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
