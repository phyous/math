# Sharp profile counts and a conditioning limit for transit Doppler shadows

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/shadow.pdf) · [Review](review.md) · [Lean](../../formal/Shadow.lean)

In our model, seven perfect spectra can distinguish three opaque bands from any translucent alternative. Yet two masks that differ by nearly half the opacity on average change the signal by less than one part in ten billion over the tested patch.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py shadow` and `lean formal/Shadow.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py && uv run --python 3.12 recheck.py && uv run --python 3.12 shadow_error.py
```

Across a patch of the star the masks differ in opacity by 48% of the full scale on average. Their missing light differs by less than 54 parts per trillion of the first mask’s signal. Exact bounds cover the whole interval. We checked 2,417 positions by a second integration method.

Assumes rigid rotation, a known brightness law and fully visible masks on one side of the star. The near-match is a constructed example over a range of positions. No ring detection is claimed.

Checks identities and coefficient margins in the original calculation through order seven. The unlimited count and error exponents are proved in the manuscript.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
