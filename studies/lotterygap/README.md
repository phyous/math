# A strict revenue gap between randomized and deterministic dominant-strategy auctions for two buyers and two uniform goods

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/lotterygap.pdf) · [Review](review.md) · [Lean](../../formal/Lotterygap.lean)

Yes. With two buyers and two goods, deterministic truthful revenue is below 0.877275458. A published lottery mechanism earns at least 0.87734522167. The upper bound even allows different rules for the two buyers.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py lotterygap` and `lean formal/Lotterygap.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && python3 challenge.py
```

Checks 576 rival cells in exact arithmetic, 840 direct menu comparisons and 2,000 polynomial coefficients. A separate replay reproduced Sun's lower bound.

Values are additive and independent uniform on the unit interval, with unsold goods allowed. Truthfulness and participation average over the seller's randomization. The two exact optima remain unknown.

Proves the capacity inequality, discounted menu identity, two interpolation formulas, exact ordered scan and strict numerical gap.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
