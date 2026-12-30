# All hypercubes in the maximal single-vertex origami flip graph

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/origami.pdf) · [Review](review.md) · [Lean](../../formal/Origami.lean)

For 12 equally spaced creases meeting at a point, we found exactly 12 ways to choose seven independent switches. Each gives 128 valid fold patterns. An eighth switch is impossible. We proved the count for every even number of creases from six up.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py origami` and `lean formal/Origami.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The checker ignores the face labels and counts the cubes directly for six through twelve creases. A four-crease sheet has 24 three-dimensional cubes, showing why the general formula starts at six.

A switch reverses the folds on either side of a face. The graph describes legal flat fold assignments, with no claim that a mechanism can travel between them under load.

Proves the dimension bound and necessary conditions for equality from the parity and width of an arbitrary list of crease blocks. The graph and geometric arguments are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
