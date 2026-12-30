# Thermodynamically indistinguishable Ising rings and a sign-definite three-site test

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/magnet.pdf) · [Review](review.md) · [Lean](../../formal/Magnet.lean)

Two arrangements of strong and weak bonds around 12 spins have identical bulk thermodynamics. We showed how to tell them apart at any positive finite temperature. Turn on a uniform field and compare spins three places apart.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py magnet` and `lean formal/Magnet.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The code checked 8,184 bond words and 8,192 spin configurations for the last pair. At one setting the three-step correlations were about −0.0283 and +0.0258. A separate exact calculation repeated the pattern four times.

This is an exact classical Ising model. The order of bonds is fixed, the field is uniform and pair measurements are averaged around the ring. A small field can give a signal too weak to resolve experimentally.

Checks the 40-term correlation factorization and two identities used for repeated rings. The minimality enumeration and infinite-length argument are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
