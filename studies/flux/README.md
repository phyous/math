# A signed longitudinal continuation test, singular-time costs and the radial spectrum at Type I collapse

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/flux.pdf) · [Review](review.md) · [Lean](../../formal/Flux.lean)

After an initial correction, a signed average of cubed velocity differences below 0.2 in the stated units guarantees one more diffusion time of smooth flow. Only one separation distance is needed.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py flux` and `lean formal/Flux.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Rational bounds certify both thresholds. Exact Fourier calculations compare differentiated energies and all six cubic contributions on 48 overlapping field pairs.

The test is sufficient and requires unforced whole-space flow, directional averaging and a full-space integral. It leaves open whether singularities occur. The repeating example relies on unverified profile tracking from OpenAI's Paper V.

Ten proofs check pieces of the energy and angular balances, the strain bound, a coefficient estimate and the lifespan maximization.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
