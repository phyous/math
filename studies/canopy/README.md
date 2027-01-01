# Below two for online Steiner trees with constant worst-case edge recourse

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/canopy.pdf) · [Review](review.md) · [Lean](../../formal/Canopy.lean)

Yes, if all possible junctions are known in advance. A deterministic algorithm stays within 1.9998 times the cheapest current network and limits the number of edges changed at each arrival by a fixed constant.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py canopy` and `lean formal/Canopy.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks 4,110 tree cuts and 872 arrival prefixes, including a separate stress test with shorter budgets.

The constant is much too large for deployment. The proof requires advance knowledge of all possible sites and does not cover deletions.

Seven proofs check the arithmetic of the marginal estimates, the bounds on waiting, the two thresholds and the final ratio.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
