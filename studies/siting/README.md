# Coalition guarantees and a sharp efficiency tradeoff for lifted facility location

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/siting.pdf) · [Review](review.md) · [Lean](../../formal/Siting.lean)

Fullerton, Hu and Plaxton gave a two-site rule where each site adds a last stretch of travel. We proved that a false address can cut your trip by at most a factor of four. Their limit was about 11.2. No group can all cut their trips by more than a factor of seven.

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py siting` and `lean formal/Siting.lean`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
python3 check.py
```

The replay tries 1,560,000 ordered changes of address on a line and a ring. It also finds a joint move that eliminates one trip entirely while giving the other participant only a modest saving.

The guarantees need the extra access leg at each site, which counts as travel. The authors of the original rule also conjecture that similar limits are possible without it, when people and sites share the same space. We do not settle that. We also do not know the best dependence on the number of sites. The group bound protects at least one participant in every attempted joint deviation. It allows others to gain more.

Verifies the aggregate and individual inequalities behind the coalition bound for rational data. The metric argument and general lower bound are written proofs.

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. We revised the paper on 31 December 2026 with help from Claude.
