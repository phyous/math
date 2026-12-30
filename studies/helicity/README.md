# Magnetic handedness from a single viewing cone in internally rotating synchrotron slabs

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/helicity.pdf) · [Review](review.md) · [Lean](../../formal/Helicity.lean)

We found two magnetic fields that twist in opposite directions yet give identical polarized radio light at every wavelength and viewing angle. For a simple class of fields we proved exactly when this ambiguity appears.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py helicity` and `lean formal/Helicity.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Reversing the loop gave the same polarized signal at nine directions and five frequencies to better than one part in 100 billion in normalized units. A small added field that opened the curve gave a clear difference. A separate example preserves even the field at both faces.

Idealized uniform emitting slabs with internal Faraday rotation. The theorem uses exact linear polarization. Real radio sources can have extra structure or additional observables.

Checks the two polarization combinations, the projection that rules out a missing arc and the algebra for the reversed loop. The full analytic proof is in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
