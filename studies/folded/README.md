# Symbolic ranks and stable recursion for dihedral and projected multireference alignment

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/folded.pdf) · [Review](review.md) · [Lean](../../formal/Folded.lean)

A sensor that adds opposite sides of each shifted view can still recover a typical signal up to shift, reversal and one invisible alternating pattern. We prove two rank conjectures and give a decoder whose noise amplification can stay bounded as length grows.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py folded` and `lean formal/Folded.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 challenge.py
```

Direct full-rank tests through 2414 columns, a length-eight ambiguity, a reconstruction from folded spatial views and perturbed phase tests up to length 1024.

Generic rank holds for half-lengths divisible by four. The uniform noise bound uses lengths that are powers of two from 16 and independent uniform phases. It is local and its threshold is conservative. Spectral zeros can prevent recovery.

Checks a modular inverse for the four-frequency minor and two integer error-budget inequalities. The rank extension and probability arguments are on paper.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
