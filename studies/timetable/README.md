# Exact periodic timetabling at bounded vertex cover and tree-depth

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/timetable.pdf) · [Review](review.md) · [Lean](../../formal/Timetable.lean)

If a fixed number of arrivals or departures touch every timing rule, the best timetable can be found in polynomial time, even with a very long repeat period. This answers a question that Lindner and Reisch left open in 2022.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py timetable` and `lean formal/Timetable.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 crosscheck.py
```

Two solvers agreed with exhaustive enumeration on 480 examples. A second check allowed half-ticks and fractional costs on 95 more networks. The large-period test used 102 events with a repeat period over a quadrillion ticks.

One common repeat period. The exponent grows with the network structure, so a large network with many independent timing constraints can still be hard. The matching lower bounds assume a standard hypothesis about computation. We have not shown a speedup on a real railway network.

Checks the modular intervals that enforce allowed timing choices and the total search budget at each tree depth. That budget allows one more step per link than the sharp bound now proved in the paper, so it is still valid. The algorithm and conditional complexity proof are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
