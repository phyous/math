# How much irreversibility can we detect when a sensor misses steps?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#dissipation) · [Full paper](../../docs/papers/dissipation.pdf) · [Source](../../studies/dissipation/paper.md) · [Lean](../../formal/Dissipation.lean)

**58 · Nonequilibrium physics · Significant · 14/20** · Research draft awaiting independent review

Play a recording of a tiny machine backwards. If you can tell which way time runs, the machine is producing entropy. A sensor might record a particular stop, a switch between stops, or both. A switch can end one interval and start the next. Counting both intervals in full can overstate the evidence. A sensor that clicks at a switch without saying which way it went still records a switch, so its readings count half. In a simple three-stop example, treating those clicks as stops would double the true rate.

## What we found

Maier, Kunz and Seifert proposed a rule to add up signs that time runs forward without overcounting. A pair of state visits counts in full. A pair with a recorded switch counts half. They proved a special case. We prove the rule however many changes stay hidden.

[Conjectured bound · C10](https://arxiv.org/pdf/2612.12007v1#page=16)

**Written proof · Examples only**

Two implementations compare hit probabilities on finite networks. The proof of the combined bound uses stationarity and the recorded-event model.

## Why it matters

Once the timing data are reliable, the rule gives a higher guaranteed minimum for the entropy production rate than giving every pair half weight. That matters when a hidden process would be hard to reconstruct.

**Potential impact 14/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 2/4

A conjectured rule lets researchers combine partial readings of irreversibility without counting evidence twice, even across hidden jumps. It assumes reliable sensors and a stationary network with a reverse transition for every jump.



## Connection to the release

Independent. We used time reversal, hitting probabilities and an exact entropy decomposition.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

We compute how likely a recorded visit is to come before and after each hidden jump. An exact identity writes the difference between the hidden entropy and the contribution from visit pairs as two nonnegative quantities. Examples show that none of the three weights can be raised universally.

Two calculations agreed on 500 networks. One computed the chances of hitting each sensor. The other summed over paths by eliminating the hidden states one at a time.

[Read the argument](../../studies/dissipation/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the finite bilinear identity for rational matrix data, the reverse-pair and energy expansions, and the final combination of bounds. The probability proof is written out.

* [Dissipation.lean](../../formal/Dissipation.lean) — `expansion`, `harmonic_identity`, `reverse_pair`, `dirichlet_edge`, `final_budget`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

Finite stationary Markov networks with a reverse for each jump. The result bounds an entropy production rate. Turning that into heat takes extra physical assumptions. The bound uses ideal or correctly reconstructed detection statistics. It does not repair missing observations by itself.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
