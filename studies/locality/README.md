# Sharp intrinsic locality and the exact duration of the three-edge path game

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/locality.pdf) · [Review](review.md) · [Lean](../../formal/Locality.lean)

A strategy to win in five claims may need 133 available sites, even though no play uses more than five friendly marks. We find the exact worst-case size for every deadline. For the game of completing a three-edge path, we also find the fastest forced win on every finite graph.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py locality` and `lean formal/Locality.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Direct play agrees with the path formula on 996 small connected graphs and ten larger cycles with a pendant edge. Independent finite checks cover the 133-site strategy, every single-site deletion, and the first impossible distances at five slack values. The four-site construction passed 3,968 defensive checks.

The deadline counts the winning player’s turns. Exact support-size examples allow goal sizes to grow with the deadline. For four-site goals the upper and lower bounds on logarithmic size have a remaining factor of order d / log d.

Twelve declarations prove the comparison budget and sharp upper and lower estimates for binary cut searches, plus the arithmetic for the support-size recurrence. They do not formalize the whole game argument.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
