# One recoil target, moving observers and the geometry of mass identification

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/darkwind.pdf) · [Review](review.md) · [Lean](../../formal/Darkwind.lean)

In an ideal experiment, different particle masses can look identical over a year of Earth’s orbit. We showed how including Earth’s daily spin can distinguish them, even if we don’t know how fast the particles are moving.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py darkwind` and `lean formal/Darkwind.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Nine synthetic measurements recover the mass, mean velocity and spread. A ten-part-per-million perturbation in one input moves a five-date mass estimate from 100 to 101.33 GeV. A low-energy cutoff hides a whole range of velocities.

A hypothetical particle, a stationary velocity distribution, a single nuclear target and complete noiseless recoil spectra. A realistic low-energy cutoff can hide an entire range of velocities. No detection is claimed.

Checks the mass-sensitive combination, the ambiguity on a sphere and the algebra needed to recover the velocity spread. The geometric and analytic proofs are in the paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
