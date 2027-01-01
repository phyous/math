# Joint spectral convergence of spin rings and second-order convergence of spectral edges

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/splice.pdf) · [Review](review.md) · [Lean](../../formal/Splice.lean)

In a translation-invariant finite-range spin chain with a unique ground state and a uniform gap on all large rings, the ring and infinite-chain spectra match both ways at bounded energy. Energy and momentum errors are at most of order one over the length. Persistent gap edges converge one power faster.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py splice` and `lean formal/Splice.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && python3 challenge.py
```

Direct checks cover sharp energy shifts, spin labels with a signed momentum penalty, 350,208 shifts of occupation patterns and 96 pairs of rings with specified cuts.

The bounds compare spectral points. They allow nearby momenta, do not match multiplicities and give no numerical error constant for a chosen ring size. The interaction must be translation invariant.

StudySplice.far and StudySplice.endpoint convert finite scalar moment bounds into existence of mass near an edge. The operator estimates, dynamics and passage to infinite volume remain written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
