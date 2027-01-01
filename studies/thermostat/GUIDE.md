# Can 17 climate simulations recover the results of 16,384?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#thermostat) · [Full paper](../../docs/papers/thermostat.pdf) · [Source](../../studies/thermostat/paper.md) · [Lean](../../formal/Thermostat.lean)

**43 · Climate attribution · Significant · 14/20** · Research draft awaiting independent review

Only two pairs of gas switches interact before the threshold is applied. The final number has an interaction involving all fourteen switches. We prove how the required number of observations changes between these two kinds of output.

## What we found

In a 14-factor climate experiment, 17 annual temperature histories recover every factor’s share of warming above a threshold. Across three scenarios we checked all 49,152 combinations directly. The largest temperature difference was below five quadrillionths of a degree.

[Jansma, climate-model factor separation, §6 and equation (29)](https://arxiv.org/abs/2609.11948v1)

## Why it matters

A model can return the annual temperatures or just the accumulated heat above a threshold. Keeping the temperatures makes exact attribution possible with far fewer simulations.

**Potential impact 14/20** · Research 3/4 · Practice 3/4 · Advance 3/4 · Reach 2/4

Keeping annual temperatures cuts a climate attribution test from 16,384 runs to 17 per scenario. We checked all 49,152 runs across three scenarios. The saving depends on knowing which factors interact in this model.

An exact reconstruction cuts a published climate attribution benchmark to 17 trajectories and proves when even an adaptive method requires that many.

## Connection to the release

A graph records which gas pairs interact. Removing a leaf at a time shows why, at a particular response pattern, an unmeasured direction would change at least one factor’s share.

## Proof and calculations

Measure the baseline, every factor alone and two gas pairs. Reconstruct the annual temperatures first. Only then count the degrees above threshold and average marginal contributions.

Three scenarios, four thresholds and 49,152 control trajectories. A separate calculation uses rounded temperatures and exact rational attribution weights. The offline replay uses the saved outputs.

[Read the argument](../../studies/thermostat/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the row elimination argument for the pair interactions, slope identities, the hidden scalar response and a reconstruction identity over the rationals. The physical assumptions and numerical simulations are outside Lean.

* [Thermostat.lean](../../formal/Thermostat.lean) — `no_support`, `punctured_independence`, `slope`, `disjoint_column`, `incident_column`, `hidden_peak`, `disjoint_blocks`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The proof uses prescribed concentrations, fixed dynamics and specified gas overlaps. The lower bound applies to a class of unknown temperature responses. Full knowledge of the underlying equations can change the query count.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
