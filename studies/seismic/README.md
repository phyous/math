# Earthquake energy inequality, time alignment and a finite-sample correction for reset scores

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/seismic.pdf) · [Review](review.md) · [Lean](../../formal/Seismic.lean)

An apparent warning sign flagged nearly 79 of the 80 largest earthquakes across four regions when we included each earthquake in its own score. Shuffling the earthquakes and recalculating the scores gave almost the same result.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py seismic` and `lean formal/Seismic.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
c++ -std=c++17 -O3 -fPIC -shared scores.cpp -o scores.so && uv run --python 3.12 check.py && uv run --python 3.12 regions.py && uv run --python 3.12 challenge.py events.csv && python3 exchange.py
```

Replays both alignments on 87,986 earthquakes in eight regions, simulates independent magnitudes, shuffles and recomputes the scores, and checks all 5,040 orderings of seven marks.

The public reset program reports scores that include the current event. We could not establish which processing produced the published figures. This study gives no operational earthquake warning.

Checks how a large new energy changes the Gini index, the seven-event transition, and the counting bounds for comparisons grouped by exchange of histories. The chronology argument and the catalog analysis are outside Lean.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
