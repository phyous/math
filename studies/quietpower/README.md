# Sharp temperature-resolved Fano bounds and the onset of sub-Poissonian power in coherent thermoelectrics

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/quietpower.pdf) · [Review](review.md) · [Lean](../../formal/Quietpower.lean)

At a hot-to-cold temperature ratio of 2.1, an ideal electron heat engine can beat the noise of independent arrivals only below 0.03211 percent of its unrestricted maximum power.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py quietpower` and `lean formal/Quietpower.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Rational bisection encloses the noise floor and rational series bound the available power. Separate computations check 14,966 finite filters, reverse currents, two narrow energy windows and direct integration of a working filter.

The model has two reservoirs, independent fermions and arbitrary elastic filters over the full energy line. The optimal filters can be limiting designs. No device measurements are claimed.

Checks the local noise identity, summation of a supporting line with signed currents, a fixed-current comparison and the algebra of the cutoff bracket.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
