# Analytic excitation operators and finite-ring response in gapped quantum spin chains

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/bandflow.pdf) · [Review](review.md) · [Lean](../../formal/Bandflow.lean)

In a translation-invariant finite-range spin chain with a simple uniform gap on all large rings, one can vary momentum and small exponentially decaying translation-invariant interactions analytically on a common domain for the excitation Hamiltonians. Away from the spectrum, ring Green functions recover the line response and all fixed derivatives with exponentially small error in length.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py bandflow` and `lean formal/Bandflow.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
uv run --python 3.12 check.py && uv run --python 3.12 challenge.py
```

The replay recovers mixed derivatives of a two-particle Green function and checks the chiral level pairing on spin-one rings of lengths six through ten.

The common domains use a choice of basis on the momentum cover. No accuracy is claimed for pointwise densities inside a continuum or for noisy input. No numerical coupling radius or ring threshold is given.

StudyBandflow.capped and reverse_capped verify the number-power inequalities in (11). The declarations translated, interior and seam check the integer exponents of the axial rotation. The operator domains, analytic comparison and asymptotic claims remain written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
