# Math in the Wild

**[Browse the illustrated collection](https://phyous.github.io/math/)** · [Collected papers · PDF](https://phyous.github.io/math/papers/collection.pdf) · [Lean index](formal/README.md) · [Reproduce the results](#reproduce-the-results)

When should a telescope look for a planet? How far apart can you put antennas if one might break? What do gravitational waves carry away from a black hole’s orbit?

These **18 mathematical studies and one observing report** bring together work by Philip Youssef with AI assistance. Each study has a full manuscript, its supporting calculations and a description of what Lean checked. The black hole paper contains two related results. The Roman telescope report covers follow-up candidates.

> **Research drafts.** We checked the arguments and computations within the project. Independent review of correctness and novelty is still pending. The [Lean files](formal/README.md) prove specific statements. Each guide explains the limits of that proof.

## What came from the math release?

The [anonymous gln release](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean) includes proposed solutions to several long-standing problems. Some belong to the Langlands program, which connects questions about numbers to patterns in functions. Others, such as the claim about differential equations, have their own history.

We asked what would follow **if specific statements hold**. The [guide to the twelve connections](studies/source/APPLICATIONS.md) traces their assumptions to [six declarations](studies/source/README.md) in the release. Interpreting those statements in each scientific setting requires additional arguments. The release’s proofs are separate from the Lean files here. See [Andrew Sutherland’s verification tracker](https://math.mit.edu/~drew/gln/) for the external checks.

## Table of contents

Choose a field to open its explanation. The study numbers match the [printed collection](docs/papers/collection.pdf). This index groups the same studies by their connection to the release.

[Conditional claims (4)](#conditional-claims) · [Stronger estimates (4)](#stronger-estimates) · [Proposed equivalences (4)](#proposed-equivalences) · [Independent studies (6)](#independent-studies) · [Telescope observations (1)](#telescope-observations)

### Conditional claims

A specific hypothesis is needed for part of the result. The concrete examples and numerical checks can still be examined separately.

| Study and files | What we found and why it matters | How the release enters |
|:---|:---|:---|
| **[01 · Wave sensing](https://phyous.github.io/math/#echo)**<br><br>[Paper](docs/papers/echo.pdf) · [Proof](studies/echo/GUIDE.md) · [Lean](formal/Echo.lean) | In our model, 1,024 sensors all give the same reading. Compare two points on a diagonal at each site and we can tell all 1,024 wave patterns apart.<br><br>**Why it matters**<br>Engineers can use this test case to catch a sensor layout that loses information even when every sensor works. | The proposed link between waves and number theory would let us rule out any extra pattern at that frequency. The test on the 1,024 known patterns stands on its own.<br><br>[The eigenvalue ¼ correspondence](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37647-L37648) |
| **[06 · Quantum dynamics](https://phyous.github.io/math/#spin)**<br><br>[Paper](docs/papers/spin.pdf) · [Proof](studies/spin/GUIDE.md) · [Lean](formal/Spin.lean) | In a model of a quantum spin, parallel pulses need only two primes in the fractions that describe its motion. We turned one pulse sideways and found 9,587 more.<br><br>**Why it matters**<br>The exact calculation tells software authors where to look for a prime that first appears later than expected. | The release’s separate claim about differential equations would imply that new primes keep appearing forever. It is distinct from Langlands reciprocity.<br><br>[Grothendieck’s p-curvature conjecture](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L36044-L36058) |
| **[10 · Combinatorics](https://phyous.github.io/math/#ring)**<br><br>[Paper](docs/papers/ring.pdf) · [Proof](studies/ring/GUIDE.md) · [Lean](formal/Ring.lean) | On a circular board, two route counts leave remainders that always agree on odd versus even. Their signs agreed only 50.03% of the time in our test.<br><br>**Why it matters**<br>Counting points on curves gives a second way to check huge counts without listing all the routes. | The joint Sato–Tate claim would imply that all 64 sign patterns for six counts occur equally often in the long run.<br><br>[Joint Sato–Tate distribution](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37664-L37670) |
| **[17 · Statistical physics](https://phyous.github.io/math/#flight)**<br><br>[Paper](docs/papers/flight.pdf) · [Proof](studies/flight/GUIDE.md) · [Lean](formal/Flight.lean) | On certain curved surfaces, a particle that sometimes goes a very long way without turning can spread almost as fast as geometry allows. We calculated the delay caused by the turns.<br><br>**Why it matters**<br>The delay tells researchers when a snapshot of a simulation can still reveal the starting point. | Selberg’s proposed bound rules out slow patterns on these surfaces. We use it to predict the whole transition as the surfaces grow.<br><br>[Selberg’s eigenvalue conjecture](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L30998-L31006) |

### Stronger estimates

The example works on its own. Additional assumptions help predict what happens at a much larger scale.

| Study and files | What we found and why it matters | How the release enters |
|:---|:---|:---|
| **[07 · Cosmology](https://phyous.github.io/math/#sky)**<br><br>[Paper](docs/papers/sky.pdf) · [Proof](studies/sky/GUIDE.md) · [Lean](formal/Sky.lean) | In one simulated sky test, hiding which way a repeating cube faces drops the best possible accuracy from 56.73% to 50.03%. A coin flip gets 50%.<br><br>**Why it matters**<br>That score puts a ceiling on what an algorithm can learn from this single sky pattern. | The scores and cancellation use established math. Stronger Riemann hypotheses would bound how fast clues disappear at shorter wavelengths.<br><br>[Riemann hypotheses for automorphic functions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) |
| **[08 · Particle physics](https://phyous.github.io/math/#waves)**<br><br>[Paper](docs/papers/waves.pdf) · [Proof](studies/waves/GUIDE.md) · [Lean](formal/Waves.lean) | We found weights for 102 allowed directions in a simulated box that separate 25 angular patterns exactly.<br><br>**Why it matters**<br>The weights let researchers check whether their simulation is confusing two patterns of motion. | The concrete weights are exact arithmetic. Stronger Riemann hypotheses, through earlier work on points on spheres, give estimates for larger sets.<br><br>[Riemann hypotheses for automorphic functions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) |
| **[12 · Materials science](https://phyous.github.io/math/#cell)**<br><br>[Paper](docs/papers/cell.pdf) · [Proof](studies/cell/GUIDE.md) · [Lean](formal/Cell.lean) | We tested every list of up to five sizes between 400 and 450 building blocks. Five sizes fit 91.96% of our model shapes with at most 1% stretch. Four reach 87.27%.<br><br>**Why it matters**<br>A team can prepare five reusable simulation sizes to cover most of this set of shapes. | The list was checked directly. Ramanujan and Riemann bounds would tell us how many prime sizes are needed as the tolerance tightens.<br><br>[Ramanujan bounds and Riemann hypotheses](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37630-L37637) |
| **[13 · Quantum chaos](https://phyous.github.io/math/#cavity)**<br><br>[Paper](docs/papers/cavity.pdf) · [Proof](studies/cavity/GUIDE.md) · [Lean](formal/Cavity.lean) | All six waves passed a detector test individually at 790 locations. At 594 of those, a mixture chosen for that location fell below half the expected signal.<br><br>**Why it matters**<br>Testing one wave at a time can miss a detector’s blind spots. | The simulation stands alone. The high-frequency prediction needs uniform bounds on products of mathematical functions. Its link to the release is indirect.<br><br>[Bounds for products of waves](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22069-L22073) |

### Proposed equivalences

We argue that a particular error bound would imply a version of the Riemann hypothesis and vice versa. Testing finite cases leaves the infinite question open.

| Study and files | What we found and why it matters | How the release enters |
|:---|:---|:---|
| **[02 · Classical mechanics](https://phyous.github.io/math/#billiards)**<br><br>[Paper](docs/papers/billiards.pdf) · [Proof](studies/billiards/GUIDE.md) · [Lean](formal/Billiards.lean) | In a round room with two tiny exits, shifting one away from the opposite point by 38% of its width leaves about 13% fewer particles trapped at very late times.<br><br>**Why it matters**<br>The shift can help the last particles escape without widening the openings. It can slow escape early on. | The placement rule works independently. We propose that a sharper prediction for how many remain is equivalent to the Riemann hypothesis.<br><br>[Riemann hypothesis](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) |
| **[03 · Exoplanet surveys](https://phyous.github.io/math/#cadence)**<br><br>[Paper](docs/papers/cadence.pdf) · [Proof](studies/cadence/GUIDE.md) · [Lean](formal/Cadence.lean) | A planet can cross its star between telescope visits. In a model of short crossings, waiting 4 hours, then 8, then 12 ties for best among fixed schedules with three visits a day.<br><br>**Why it matters**<br>Uneven visits can catch planets that keep passing between photos. In a simulated year, varying the times each day worked even better. | The schedule stands on its own. A separate comparison between two repeating plans gives a proposed way to express a generalized Riemann hypothesis.<br><br>[Riemann hypotheses for even Dirichlet characters](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) |
| **[09 · Quantum optics](https://phyous.github.io/math/#photon)**<br><br>[Paper](docs/papers/photon.pdf) · [Proof](studies/photon/GUIDE.md) · [Lean](formal/Photon.lean) | Two sources with the same average photon count can trigger a detector 50% and 9% of the time. Measuring again at four times the frequency gives the best fixed pair in our model.<br><br>**Why it matters**<br>With each average accurate to 0.001 photon, the predicted click rate is within 2.46 percentage points. | The frequency choice stands alone. We propose that how fast an older formula improves with perfect readings can express the Riemann hypothesis.<br><br>[Riemann hypothesis](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) |
| **[14 · Discrete geometry](https://phyous.github.io/math/#paths)**<br><br>[Paper](docs/papers/paths.pdf) · [Proof](studies/paths/GUIDE.md) · [Lean](formal/Paths.lean) | One rule gives more grid paths at every size from 2 to 1,024. At size 10³⁵ the other leads by a factor greater than 10¹⁵⁰.<br><br>**Why it matters**<br>It is a concrete test of whether an apparently perfect numerical trend survives at larger scales. | The reversals stand alone. A bound on the size of the lead across a family of games would be equivalent to generalized Riemann hypotheses.<br><br>[Riemann hypotheses for Dirichlet functions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) |

### Independent studies

These studies use existing mathematics. The release inspired the search. None of its proposed theorems is needed for these arguments.

| Study and files | What we found and why it matters | How the release enters |
|:---|:---|:---|
| **[04 · Gravitational waves](https://phyous.github.io/math/#kerr)**<br><br>[Paper](docs/papers/kerr.pdf) · [Proof](studies/kerr/GUIDE.md) · [Lean](studies/kerr/formal) | We found a candidate formula for how the shape of an orbit around a spinning black hole affects one part of the angular momentum lost to gravitational waves.<br><br>**Why it matters**<br>A formula can tell us how this small correction changes as an orbit stretches, without having to calculate every term from scratch. | The release inspired the search. Both arguments use general relativity, series expansions and separate wave calculations. |
| **[05 · Signal processing](https://phyous.github.io/math/#antennas)**<br><br>[Paper](docs/papers/antennas.pdf) · [Proof](studies/antennas/GUIDE.md) · [Lean](formal/Antennas.lean) | Four layouts of 20 receivers cover every spacing from 1 to 72 after any one interior receiver fails. A published layout reached 66.<br><br>**Why it matters**<br>The longer span helped distinguish nearby signals in simulations, at the cost of a larger footprint. | The search uses integer distances and exhaustive enumeration. It needs no theorem from the release. |
| **[11 · Oceanography](https://phyous.github.io/math/#rossby)**<br><br>[Paper](docs/papers/rossby.pdf) · [Proof](studies/rossby/GUIDE.md) · [Lean](formal/Rossby.lean) | We estimated 21.54 million possible three-wave matches across a range of conditions in a model ocean. A computer counted 21.58 million.<br><br>**Why it matters**<br>One formula gives researchers a way to check huge searches for waves that could exchange energy. | The counting argument uses established mathematics and a known formula for when one trio matches. |
| **[15 · Quantum computing](https://phyous.github.io/math/#pulses)**<br><br>[Paper](docs/papers/pulses.pdf) · [Proof](studies/pulses/GUIDE.md) · [Lean](formal/Pulses.lean) | For a randomized test with certain calibration errors, quarter-turns need at most four pulses. A different family of rotations needs a fifth on some runs.<br><br>**Why it matters**<br>The result helps choose which tests can fit a four-pulse budget. | The result uses exact calculations on rotations and optimization. It does not assume the release. |
| **[16 · Condensed matter](https://phyous.github.io/math/#crystal)**<br><br>[Paper](docs/papers/crystal.pdf) · [Proof](studies/crystal/GUIDE.md) · [Lean](formal/Crystal.lean) | In a model crystal, electron states pile up at two energies. Weighting each state by speed squared leaves the same finite value at both.<br><br>**Why it matters**<br>The formula gives a benchmark for software that estimates how electrons carry current. | The calculation starts from a published crystal model and uses established geometry and integration. |
| **[18 · Geometry](https://phyous.github.io/math/#geodesic)**<br><br>[Paper](docs/papers/geodesic.pdf) · [Proof](studies/geodesic/GUIDE.md) · [Lean](formal/Geodesic.lean) | In larger curved spaces, a cloud of particles takes longer to spread. We found examples where the final change from clumped to nearly even stays just as quick.<br><br>**Why it matters**<br>It tells a simulation team when to start recording and how long to watch. | The main example uses earlier spectral results for a specific family. The new release is unnecessary. |

### Telescope observations

We added earlier work on real telescope images as a companion. The candidates still need follow-up.

| Study and files | What we found and why it matters | How the release enters |
|:---|:---|:---|
| **[19 · Observational astronomy](https://phyous.github.io/math/#roman)**<br><br>[Paper](docs/papers/roman.pdf) · [Evidence](studies/roman/GUIDE.md) · [Lean](formal/Roman.lean) | Nine tracks in Roman telescope images passed five motion checks and had no convincing match to a known orbit in the search.<br><br>**Why it matters**<br>Observers can prioritize the next images needed to establish an orbit or identify a known object. | These are observations and catalogue comparisons. No theorem from the release enters the analysis. |

## Reproduce the results

Lean uses the [pinned version](lean-toolchain) and its standard library. Install [Elan](https://github.com/leanprover/elan) and Python 3.11 or later. From the repository root, run

```sh
lake build
python3 scripts/check.py --lean
```

The second command checks archive hashes and selected inputs, runs each certificate afresh and inspects its axiom report. For example, `lean formal/Antennas.lean` verifies the four candidate antenna layouts directly. The full search establishing the upper bound uses separate software.

To replay one study or the full set of selected calculations, use

```sh
python3 scripts/replay.py kerr
python3 scripts/replay.py
```

The [replay guide](REPRODUCE.md) gives the dependencies, scope and exact commands. The scripts work on temporary copies. Several studies use saved data to avoid expensive searches. The individual study directories include the longer protocols.

## Inside this repository

* [Studies](studies) contains the manuscripts, proofs, experiments and archived data. The [Kerr review package](studies/kerr/publication) also includes the forecasts, tests and reconstruction bounds.
* [Formal checks](formal/README.md) lists the exact coverage of each Lean certificate, including both original Kerr files.
* [Sources](sources.json) records the Git commits used for earlier public projects. [The release audit](studies/source/README.md) links the statement export and its checksums.
* [Publishing guide](REPRODUCE.md#rebuild-the-collection) explains how to update the [catalogue](catalog.json), the book and the [static site](docs). This index and the study guides are generated from that catalogue.

The original manuscripts keep their bylines. Philip Youssef directed the research. AI systems helped derive arguments, write code, run checks and draft text. A second computation within this project can expose a mistake, but independent replication and review are still needed. Please [open an issue](https://github.com/phyous/math/issues/new) with a counterexample, a reference to earlier work or a reproduction report.
