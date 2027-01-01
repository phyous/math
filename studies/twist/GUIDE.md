# How long can a ring of clocks remember a wave?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#twist) · [Full paper](../../docs/papers/twist.pdf) · [Source](../../studies/twist/paper.md) · [Lean](../../formal/Twist.lean)

**151 · Nonlinear dynamics · Minor · 9/20** · Research draft awaiting independent review

Imagine a ring of clocks where each one ticks a little later than the last. The delays add up to one full turn. Break a link and the ends start to catch up. Even if you reconnect just before the ends are half a turn apart, the remaining motion can still erase the wave.

## What we found

A wave of timing differences runs once around a ring of coupled clocks. Break a link and the wave starts to unwind. For large rings we proved that the last chance to restore it comes about three quarters of a coupling time before the ends are half a turn apart.

**Written proof · Numerical test**

Reconnection tests check individual switching times. The transition statement concerns the specified coupled equations and a limit of large rings.

## Why it matters

Two repairs made on the same side of the apparent halfway mark can leave different waves. The formula predicts the change and gives a test for simulators of coupled oscillators.

**Potential impact 9/20** · Research 2/4 · Practice 1/4 · Advance 2/4 · Reach 1/4

A timing correction of three quarters of a coupling time can reverse a prediction about a reconnected ring. Identical oscillators and a single coupling law limit its use in real networks.



## Connection to the release

Independent. We used heat diffusion, a localized unstable mode and estimates for nonlinear differential equations.

## Proof and calculations

A comparison estimate shows there is exactly one dividing time for each winding change in large rings. Projecting the motion near the broken link onto a growing disturbance reveals the three-quarter correction.

We restored the connection in the original clock equations for four transitions on rings of 64 to 512 clocks. On a 512-clock ring with one turn, the advance was 0.7499877 coupling times. The answer changes on either side of that threshold.

[Read the argument](../../studies/twist/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the local mode equation, weighted sums, advance coefficient and cone arithmetic. The nonlinear dynamics and limit arguments use written proofs.

* [Twist.lean](../../formal/Twist.lean) — `mode`, `localProfile`, `geometric`, `advance`, `cone`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The proof concerns sufficiently large rings of identical oscillators with nearest-neighbor sine coupling and a fixed initial winding. It does not give a grid safety limit.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
