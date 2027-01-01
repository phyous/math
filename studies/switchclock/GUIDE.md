# Can two classical clocks keep better time by reacting to each other?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#switchclock) · [Full paper](../../docs/papers/switchclock.pdf) · [Source](../../studies/switchclock/paper.md) · [Lean](../../formal/Switchclock.lean)

**102 · Stochastic clocks · Significant · 13/20** · Research draft awaiting independent review

Even when both readouts remember all past state information they need, feedback helps. With the upper rate set to five times the number of clocks, the shortfall from twice the array size grows like the cube root of the size under feedback and the square root at fixed rates.

## What we found

Yes. Counting every flip equally, two clocks reach a precision rate of 2.507 by adjusting their return speed after each jump. Even the best fixed settings and fixed counting weights reach only 2.414.

[Source question · clock feedback](https://arxiv.org/abs/2603.04556)

**Written proof · Exact certificate**

The small generator can be verified exactly. The comparison with every fixed choice also needs the optimization argument and assumes free instantaneous switching.

## Why it matters

A proposed distinction between classical and quantum clocks depended on whether feedback could ever help the classical ones. Different control limits in the two directions suffice for a gain.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

An explicit two-bit policy raises precision from at most 2.415 to over 2.507, and convex optimization supplies array policies. The gain assumes every flip observed with instant costless switching.

A classical feedback protocol beats the best fixed clock even with optimized counting. This changes the interpretation of the proposed test for a quantum advantage.

## Connection to the release

The clock uncertainty relation gives the best readout. Convexity, an exchange inequality and a variational limit give the optimal switching dynamics and their leading precision loss.

## Proof and calculations

Stationary flow reduces all feedback laws to a choice of how often each number of clocks is up. Balancing fewer available upward flips against fluctuations in the total jump rate gives an Airy eigenvalue problem.

A four-state generator check uses exact fractions. A separate dynamic program and stationary calculation test arrays with up to 32,768 bits.

[Read the argument](../../studies/switchclock/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the two-clock arithmetic, a bound for one clock, the energy identity and the polynomial comparison of unequal fixed rates.

* [Switchclock.lean](../../formal/Switchclock.lean) — `two_clock`, `single_clock`, `local_energy`, `pair_derivative`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The controller sees every flip and switches instantly without an energy charge. The scaling result assumes a growing range of allowed rates and concerns the shortfall. The fractional gain in precision tends to zero.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
