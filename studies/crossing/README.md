# Sharp local observability of vacuum continuation at a null face by proper-time tidal records

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/crossing.pdf) · [Review](review.md) · [Lean](../../formal/Crossing.lean)

Suppose a vacuum region has a C² continuation and a C¹ null edge. Two aligned tidal records per falling observer can test for smooth passage. The test requires a tube of observers. Four fixed axes work for all edge directions.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py crossing` and `lean formal/Crossing.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Checks 1,288 four-axis lists, 25 exact derivative-word rank tests, 1,200 orientations, 150 constraint symmetries, 150 plane-wave coordinate changes and 316 erasure masks, including ambiguity below threshold.

The test assumes a C² background continuation, a C¹ null face and ideal measurements at every derivative order for a continuum of observers. It has not decided whether the exceptional path in OpenAI’s collapse example is smooth.

Verifies the four-axis kernel, flux and constraint identities over rationals and the sharp count arithmetic over natural numbers.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
