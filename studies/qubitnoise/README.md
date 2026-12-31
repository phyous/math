# Pure outputs and sharp violations of data processing for cumulant-based quantum Rényi scores

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/qubitnoise.pdf) · [Review](review.md) · [Lean](../../formal/Qubitnoise.lean)

One proposed score says yes. A random phase flip raises it from 0.93 to 1.80 for two nearly pure qubit states. The apparent increase can be arbitrarily large.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py qubitnoise` and `lean formal/Qubitnoise.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 balls.py && python3 challenge.py
```

A direct 108-digit matrix calculation checks both effects, complete and partial dephasing, amplitude damping and a measurement followed by state preparation.

The examples concern the cumulant-based scores of Meunson and Deesuwan. The gains grow without limit only as the allowed states approach purity. The classification treats one qubit.

Verifies determinant and projection identities and the rational inequalities in a finite example. The spectral and asymptotic arguments are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
