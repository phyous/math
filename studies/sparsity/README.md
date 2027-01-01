# Forbidden subgraphs, rank obstructions and divisor classes of graph orthogonality ideals

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/sparsity.pdf) · [Review](review.md) · [Lean](../../formal/Sparsity.lean)

Three forbidden subgraphs characterize primality over every field in dimension four. In every dimension from five on, a connected bipartite graph defeats the proposed test based only on complete bipartite subgraphs.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py sparsity` and `lean formal/Sparsity.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 branches.py && python3 challenge.py
```

All 65,536 four-by-four support masks, connected labeled cubic graphs through eight vertices, finite solution counts and 2,932 forests challenge the results.

The complete intersection characterization at four assumes maximum degree three. The partition formula requires at most two missing neighbors per right vertex. Two older sources were inaccessible.

Lean proves the cyclic rectangle inequality, rank comparisons and matching implications. The algebraic geometry, dimension computations and divisor arguments are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
