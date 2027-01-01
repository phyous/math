# Can 17 climate simulations recover the results of 16,384?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#thermostat) · [Full paper](../../docs/papers/thermostat.pdf) · [Source](../../studies/thermostat/paper.md) · [Lean](../../formal/Thermostat.lean)

**134 · Climate attribution · Minor · 9/20** · Research draft awaiting independent review

Only two pairs of gas switches interact before the threshold is applied. The final number has an interaction involving all fourteen switches. We prove how the required number of observations changes between these two kinds of output.

## What we found

Seventeen annual temperature histories suffice to recover all fourteen attribution shares in a specified climate model. The shortcut depends on how this version of the simulator combines the inputs before applying a threshold.

[Jansma, climate-model factor separation, §6 and equation (29)](https://arxiv.org/abs/2609.11948v1)

**Written proof · Data replay**

A fresh simulation covered 49,152 controls. The offline replay checks 17 fitted trajectories against 17 disjoint archived probes per scenario. The lower bound assumes access only through simulator queries.

## Why it matters

A model can return the annual temperatures or just the accumulated heat above a threshold. Keeping the temperatures makes exact attribution possible with far fewer simulations.

**Potential impact 9/20** · Research 2/4 · Practice 2/4 · Advance 2/4 · Reach 1/4

Keeping annual outputs cuts the cost of this particular threshold calculation. Factorial designs already exploit low interaction order. The saving uses a known response structure and gives no general speedup for climate attribution.

An exact reconstruction cuts a published climate attribution benchmark to 17 trajectories and proves when even an adaptive method requires that many.

## Connection to the release

A graph records which gas pairs interact. Removing a leaf at a time shows why, at a particular response pattern, an unmeasured direction would change at least one factor’s share.

[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)

## Proof and calculations

Measure the baseline, every factor alone and two gas pairs. Reconstruct the annual temperatures first. Only then count the degrees above threshold and average marginal contributions.

The offline check reconstructs the attributions from 17 saved trajectories per scenario. A separate full run tested 49,152 direct simulations across three scenarios. The largest annual difference was below five quadrillionths of a degree.

[Read the argument](../../studies/thermostat/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Checks the row elimination argument for the pair interactions, slope identities, the hidden scalar response and a reconstruction identity over the rationals. The physical assumptions and numerical simulations are outside Lean.

* [Thermostat.lean](../../formal/Thermostat.lean) — `no_support`, `punctured_independence`, `slope`, `disjoint_column`, `incident_column`, `hidden_peak`, `disjoint_blocks`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The proof uses prescribed concentrations, fixed dynamics and specified gas overlaps. The lower bound applies to a class of unknown temperature responses. Full knowledge of the underlying equations can change the query count.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
