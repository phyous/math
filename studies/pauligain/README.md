# Sharp Haar fidelity estimation with binary Pauli measurements and the physical certificate slope

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/pauligain.pdf) · [Review](review.md) · [Lean](../../formal/Pauligain.lean)

For a typical random target, fixed-accuracy fidelity estimation needs about the dimension divided by its logarithm in binary Pauli tests, up to constant factors. At very high precision the logarithmic saving disappears.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py pauligain` and `lean formal/Pauligain.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py && uv run --python 3.12 --with numpy==2.6.0 python check.py --gates
```

Two calculations check a sign that reverses between random states and channels, including all 12 unordered odd quadruples through degree 12 in a commuting example. A numerical experiment compares certificates for 64 simulated gates.

The targets are known Haar states or Haar gates, and only one product sign is returned per copy. The proof allows unrestricted classical computation and does not give a matching lower bound when the experimenter sees all individual qubit outcomes.

Checks the leading cycle budgets, finite weighted cancellation, double-factorial and fourth-power inequalities, spectral trimming on rational lists and the pair separation arithmetic.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
