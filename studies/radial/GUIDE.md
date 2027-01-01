# Can a tiny difference in demand change how hard a grid is to optimize?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#radial) · [Full paper](../../docs/papers/radial.pdf) · [Source](../../studies/radial/paper.md) · [Lean](../../formal/Radial.lean)

**76 · Power engineering · Significant · 13/20** · Research draft awaiting independent review

Every extra line gives a grid operator more choices of where to open a switch. The goal is to waste as little power as possible while keeping a single path to every customer. A surprising distinction appears even on a network without dead ends. The difference between allowing one demand level and allowing two can matter more than how far apart those two levels are.

## What we found

If every junction has at least two lines, identical demands let us optimize a radial grid exactly with a search controlled by the number of spare lines. Allow just two demand levels, however close, and the problem becomes hard in the worst case. We also found an efficient way to approximate the answer with few spare lines.

[Wallisch et al. · Outlook, section 5](https://arxiv.org/abs/2607.07600)

**Written proof · Examples only**

Enumeration checks small grid instances. The exact argument assumes equal demands and a topological restriction. Variable demands have a separate approximation guarantee.

## Why it matters

A 2026 study suggested counting how many spare lines operators can switch. We show when that count supports an exact algorithm and when a small error allowance changes what is feasible.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

Few spare lines support exact equal-demand optimization without dead ends and a separate approximation for variable demands. The approximation omits capacity limits and neither result tests a live grid.

Earlier work explains the unrestricted hardness result. The new proof distinguishes one load from any two, even for a single common line limit on networks without dead ends. It also gives an approximation scheme when lines have no imposed limits.

## Connection to the release

Independent of gln. We use integer flows, a bound on rounding error and a construction that encodes a list of choices with just two different demand levels.

## Proof and calculations

Compress long chains, then try which chains stay intact. Equal loads give a continuous run of integer choices on each remaining chain, so a standard flow algorithm finds the best split. With two loads we can use a pair of chains to exclude any unwanted choices. If a little error is allowed, we keep only the extreme choices in small groups and bound the loss.

A solver and literal enumeration agreed on 1,200 cases, including 416 infeasible ones. On one tree with four extra chains, a 10% tolerance kept 12,536 of 2,825,761 combinations. The loss rose by 0.12%. This comparison covers one choice of intact chains.

[Read the argument](../../studies/radial/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the spoke penalty and cancellation identities, the length of a two-demand detour, the endpoint variance calculation, the tag obstruction and the weighted label-copy argument. The algorithms and complexity comparisons are written proofs.

* [Radial.lean](../../formal/Radial.lean) — `layer`, `penalty`, `guard`, `variance`, `nonneg`, `equalCopies`, `shifted`, `profile_cost`, `profile_penalty`, `detour`, `round_cost`, `gap_bound`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

One power source, linear flow balance and squared-current losses. The exact method handles line limits. The approximation guarantee assumes no such limits. These are worst-case mathematical guarantees. We have not tested the method on an operating grid.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
