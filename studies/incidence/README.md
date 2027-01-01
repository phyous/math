# Affine donor bounds and random exposure for the ideal contingency-table chain

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/incidence.pdf) · [Review](review.md) · [Lean](../../formal/Incidence.lean)

For a walk on partial contingency tables, tracking the rows still available cuts a relaxation bound from 6400 d¹¹ to 102.4 d¹¹ at the same cutoff. The exponent was known. Here d is ten plus the product of the two side lengths each increased by one.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py incidence` and `lean formal/Incidence.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Exact elimination checks 4,340 inequalities on seven chains. A second computation checks all 28 coefficients in the polynomial proof and rejects two false simplifications.

This is an ideal auxiliary chain. The earlier literature already implies the eleventh power at this cutoff. Neither the bound nor the tests give the runtime of a complete sampler.

The complete Lean submission proves 154.521484 d¹¹ and the first shape bound. Section 8 gives a separate mathematical proof, with integer checks, of 102.4 d¹¹.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
