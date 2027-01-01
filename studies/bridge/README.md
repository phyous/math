# Excursions, exit angles and uniform absorption asymptotics for Henyey–Greenstein flights

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/bridge.pdf) · [Review](review.md) · [Lean](../../formal/Bridge.lean)

In a uniform scattering medium, a common shortcut predicts too little reflected light overall but too much at a distant detector. For fixed positive absorption the overestimate grows exponentially with distance. We prove the return law that explains the reversal.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py bridge` and `lean formal/Bridge.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
c++ -O3 -std=c++17 paths.cpp -o paths && python3 check.py && python3 challenge.py && uv run --python 3.12 transport.py
```

Compares three samplers with an independent calculation of return probabilities through 5,000 flights. A separate angular solver checks the exit directions and absorption constants.

The model uses exponential flight lengths in a homogeneous half-space. It excludes internal reflection and does not cover a simultaneous limit toward perfectly forward scattering. The numerical estimates become noisy at high anisotropy.

Five statements verify the cyclic cut criterion and uniqueness, a reciprocal weighting identity, removal of one exponential factor and the paired covariance sign for rational inputs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
