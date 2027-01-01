# Upper-octave energy and optimal spectral error through a Type I Navier–Stokes event

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/mesh.pdf) · [Review](review.md) · [Lean](../../formal/Mesh.lean)

If the true flow develops a singularity with the stated growth bound, a sharp spectral simulation must put energy into its highest octave on every fixed window of grid time, even after the event. The energy integral scales as the inverse cube of the cutoff in those shrinking windows.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py mesh` and `lean formal/Mesh.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Three exact seventh-order calculations compare two forms of advection and check velocity scaling, energy balance and transfer into the octave. A rational certificate passes 17 of 25 upper enclosures for three interacting shears.

These are conditional singularity signatures for fixed data, viscosity and time. The general test treats exact convolution. A separate proof covers sufficiently high Taylor orders with small time steps on the periodic cube. A large measured signal alone proves no singularity.

Ten proofs check the Fourier support calculation, projection, test discriminant, energy inequalities and propagation of residuals. They do not formalize the compactness or regularity arguments.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
