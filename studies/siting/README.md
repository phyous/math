# Coalition guarantees and a sharp efficiency tradeoff for lifted facility location

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/siting.pdf) · [Review](review.md) · [Lean](../../formal/Siting.lean)

In a rule for choosing two sites we cut the upper limit on one customer’s gain from lying from about 11.2 times to four. No group can all cut their trips by more than a factor of seven.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py siting` and `lean formal/Siting.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The replay tries 1,560,000 ordered changes of address on a line and a ring. It also finds a joint move that eliminates one trip entirely while giving the other participant only a modest saving.

The rule permits an extra access leg at each site and counts it as travel. The group bound protects at least one participant in every attempted joint deviation. It allows others to gain more.

Verifies the aggregate and individual inequalities behind the coalition bound for rational data. The metric argument and general lower bound are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review.
