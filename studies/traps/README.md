# Optimal detector covers for fractional walks with restarts and a fixed response budget

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/traps.pdf) · [Review](review.md) · [Lean](../../formal/Traps.lean)

On an eight-by-four grid with wraparound edges, eight of 35,960 layouts win for every jump pattern in our model. Put detectors on one color of a checkerboard so each square of the other color touches exactly one detector.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py traps` and `lean formal/Traps.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

All 35,960 placements on an 8-by-4 grid were checked. There are eight winners. On a 5-by-5 grid with the same four sensors the preferred layout changes with jump length, as confirmed by all 12,650 choices.

The theorem needs a uniform start, a regular graph and one detector for every 2d sites, where d is the number of neighbors of a site. We chose that density because the method gives an exact answer there. At a different density on a five-by-five grid the best layout changes with jump length. The result for every deadline covers ordinary steps only.

Verifies the polynomial gap and degree-count identities. The energy bound, coverage argument and interval comparisons are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
