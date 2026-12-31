# Sharp mixed-event entropy bounds with hidden jumps between detections

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/dissipation.pdf) · [Review](review.md) · [Lean](../../formal/Dissipation.lean)

Maier, Kunz and Seifert proposed a rule to add up signs that time runs forward without overcounting. A pair of state visits counts in full. A pair with a recorded switch counts half. They proved a special case. We prove the rule however many changes stay hidden.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py dissipation` and `lean formal/Dissipation.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Two calculations agreed on 500 networks. One computed the chances of hitting each sensor. The other summed over paths by eliminating the hidden states one at a time.

Finite stationary Markov networks with a reverse for each jump. The result bounds an entropy production rate. Turning that into heat takes extra physical assumptions. The bound uses ideal or correctly reconstructed detection statistics. It does not repair missing observations by itself.

Checks the finite bilinear identity for rational matrix data, the reverse-pair and energy expansions, and the final combination of bounds. The probability proof is written out.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
