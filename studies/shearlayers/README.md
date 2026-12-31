# One polarized shear wave identifies an ordered stack of ideal splitters

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/shearlayers.pdf) · [Review](review.md) · [Lean](../../formal/Shearlayers.lean)

An aligned first layer can be invisible. After removing that ambiguity and combining equivalent neighbors, seven frequencies suffice when the total delay is at most seven ticks on a known grid. No six fixed in advance can guarantee recovery.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py shearlayers` and `lean formal/Shearlayers.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 placement.py && python3 shear_noise.py && uv run --python 3.12 shear_stack.py
```

Exact arithmetic recovered four stacks from seven measurements. We tried two irregular sets of six, including a tight cluster. At the six selected channels both stacks agreed to within 4 parts in 100 trillion. At another frequency their lines were orthogonal.

A known incoming direction, exact complex measurements, lossless layers and a known delay grid for the seven-sample result. A separate bound covers other delays. The data do not locate physical interfaces and nearly aligned layers can be invisible in noise.

Checks the layer transformations, source cancellation, the symmetric example and the general intensity identities. The polynomial factorization and identifiability proof are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
