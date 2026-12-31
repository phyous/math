# A sharp limit on Gaussian timing jitter for exact uniform mixing on long quantum paths

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/clockwalk.pdf) · [Review](review.md) · [Lean](../../formal/Clockwalk.lean)

On many long chains, choosing when to look can give a quantum particle exactly equal odds at every site. We found a clock-error limit near 0.485 in the model’s time units. Above it no choice of times gives exactly equal odds. The odds can still be nearly equal.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py clockwalk` and `lean formal/Clockwalk.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Two exact polynomial tests put the limiting standard deviation between 0.484846237 and 0.484846238. At 322 sites we separately verified a conservative finite guarantee using 1,008 choices of modes. A shortcut left 16 zero or repeated columns in a test that requires every remaining column to be distinct and nonzero.

Independent Gaussian timing errors of known size in an ideal chain. The limit concerns exactly equal odds, and a coarse measurement would see no change there. The upper bound holds for every sufficiently long chain. We prove attainability below it for many growing families, including chains with one fewer site than a prime or a power of two.

Checks both sides of the nine-decimal bracket using integer polynomials, the phase identity, the rounding correction and two finite coverage counts. The limiting theorem is a written proof.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
