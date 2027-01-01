# Asymmetric support planes for a shared-index tensor and a deterministic 3SUM exponent of 1.8145806374

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/threeprice.pdf) · [Review](review.md) · [Lean](../../formal/Threeprice.lean)

For n integers, the worst-case time exponent for deciding whether three distinct positions sum to zero falls to 1.8145806374. The closest public claim we found was 1.814633.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py threeprice` and `lean formal/Threeprice.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact rational interpolation checks 5,184 basis coefficients. An independent calculation rejects four near misses, and a relaxed numerical example comes within two hundred-billionths of the price ceiling.

This is an asymptotic existence result on a fixed word RAM with polynomially bounded integers. Its constants are too large to infer a practical speedup. The theorem gives a decision bit, without counts or witnesses.

The standalone file verifies the arithmetic certificate and the time schedule. The separate 1,895-module competition source proves the full signed word RAM statement with the earlier machine construction.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
