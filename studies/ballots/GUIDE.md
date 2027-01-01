# Can approval counts alone guarantee fair funding for every winning seat?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#ballots) · [Full paper](../../docs/papers/ballots.pdf) · [Source](../../studies/ballots/paper.md) · [Lean](../../formal/Ballots.lean)

**14 · Social choice theory · Significant · 14/20** · Research draft awaiting independent review

We prove a conjecture of Peters and Skowron and find the exact best guarantee for two seats and every odd size. With two seats the full ballots always allow an efficient committee meeting the original budget test.

## What we found

No rule that scores committees only by how many winners each voter approves can always meet the equal-budget test. With 21 seats, even the best such rule can leave a losing candidate’s supporters with nearly 11 seats’ worth of unspent funds.

[Committee scores · Peters and Skowron](https://arxiv.org/abs/1911.11747v3)

[Proportionality and the Limits of Welfarism · Peters and Skowron](https://arxiv.org/abs/1911.11747v3)

**Written proof · Exact certificate**

The finite design in challenge.py supplies the two-seat obstruction. The argument relating equal score vectors to all possible voting rules and the general odd-seat bound are on paper.

## Why it matters

Two voters with one representative each may be sharing one seat or paying for two different seats. Counting representatives loses that distinction.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

The proof rules out a whole class of voting rules for the equal-budget test. It tells designers how much even the best rule loses for pairs and odd committee sizes. Larger even sizes remain open.

Resolves the unconditional welfarism conjecture and determines the optimal loss at every odd size and at two seats.

## Connection to the release

A minimum cut identifies voters who have spent their whole budget. That cut yields a score whose reward for the jth approved winner is one over the square root of j.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Start with the score’s favorite list of counts in a finite family. Build ballots that realize it in a committee that cannot be funded, while all fundable alternatives stay in the same family.

Reconstructs opposing two-seat examples and checks all 153 pairs per election. Tests 14,674 competitor patterns through 22 seats and verifies 78 local maxima among 1,392 committees.

[Read the argument](../../studies/ballots/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Proves the maximum argument, exchange and residual inequalities, both score comparisons for the two-seat proof and two further budget bounds. The election constructions and flow argument remain on paper.

* [Ballots.lean](../../formal/Ballots.lean) — `highest`, `conserved`, `bipartite`, `concentrated`, `envelope`, `replace`, `pareto`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

All committees tied for top score must satisfy the guarantee. The exact factor for even sizes from four up remains open, as does the general question of combining Pareto efficiency with the budget test.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
