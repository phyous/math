# Exact current regions and minimum barrier settings for stochastic pumps

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/pump.pdf) · [Review](review.md) · [Lean](../../formal/Pump.lean)

We found an exact count from the wiring diagram. A pump with four states all connected to one another needs two preprogrammed barrier settings. Lock the three links to one hub and it needs three. The rule works for networks of any size.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py pump` and `lean formal/Pump.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

Exact ranks for 65,712 binary programs agree with the formula. Separate simulations of the changing probabilities test a triangle, a four-state pump and the effect of three locked barriers.

The model describes mean probability currents in a Markov network. The count guarantees small currents in every allowed direction. The full amplitude region assumes unrestricted rates.

Checks the three-state current identity, a full-rank four-state design and three-point recovery. The network theorem and dynamic reachability proof are separate.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
