# How much can a customer save by falsely reporting where they live?

[Collection](../../README.md) · [Plain-English explanation](https://phyous.github.io/math/#siting) · [Full paper](../../docs/papers/siting.pdf) · [Source](../../studies/siting/paper.md) · [Lean](../../formal/Siting.lean)

**100 · Mechanism design · Significant · 13/20** · Research draft awaiting independent review

Suppose a city picks sites by asking people where they live. If it tries too hard to minimize total travel, someone can benefit a lot by giving a false address. Fullerton, Hu and Plaxton showed in 2025 that adding a last stretch of travel at each site bounds that temptation for two sites on a line. We sharpen their bound and extend it to any number of sites, any way of measuring distance and groups who lie together. The closer the planner gets to the lowest total mileage, the bigger the worst incentive to lie becomes.

## What we found

Fullerton, Hu and Plaxton gave a two-site rule where each site adds a last stretch of travel. We proved that a false address can cut your trip by at most a factor of four. Their limit was about 11.2. No group can all cut their trips by more than a factor of seven.

**Written proof · Examples only**

Exhaustive address changes on selected grids illustrate the bound. The incentive proof assumes the extra leg of travel in the stated two-facility model.

## Why it matters

A planner can choose how close to minimum total travel to aim. We proved that as the allowed excess shrinks, the worst possible incentive to lie grows inversely with it, for a fixed number of sites.

**Potential impact 13/20** · Research 3/4 · Practice 1/4 · Advance 3/4 · Reach 1/4

The sharp efficiency tradeoff includes coalition guarantees and cuts a two-site bound to four. Charging an extra access leg is essential to this model.



## Connection to the release

Independent of the proposed math release. We use metric inequalities and counting weighted assignments.

## Proof and calculations

Compare customers using the same site. Even after a coordinated change of addresses, at least one of the sites receiving those customers has as much demand as it had on the submitted reports. Its average travel bounds the saving of one participant. A second example, with many people in one place, forces large gains if the planner insists on nearly optimal travel.

The replay tries 1,560,000 ordered changes of address on a line and a ring. It also finds a joint move that eliminates one trip entirely while giving the other participant only a modest saving.

[Read the argument](../../studies/siting/paper.md) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

Verifies the aggregate and individual inequalities behind the coalition bound for rational data. The metric argument and general lower bound are written proofs.

* [Siting.lean](../../formal/Siting.lean) — `collective`, `member`

[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

The guarantees need the extra access leg at each site, which counts as travel. The authors of the original rule also conjecture that similar limits are possible without it, when people and sites share the same space. We do not settle that. We also do not know the best dependence on the number of sites. The group bound protects at least one participant in every attempted joint deviation. It allows others to gain more.

Independent review of the argument, evidence and priority is pending.

[Read the adversarial review](review.md)
