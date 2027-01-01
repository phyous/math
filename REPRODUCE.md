# Reproducing the research

[Collection](README.md) · [Lean index](formal/README.md) · [Source statements](studies/source/README.md)

## Three ways to check a result

1. Run `python3 scripts/check.py` with Python 3.11 or later. This verifies study manifests where supplied, checks the theorem registry and compares selected certificate inputs against the tables. Keep assertions enabled.
2. With [Elan](https://github.com/leanprover/elan) installed, `lake build` builds the collection. Then `python3 scripts/check.py --lean` rechecks each Lean file separately, including axiom reports. The allowable standard axioms are `propext`, `Classical.choice` and `Quot.sound`.
3. Install [uv](https://docs.astral.sh/uv/), a C++17 compiler, Node.js, [Tectonic](https://tectonic-typesetting.github.io/) and the tools above. Use a Unix shell with `shasum`. Run `python3 scripts/replay.py queue` for a single study, or `python3 scripts/replay.py` for the selected checks across all studies. By default the runner handles two studies at a time. Set `JOBS=1` for sequential execution. Logs go to `tmp/replay/`. The first run can download toolchains and Python packages.

The commands below run inside temporary copies of the indicated study folders. The longer instructions linked in each heading include additional computations, such as the full wave count and the black hole flux generation. Some computations need substantial time or memory. The script tests the archived work. Its success establishes that the listed commands completed with their assertions enabled. Independent verification of the proofs and priority requires further work.

## Rebuild the collection

- `python3 scripts/readme.py` regenerates the indexes and study guides from [catalog.json](catalog.json). Use `--check` to verify the checked-in copies.
- `uv run --python 3.12 press/build.py` typesets the papers prepared for this collection, regenerates the figures, then binds those PDFs with the five earlier papers. It uses Pandoc, ReportLab, pypdf and Tectonic. With a populated TeX cache, add `--offline` to avoid TeX downloads. Use `--bind-only` to build the volume from existing PDFs. The script checks all internal links after binding.
- `uv run --python 3.12 scripts/references.py --check` compares the [source index](REFERENCES.md) with the links embedded in all study PDFs. Update the [title list](press/titles.json) for any new or removed identifiers and omit `--check` to regenerate the index.
- Earlier articles retain their original PDFs and LaTeX sources. For those five see the study-specific manuscript instructions. The [pinned revisions](sources.json) identify the original projects.
- `python3 scripts/site.py` writes the static landing page using the same catalogue. Run `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs` to preview it at <http://127.0.0.1:8000/>. GitHub Pages serves `/docs` from the main branch.
- `python3 scripts/art.py` redraws the study covers. `python3 scripts/check_site.py` checks all internal links in the generated pages, the cover files and the dimensions of the sharing image. Each illustration is a schematic. The interactive figures explain their data and assumptions.
- For browser tests install Playwright for Node.js with Chromium and WebKit, then serve the site as above. Run `node scripts/browser.cjs` to test the catalogue, navigation, calculators and layouts. Run `node scripts/preview.cjs` to refresh the sharing card from the local preview.

The papers and guide files document which assumptions are required. The [release audit](studies/source/README.md) is a separate check on the form of six exported statements.

## Checks by study

### [Quantum statistical mechanics](studies/counting/README.md)

`counting` · Exact calculations compare 204 cumulants, 168 edge moments and 75 pairs of line and ring measurements. Further tests change the signs, coefficients and boundaries.

```sh
python3 check.py &&
python3 challenge.py &&
python3 wrapping.py
```

### [Quantum many-body physics](studies/bandflow/README.md)

`bandflow` · The replay recovers mixed derivatives of a two-particle Green function and checks the chiral level pairing on spin-one rings of lengths six through ten.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Quantum many-body physics](studies/gapped/README.md)

`gapped` · Two finite interacting examples match independent rational series through degree six. A separate program checks 290,564 choices of creation supports and 504,616 bounds on changes in interval length.

```sh
python3 check.py &&
python3 challenge.py
```

### [Quantum many-body physics](studies/magnon/README.md)

`magnon` · Ten small rings were diagonalized. A separate exact calculation checked 13,020 Taylor coefficients for comparisons of heat operators on short open chains.

```sh
uv run --python 3.12 check.py &&
python3 challenge.py
```

### [Quantum many-body physics](studies/dispersion/README.md)

`dispersion` · The pair example passes 1,275 exact moment comparisons. A finite-pattern challenge checks 75,660 cuts after changing coordinates by an alternating circuit.

```sh
python3 check.py &&
python3 challenge.py
```

### [Quantum many-body physics](studies/splice/README.md)

`splice` · Direct checks cover sharp energy shifts, spin labels with a signed momentum penalty, 350,208 shifts of occupation patterns and 96 pairs of rings with specified cuts.

```sh
python3 check.py &&
python3 challenge.py
```

### [Quantum many-body physics](studies/powerlaw/README.md)

`powerlaw` · Exact checks cover noncommuting reconnections, frequency projection, a correlated length register, 64 matrix units and 85,293 colorings of small rings.

```sh
python3 check.py &&
python3 challenge.py
```

### [Quantum many-body physics](studies/fluxgap/README.md)

`fluxgap` · Complete charge blocks on three- through five-site rings check the first energies, local overlap and ordered shifts. Transfer matrices and independent seam diagonalization test the crossover for a localized particle.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Combinatorics](studies/ordered/README.md)

`ordered` · The replay includes exact repair distances on all 65,536 four-by-four hosts, 4,316,352 projection tests, repeated-pattern constructions, marked samples and fractional span checks.

```sh
python3 check.py &&
python3 pivots.py &&
python3 span.py &&
python3 challenge.py
```

### [Numerical integration](studies/corner/README.md)

`corner` · Two sign tests verify the four obstructions. A separate power-sum calculation reconstructs all four rules and checks 74 projections exactly. Using the wrong radial power preserves total weight but fails at degree twelve.

```sh
python3 check.py &&
python3 challenge.py
```

### [Graph theory](studies/altitude/README.md)

`altitude` · Compares the two-pass formula with 32,185 walk outcomes across 93 edge orders, including 2,311 outcomes with loops. Checks the deterministic search on two cubes.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py &&
python3 stress.py
```

### [Symplectic geometry](studies/motions/README.md)

`motions` · Checks a nonzero action period in 816 loop configurations, 240 exact nonlinear shear and translation pairs and 2,650 steps of the error estimates.

```sh
python3 check.py &&
python3 challenge.py
```

### [Celestial mechanics](studies/widths/README.md)

`widths` · Checks 260 exact weighted metrics, 72 close-cluster gradients, 192 root-coordinate identities and 24 section Jacobians, including a crossing exactly at the eleventh binary impact.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Branched optimal transport](studies/irrigation/README.md)

`irrigation` · Checks 2,999,771 distances and 1,568 signed shortcuts. A separate certificate rules out all 10,394 alternative seven-sink topologies, allowing any branch locations.

```sh
python3 check.py &&
python3 challenge.py
```

### [Social choice theory](studies/ballots/README.md)

`ballots` · Reconstructs opposing two-seat examples and checks all 153 pairs per election. Tests 14,674 competitor patterns through 22 seats and verifies 78 local maxima among 1,392 committees.

```sh
python3 check.py &&
python3 challenge.py
```

### [Statistical seismology](studies/seismic/README.md)

`seismic` · Replays both alignments on 87,986 earthquakes in eight regions, simulates independent magnitudes, shuffles and recomputes the scores, and checks all 5,040 orderings of seven marks.

```sh
c++ -std=c++17 -O3 -fPIC -shared scores.cpp -o scores.so &&
uv run --python 3.12 check.py &&
uv run --python 3.12 regions.py &&
uv run --python 3.12 challenge.py events.csv &&
python3 exchange.py
```

### [Quantum many-body physics](studies/isolated/README.md)

`isolated` · The replay checks 21,777 cut cases and 1,025 momenta in a two-band example. A separate rational calculation encloses the bound-pair energy and weight on 27 odd rings.

```sh
python3 check.py &&
python3 challenge.py
```

### [Analysis of Boolean functions](studies/grading/README.md)

`grading` · Exact checks cover 7,260 entry costs, 713,008 binomial steps and 19 weighted cubes. An independent numerical test covers 288 further examples. Eighteen false variants failed.

```sh
python3 check.py &&
python3 stress.py &&
uv run --python 3.12 challenge.py
```

### [Quantum magnetism](studies/triplets/README.md)

`triplets` · Independent checks used explicit spin states, determinant expansions, 2,097,152 parameter boxes and a different contraction for 990 trial energies. The short replay uses saved contractions and earlier thermal estimates.

```sh
python3 check.py &&
python3 windows.py &&
python3 sharp.py &&
python3 finite.py &&
python3 sector.py &&
python3 mesh.py &&
python3 determinants.py &&
uv run --python 3.12 cold.py &&
uv run --python 3.12 challenge.py &&
uv run --python 3.12 pi_words.py &&
uv run --python 3.12 tinywaves.py
```

### [Extremal graph theory](studies/wheels/README.md)

`wheels` · Two verifiers check the complete certificate. Further comparisons cover 6,962 short cycles by enumeration and 8,000 six-step walks by exact spectral calculations.

```sh
python3 check.py &&
python3 challenge.py &&
python3 traces.py &&
uv run --python 3.12 incidences.py
```

### [Commutative algebra and graph theory](studies/sparsity/README.md)

`sparsity` · All 65,536 four-by-four support masks, connected labeled cubic graphs through eight vertices, finite solution counts and 2,932 forests challenge the results.

```sh
python3 check.py &&
python3 branches.py &&
python3 challenge.py
```

### [Quantum magnetism](studies/spinflux/README.md)

`spinflux` · Exact arithmetic checks both input rows, three anisotropy ranges, the whole-spectrum error and the 35-bond estimate. A four-site model compares thermal derivatives against direct spin matrices.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Random matrices and finite geometry](studies/transition/README.md)

`transition` · All 531,441 matrices of size four by three over three elements were tested against signed moments under 64 prescriptions. Additional checks count exact two-path distances, alternating types and geometric tails.

```sh
python3 check.py &&
python3 frames.py &&
python3 parity.py &&
python3 challenge.py
```

### [Gravitational radiation and variational analysis](studies/beams/README.md)

`beams` · Integer bounds enclose the optimum for 1% coverage between 0.64614508 and 0.64614509. A separate calculation checks the two threshold formulas at 100 widths and solves the paired differential equations at ten settings.

```sh
python3 check.py &&
python3 challenge.py
```

### [Computational fluid dynamics](studies/mesh/README.md)

`mesh` · Three exact seventh-order calculations compare two forms of advection and check velocity scaling, energy balance and transfer into the octave. A rational certificate passes 17 of 25 upper enclosures for three interacting shears.

```sh
python3 check.py &&
python3 challenge.py
```

### [Extremal graph theory and finite geometry](studies/lagrangians/README.md)

`lagrangians` · The checks compare 4,485,600 incidence values, exact star probabilities, 107,727 one-relation cases and finite quotient spaces. An independent census checks 7,282 nonedge prescriptions on twelve examples.

```sh
python3 check.py &&
python3 challenge.py &&
python3 stress.py &&
python3 mixedcensus.py
```

### [Quantum magnetism](studies/disorder/README.md)

`disorder` · Exact calculations check both tolerances and the bounds at every scale. A second calculation uses 544 complex products to check the handling of phases.

```sh
python3 check.py &&
python3 challenge.py
```

### [Online selection](studies/matroid/README.md)

`matroid` · Separate calculations check all 768 updates and replay the previous public fraction. All 406 labeled five-element matroids pass 6,090 local growth checks. Increasing the local charge by 0.1% breaks 479 of them.

```sh
python3 check.py &&
python3 challenge.py
```

### [Non-Newtonian fluid mechanics](studies/strain/README.md)

`strain` · Two calculations compare the signed and squared pulse responses in 18 cases. A separate exact calculation tracks the strain estimate across 528 boxes with uneven force allowances.

```sh
uv run --python 3.12 check.py &&
python3 challenge.py
```

### [Circuit complexity](studies/tilts/README.md)

`tilts` · Two calculations bound the construction costs independently. Interval arithmetic checks all rectangles in two proofs of the limits. The routing, extraction and passage to arbitrary sizes need the paper.

```sh
uv run --python 3.12 conditioned.py &&
python3 replica.py &&
uv run --python 3.12 check.py &&
python3 challenge.py &&
uv run --python 3.12 barrier.py
```

### [Fluid dynamics](studies/abcflow/README.md)

`abcflow` · Exact Fourier sums check the limiting sign and magnitude for two periodic examples. Other checks cover 64 extreme tensors, 153 polarization calculations and 2,560 schedules of powers.

```sh
python3 check.py &&
python3 challenge.py
```

### [Fluid dynamics](studies/flux/README.md)

`flux` · Rational bounds certify both thresholds. Exact Fourier calculations compare differentiated energies and all six cubic contributions on 48 overlapping field pairs.

```sh
python3 check.py &&
python3 challenge.py
```

### [Fluid dynamics](studies/defect/README.md)

`defect` · Rational arithmetic reconstructs 729 stresses exactly. A separate horizontal-vorticity calculation tests eight carrier frequencies and two resolutions. The surviving unit shear reaches 0.999696 at frequency 1,280.

```sh
uv run --python 3.12 check.py &&
python3 challenge.py
```

### [Graph pebbling](studies/disjoint/README.md)

`disjoint` · Checked the potential on 1,236,664 directed edges across 16 graphs. Separate path searches replayed 1,988 moves in 26 tests at the proposed boundary.

```sh
python3 check.py &&
python3 challenge.py
```

### [Market design](studies/loss/README.md)

`loss` · Exact posterior and incentive checks on 6,504 joint outcomes, exact price calculations through 64 goods and an independent numerical inversion of the bundle distribution.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Holographic entanglement](studies/turning/README.md)

`turning` · Exact arithmetic certifies a ratio above 2.8131 and encloses the sharp constant. Direct elimination independently checks 180 coupled finite systems, including both signs of the corrected response.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Quantum collision dynamics](studies/rebound/README.md)

`rebound` · Checks 140 polynomial Laplacians, 108 exact operator products, 32 Fourier comparisons and 12 nearly radial return orbits.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Geometric analysis](studies/green/README.md)

`green` · Checks 140 radius and curvature choices, surface perturbations and the sharp integral estimate. A nonradial example tests the differential identity at 36 points and the volume comparison at 24 scales and periods.

```sh
python3 check.py &&
uv run --python 3.12 warped.py &&
uv run --python 3.12 challenge.py &&
uv run --python 3.12 cylinder.py
```

### [Semiclassical dynamics](studies/clockband/README.md)

`clockband` · Rational calculations enclose five optimal probabilities. Independent quadrature and 35 two-orbit tests check the spectral bounds and sharp variance formula.

```sh
python3 check.py &&
python3 challenge.py
```

### [Dynamical sampling](studies/orbitphase/README.md)

`orbitphase` · Checks 40 exact cumulative cutoffs, 200 prefix inequalities, 126 binary grids, 504 angular sums and nine finite designs against two sets of 100 random trials each.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Nonequilibrium transport](studies/current/README.md)

`current` · A full interval solve at affinity 2 and energy scale 20 gives a noise ratio between 75,113 and 75,114 times the conjectured ceiling. With affinity 0.001 and scale 24 the ratio is already above two.

```sh
uv run check.py &&
uv run --python 3.12 challenge.py
```

### [Magnetohydrodynamics](studies/reciprocal/README.md)

`reciprocal` · Exact rational Fourier sums with a bound on all omitted paths certify 13 growing axial modes of one smooth example at fixed resistivity.

```sh
python3 check.py &&
python3 challenge.py
```

### [Quantum estimation](studies/pauligain/README.md)

`pauligain` · Two calculations check a sign that reverses between random states and channels, including all 12 unordered odd quadruples through degree 12 in a commuting example. A numerical experiment compares certificates for 64 simulated gates.

```sh
python3 check.py &&
python3 challenge.py &&
uv run --python 3.12 --with numpy==2.6.0 python check.py --gates
```

### [Mechanism design](studies/subsidy/README.md)

`subsidy` · Checks 75,332 threshold cases and 144 projections, and solves the three-bidder ascending auction exactly at 99 probabilities.

```sh
python3 check.py &&
python3 challenge.py
```

### [Econometric identification](studies/pairing/README.md)

`pairing` · Tests of small linear programs and synthetic markets check selected comparisons. The finest grid recovers central probabilities within 0.002 in the simulation. These examples do not measure the worst-case rate or sampling error.

```sh
uv run --python 3.12 --with numpy==2.6.0 --with scipy==1.18.1 python check.py --lp &&
uv run --python 3.12 challenge.py
```

### [Online network design](studies/canopy/README.md)

`canopy` · Checks 4,110 tree cuts and 872 arrival prefixes, including a separate stress test with shorter budgets.

```sh
python3 check.py &&
python3 challenge.py
```

### [Radiative transport](studies/bridge/README.md)

`bridge` · Compares three samplers with an independent calculation of return probabilities through 5,000 flights. A separate angular solver checks the exit directions and absorption constants.

```sh
c++ -O3 -std=c++17 paths.cpp -o paths &&
python3 check.py &&
python3 challenge.py &&
uv run --python 3.12 transport.py
```

### [Statistical identifiability](studies/unlinked/README.md)

`unlinked` · Compares 62,464 finite coefficient rows, all 5,040 orders of seven geometric blocks and 288 rigorously bracketed points in a three-predictor continuum.

```sh
python3 check.py &&
python3 challenge.py
```

### [Bayesian social learning](studies/lessons/README.md)

`lessons` · Exact checks cover 1,056 joint report patterns, 1,053 checks on small evidence changes and 255 majority nodes with asymmetric signals.

```sh
python3 check.py &&
python3 challenge.py
```

### [Auction design](studies/lotterygap/README.md)

`lotterygap` · Checks 576 rival cells in exact arithmetic, 840 direct menu comparisons and 2,000 polynomial coefficients. A separate replay reproduced Sun's lower bound.

```sh
uv run --python 3.12 check.py &&
python3 challenge.py
```

### [Quantum optics](studies/fusion/README.md)

`fusion` · Checks 62,720 optical records exactly, plus 64 four-port choices and 3,267 Fourier port assignments. An optional test checks 6,602 more records and 5,440 random-matrix label tuples.

```sh
python3 check.py &&
uv run --python 3.12 --with numpy==2.6.0 python check.py --numeric &&
uv run --python 3.12 challenge.py
```

### [Statistical learning](studies/oracle/README.md)

`oracle` · Checks Gaussian moments, 36 scalar failures and 396 matrix identities. Independent quadrature finds five small-sample reversals among 336 comparisons, all at a tuning coefficient of 0.98.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Open-shop scheduling](studies/workload/README.md)

`workload` · Exact checks cover 561 grid averages, 39,270 grids with gaps and a small matching experiment. A separate finite search replays 15 schedules with 12,960 operations and 150 exchanges.

```sh
python3 check.py &&
python3 challenge.py &&
python3 stress.py
```

### [Quantum information](studies/quadratures/README.md)

`quadratures` · Checks 288 moment matrices, nine entropy slopes, 1,224 measurement comparisons and 54 Gaussian parameter combinations. Separate calculations test two-mode perturbations and the entropy of displaced packets.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py &&
python3 packets.py
```

### [Online algorithms and stochastic packing](studies/forecast/README.md)

`forecast` · Checks 109,866 sample and arrival lists, 46,638 cases with gradually released slots, 242 exact bin fillings and eight exact sampling comparisons.

```sh
python3 check.py &&
python3 challenge.py
```

### [Quantum tomography](studies/tomo/README.md)

`tomo` · Tests 70 simulated prefix trees and 510 compressed blocks, 405 adaptive two-copy trees, harmonic bases through ten sites and finite group counts through 68,800 sites. Rational bounds bracket the exponent constants.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Online scheduling and migration](studies/stepwise/README.md)

`stepwise` · Checks 576 updates to the small-job calculation, enumerates 2,016 small placement problems and rounds 48 fractional joins by exact arithmetic. These are component tests.

```sh
python3 check.py &&
python3 challenge.py
```

### [Interfacial thermodynamics](studies/tolman/README.md)

`tolman` · Eighteen spherical solutions give the predicted signs and magnitudes by two radius and energy tests. An independent square-gradient example checks 61 exact moments and 30 equilibrium solves.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py &&
uv run --python 3.12 volume.py
```

### [Relativistic stellar structure](studies/radii/README.md)

`radii` · Interval arithmetic checks 31,997 boxes and brackets the two radius limits. Separate integrations test four two-branch examples and compare derivatives on 42 stars across six equations of state.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Information theory](studies/critical/README.md)

`critical` · Constructs sign trees on 109 finite sets, checks tilts and 432 small trimmed regions, and tests sign-cube obstructions in dimensions 512, 1,024 and 2,048.

```sh
python3 check.py &&
uv run --python 3.12 supports.py &&
uv run --python 3.12 challenge.py
```

### [Nonequilibrium physics](studies/dissipation/README.md)

`dissipation` · Two calculations agreed on 500 networks. One computed the chances of hitting each sensor. The other summed over paths by eliminating the hidden states one at a time.

```sh
python3 check.py
```

### [Mechanism design](studies/tradewelfare/README.md)

`tradewelfare` · Checks 47,520 finite scalar markets, including 347 comparisons with independent allocation searches, and large witnesses through 1,025 types. Separate tests cover graph contracts and profitable deviations.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Quantum metrology](studies/precisiongap/README.md)

`precisiongap` · Constructs Pauli operators and primal and dual matrices, checks graph powers through 125 parameters, tests conditional Gaussian covariances directly and verifies 140 nonuniform-state contractions.

```sh
uv run --python 3.12 check.py &&
python3 challenge.py &&
uv run --python 3.12 stress.py
```

### [Dependence modeling](studies/shrink/README.md)

`shrink` · Checks all 124,800 small assignments in the bin experiment, the exact frame of 364 directions and an independent obstruction with 450 copies of each direction.

```sh
python3 check.py &&
python3 challenge.py
```

### [Statistical inference](studies/likelihood/README.md)

`likelihood` · Checks exact differential annihilation with repeated and nearly colliding positions, 16 independently integrated Gaussian overlaps, finite directional likelihood maximization and controls at fixed variance.

```sh
python3 check.py &&
python3 challenge.py
```

### [Public transport](studies/timetable/README.md)

`timetable` · Two solvers agreed with exhaustive enumeration on 480 examples. A second check allowed half-ticks and fractional costs on 95 more networks. The large-period test used 102 events with a repeat period over a quadrillion ticks. All steps can reach their length bounds at the same time. A separate program checks that example through depth 14.

```sh
python3 check.py &&
uv run --python 3.12 crosscheck.py &&
python3 links.py
```

### [Signal reconstruction](studies/folded/README.md)

`folded` · Direct full-rank tests through 2414 columns, a length-eight ambiguity, a reconstruction from folded spatial views and perturbed phase tests up to length 1024.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Statistical inference](studies/ordercost/README.md)

`ordercost` · A determinant search through 12 components, exact endpoint signs, reconstructed moment and weight checks, a failed weight-floor control and rational cosine cancellations through 100 components.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Signal processing](studies/polyspectra/README.md)

`polyspectra` · We found a seven-frequency example where every frequency appears but a sign is still ambiguous. At first coverage, 37 of 40 trials succeeded for complex signals of length 96, compared with two of 40 at length 12. The guarantee concerns the limit as signals grow.

```sh
python3 check.py
```

### [Information theory](studies/antipodes/README.md)

`antipodes` · Tests 4,574 pairs of opposite inputs and 40,393 sign histories for 3,276 further inputs, including tied scores, zero and deliberately unbalanced projections. A reverse calculation checks how little noise would let the adversary reach each of 1,097,331 unhelpful outputs.

```sh
python3 check.py &&
python3 leaves.py &&
python3 challenge.py
```

### [Geometry](studies/geodesic/README.md)

`geodesic` · Typesets the analytic argument. Use the Lean file for the finite identities. The spectral estimates require mathematical review.

```sh
cd paper &&
tectonic paper.tex
```

### [Interpretable machine learning](studies/stump/README.md)

`stump` · Exact polynomial bounds on 1,053 intervals place the fourth-power factor between 13.4802 and 13.4803. A separate five-feature example exceeds 13.47999 after allowing the centers to move.

```sh
python3 check.py
```

### [Distributed computation](studies/averaging/README.md)

`averaging` · Of 1,679,616 eight-call schedules on four people, 888 give the exact average even after any one call is skipped. We tested the splitting rule on every one and checked larger protocols against one and two losses.

```sh
python3 check.py
```

### [Robotics](studies/pose/README.md)

`pose` · All 126 ways of keeping five of nine pairs recover three test poses exactly. The replay also recovers a pose for all 36 ways of placing two wrong readings. With eight pairs it builds an ambiguity.

```sh
python3 check.py
```

### [Optical interferometry](studies/triangle/README.md)

`triangle` · We compared every pair and triple of points in the two images, including 512 ordered triples per image. With one unequal triangle the real parts of the signals differ by exactly 5/162.

```sh
python3 check.py
```

### [Integer 3SUM](studies/twosided/README.md)

`twosided` · Rational arithmetic bounds all 46 cases. A separate calculation checks the 736 corners of these cases and 37,162 small groups used in the cancellation rule.

```sh
python3 check.py &&
python3 challenge.py
```

### [Combinatorial games and graph theory](studies/locality/README.md)

`locality` · Direct play agrees with the path formula on 996 small connected graphs and ten larger cycles with a pendant edge. Independent finite checks cover the 133-site strategy, every single-site deletion, and the first impossible distances at five slack values. The four-site construction passed 3,968 defensive checks.

```sh
python3 check.py &&
python3 challenge.py
```

### [Inverse gravimetry](studies/gravitylens/README.md)

`gravitylens` · Certifies seven false four-body fits by interval arithmetic and a fixed-point argument, separates each by the fifth reading, verifies 42 exact differential ranks and recomputes the quartic determinant from the pair forces.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Algebraic rigidity](studies/gridlimit/README.md)

`gridlimit` · Checks 28,770 individual labels in finite-field calculations and 168 separate tree partitions. A search over block sizes tests the first 300 deletion budgets.

```sh
python3 check.py &&
python3 challenge.py
```

### [Random waves](studies/cloud/README.md)

`cloud` · Exact sphere moments check the one-point covariance. Two calculations agree on the variance at 15 radii. Another Fourier calculation tests 108 contributions to the local pressure calculation.

```sh
python3 check.py &&
python3 challenge.py
```

### [General relativity](studies/crossing/README.md)

`crossing` · Checks 1,288 four-axis lists, 25 exact derivative-word rank tests, 1,200 orientations, 150 constraint symmetries, 150 plane-wave coordinate changes and 316 erasure masks, including ambiguity below threshold.

```sh
python3 check.py &&
python3 challenge.py
```

### [Symplectic geometry](studies/barriers/README.md)

`barriers` · Checks 12,096 smoothed comparisons, 207,360 exact gradient segments, 311,040 seam cases and carries through 100 digits. An independent construction tests 4,320 perturbations.

```sh
python3 check.py &&
python3 challenge.py
```

### [Neutrino tomography](studies/chords/README.md)

`chords` · Exact layer propagation in floating point gives powers of 0.5000 for the field distance and 2.2499 for the solid-angle signal. A separate three-state computation checks 96 phase insertions on nonsymmetric paths.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Quantum dynamics](studies/partners/README.md)

`partners` · Checks exact tidal matrices, Gaussian partial transposes on six regular trajectories, 36 finite register bounds and solutions of the original bracket equations for 3, 6 and 12 unequal masses.

```sh
uv run --python 3.12 check.py &&
python3 challenge.py
```

### [Electromagnetic resonance](studies/planar/README.md)

`planar` · A separate magnetic calculation allows variation across the gap. For 40 combinations of shape and volume it follows the predicted trends, with all five limiting ratios matched to within 0.002 at the smallest volume.

```sh
uv run --python 3.12 check.py
```

### [Geometric optics and inverse problems](studies/crease/README.md)

`crease` · Exact polynomial bounds show how a crease evades entire columns of measurements. Twenty-seven independently mapped material polygons match the captured-mass formula to relative error below one part in ten million.

```sh
python3 check.py &&
python3 challenge.py
```

### [Mathematical relativity](studies/kasner/README.md)

`kasner` · Gaussian propagation checks the predicted gains for 36 wavefront and time combinations at four orders. A separate exact check tests the constraint correction on a torus.

```sh
uv run check.py &&
python3 challenge.py
```

### [Flow control](studies/fibers/README.md)

`fibers` · Exact identities on 383 shapes, comparison of 54 motion segments against direct integration, and a separate 55-digit calculation of the separation of two initially vertical axes.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Flame propagation and homogenization](studies/curvature/README.md)

`curvature` · At amplitude 10⁻⁶, a direct Fourier interval calculation bounds the speed loss at diffusivity 10⁻²⁰ between 1.54794142 and 1.54794146 times 10⁻⁵².

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Elasticity and geometric analysis](studies/eshelby/README.md)

`eshelby` · Rational interval calculations enclose the optimized load boundaries at eight axial ratios. Direct volume and directional integrations agree for four boxes.

```sh
python3 check.py &&
python3 challenge.py
```

### [Quantum information](studies/randombases/README.md)

`randombases` · Checks 144 Gaussian covariance blocks, 77 angular eigenrelations and an exact 2,187-outcome parent with all 21 prescribed marginals. A linear correction fails positivity at 129 outcomes.

```sh
python3 check.py &&
python3 challenge.py
```

### [Strong gravitational lensing and stellar dynamics](studies/delay/README.md)

`delay` · High-precision line integrals recover the Hubble ratio from a five-image model with a deliberately distorted reference. Exact rational arithmetic also checks a hidden profile exchange at 101 energies.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py &&
uv run --python 3.12 hidden.py
```

### [Markov chain mixing](studies/burnin/README.md)

`burnin` · Checks 15,625 exact products of contractions, 680 scalar moment comparisons on two grids and five random designs.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Communications](studies/queue/README.md)

`queue` · An independent optimizer checked 1,048,576 predicted and actual pairs. Separate searches tested 22,540 decisions about possible future arrivals, 2,500 pairs with movable packet identities and two probes that force a loss even at vanishing relative prediction error.

```sh
python3 check.py &&
python3 challenge.py
```

### [Power engineering](studies/radial/README.md)

`radial` · A solver and literal enumeration agreed on 1,200 cases, including 416 infeasible ones. On one tree with four extra chains, a 10% tolerance kept 12,536 of 2,825,761 combinations. The loss rose by 0.12%. This comparison covers one choice of intact chains.

```sh
python3 check.py &&
uv run --python 3.12 radial_full.py &&
uv run --python 3.12 radial_round.py &&
uv run --python 3.12 loadsets.py &&
python3 crosscheck.py &&
python3 uniform.py
```

### [Swarm robotics](studies/formation/README.md)

`formation` · We checked 125,409 pairs of partitions through 16 robots, 7,160 symmetric allocations, 2,526 partial reference patterns and 256 ways of moving a group on a line.

```sh
python3 check.py &&
python3 stress.py
```

### [Quantum mechanics](studies/virial/README.md)

`virial` · Exact arithmetic checks the projected positive matrices, the low moments within one millionth of the kinetic endpoint, all rows in operator order and the full moment matrices in a second example.

```sh
python3 check.py &&
python3 challenge.py
```

### [Automata and query complexity](studies/starts/README.md)

`starts` · Searches 73,490 reachable support configurations across 776 systems, checks 8,144 mixed traces, and enumerates adaptive transcripts from 28,561 hidden tables. Also tests recovery on two-type systems.

```sh
python3 check.py &&
python3 challenge.py
```

### [Celestial mechanics](studies/orbitclock/README.md)

`orbitclock` · At an orbit with the same period as the station, we used Newton’s equation to check both local ranks exactly. We also reproduced indistinguishable signals for an equatorial station and for circular orbits.

```sh
python3 check.py
```

### [Mechanism design](studies/siting/README.md)

`siting` · The replay tries 1,560,000 ordered changes of address on a line and a ring. It also finds a joint move that eliminates one trip entirely while giving the other participant only a modest saving.

```sh
python3 check.py
```

### [Nonlinear lattice dynamics](studies/phonons/README.md)

`phonons` · The calculation recovers four published counts for interactions of up to five waves. It checks the constructive bound through 101 particles. In six cases an exhaustive search at one order lower shows exactly which restrictions would still be left.

```sh
python3 check.py
```

### [Stochastic clocks](studies/switchclock/README.md)

`switchclock` · A four-state generator check uses exact fractions. A separate dynamic program and stationary calculation test arrays with up to 32,768 bits.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Kinetic theory](studies/corridors/README.md)

`corridors` · Exact counts of lattice points through squared length 4,096 check the four- and eight-dimensional identities. Direct enumeration checks small cases and a separate calculation tests the effect of averaging over obstacle sizes.

```sh
python3 check.py
```

### [Mixture models](studies/ridges/README.md)

`ridges` · Rational exponential bounds, direct integer enumeration of the matches, and a numerical search of the full secondary patterns with 38, 152 and 608 distinct stationary peaks.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py &&
python3 assembly.py
```

### [Planetary science](studies/tides/README.md)

`tides` · We checked the boundary by integrating a separate equation on 12 model interiors and testing 295 randomly layered planets in the relevant range. We also checked the two key polynomial signs with a second method.

```sh
python3 check.py
```

### [Energy storage](studies/leakage/README.md)

`leakage` · Checks 16,502 two-store cases and 1,574 fleet schedules. A second method finds plans in 2,880 small instances and runs 8,640 trials. A further 400 tests cover the sharp forecast bound with two to six stores.

```sh
python3 check.py &&
python3 grid.py &&
python3 fleet.py &&
python3 eliminate.py &&
python3 sharp.py
```

### [Quantum transport](studies/clockwalk/README.md)

`clockwalk` · Two exact polynomial tests put the limiting standard deviation between 0.484846237 and 0.484846238. At 322 sites we separately verified a conservative finite guarantee using 1,008 choices of modes. A shortcut left 16 zero or repeated columns in a test that requires every remaining column to be distinct and nonzero.

```sh
python3 check.py
```

### [Computational geometry](studies/crossbar/README.md)

`crossbar` · Exact rational geometry checked 1,032 oriented wall sides in 60 arrangements. A five-segment example needed the extra count. In a control allowing crossing triples, 12 segments blocked 37 points.

```sh
python3 check.py &&
python3 challenge.py
```

### [Stellar astronomy](studies/starbands/README.md)

`starbands` · We counted the missing patterns exactly for maps through degree 22. At 36 sampled latitudes, a hidden pattern gave a signal smaller than 0.000000000000003 in model units. In the second filter it reached 0.032.

```sh
python3 check.py
```

### [Scheduling](studies/square/README.md)

`square` · Checks 5,752 schedules and 17,250 cuts, including 900 cuts with a positive excess in the second moment estimate. All calculations use exact rational arithmetic.

```sh
python3 check.py &&
python3 challenge.py
```

### [Neutrino tomography](studies/massscan/README.md)

`massscan` · A separate three-state calculation recovered the heights of three layers within 0.00002 in model units, despite two exact frequency overlaps. We also checked the rapid loss of contrast in a limited energy window.

```sh
python3 check.py
```

### [Planetary science](studies/albedo/README.md)

`albedo` · All 40,320 permutations of eight latitude ranks reproduce the small-grid optimum. Exact bounds enclose the continuous optimum. A second pair that reflects between 10% and 90% locally still differs by more than nine percentage points.

```sh
python3 check.py
```

### [Gravitational lensing](studies/lensmap/README.md)

`lensmap` · We checked the earlier switching construction and extended it to very low surface density with controlled bending. A mirror argument from Tsuzurugi's paper shows that two paths at right angles are not enough, even for a true bowl. We also found a false match using just seven samples, a warning that the positive result assumes continuous data.

```sh
python3 check.py
```

### [Quantum thermodynamics](studies/catalyst/README.md)

`catalyst` · We tried all 40,320 ways to permute eight joint states at each of three temperature settings. We also checked an example with three-level bodies and one where the helper comes back changed. In the example shown, the best efficiency with nineteen helper states allows less than one hundredth of the work that the engine gives without a helper.

```sh
python3 check.py
```

### [Geometry and number theory](studies/compass/README.md)

`compass` · Five angular tests on 126,931 occupied rings across 512 forms gave 634,655 nonzero sums. Changing to a lower frequency produced 1,822 exact zeros where the field symmetry permits them.

```sh
python3 check.py
```

### [Statistical physics](studies/alias/README.md)

`alias` · An independent calculation combines two Poisson jump counts. It gives a probability distance of about 2.27 × 10⁻⁸ at the first interval. The second produces a measurable sine average of about 0.001418.

```sh
python3 check.py
```

### [Statistical physics](studies/bose/README.md)

`bose` · We checked every permutation through seven particles and 64 pairs of thresholds. For seven particles one joint probability is 91.77%, while multiplying its two probabilities gives 89.79%. In a model with about 34,000 energy states the two records still had a correlation of 0.57. Independence only emerges in the limit.

```sh
uv run --python 3.12 --with mpmath==1.3.0 python check.py
```

### [Warehouse logistics](studies/warehouse/README.md)

`warehouse` · Two methods agreed on all 19 possible sets of visited locations. We checked 662 ways to add fragments, 126 exact reconstructions of mixtures and 64 cases sharing a shelf. Adding edges just once broke the return guarantee in 42 tests. A separate test checked the route labels on 531,441 ways to use the edges of a small network.

```sh
python3 check.py &&
python3 decompose.py &&
python3 joins.py
```

### [Mesoscopic thermodynamics](studies/heatmodes/README.md)

`heatmodes` · Exact rational bounds certify both global limits at a return fraction of one half and the five-reservoir example. Direct calculations test 480 random unitary scattering matrices.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Voting and optimization](studies/ballotgap/README.md)

`ballotgap` · An exact solver checked 4,427 games and 264,541 choices of rival and nearby voters. The triangle estimate passed 118,098 weighted graphs. The pairwise lower examples were reconstructed at 9, 27 and 81 sites.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Seismology](studies/shearlayers/README.md)

`shearlayers` · Exact arithmetic recovered four stacks from seven measurements. We tried two irregular sets of six, including a tight cluster. At the six selected channels both stacks agreed to within 4 parts in 100 trillion. At another frequency their lines were orthogonal.

```sh
python3 check.py &&
uv run --python 3.12 placement.py &&
python3 shear_noise.py &&
uv run --python 3.12 shear_stack.py
```

### [Stochastic thermodynamics](studies/pump/README.md)

`pump` · Exact ranks for 65,712 binary programs agree with the formula. Separate simulations of the changing probabilities test a triangle, a four-state pump and the effect of three locked barriers.

```sh
python3 check.py
```

### [Algorithms](studies/flagrows/README.md)

`flagrows` · Rational bounds cover all 39 correction endpoints and tails. Direct counts agreed at 4,608 test points. An independent check recovered 18,679 records across all 720 permutations of six bits.

```sh
python3 check.py &&
python3 example.py &&
python3 challenge.py paper.md
```

### [Signal separation](studies/icarotation/README.md)

`icarotation` · Compares 308 complex products, 54 Hessian entries and 31 leading Hermite coefficients. Sixteen radial integrations reproduce two published benchmarks and test six additional cases. Twenty small perturbations test using an estimated kurtosis.

```sh
python3 check.py &&
python3 challenge.py
```

### [Sports scheduling](studies/fixture/README.md)

`fixture` · The four saved seasons improve on the 2022 table of Xue, Ma and Shigeno for seasons of this kind at 14, 16, 18 and 20 teams. Two counting programs agree and a separate enumeration checks 117,600 pairs of transitions. Lean checks the complete 20-team season.

```sh
python3 check.py
```

### [Traffic flow and statistical physics](studies/traffic/README.md)

`traffic` · We compared two descriptions of a traffic update on 16,369 short circular roads. We also simulated 20 roads of 32,768 sites each. At update 512 they gave a scaled gap of 0.268 with a sampling error of 0.013. The exact limit is 0.256.

```sh
uv run --python 3.12 check.py
```

### [Special functions](studies/remainder/README.md)

`remainder` · Integer bounds at two precisions enclose the derivatives. A separate rational certificate proves failure for all polygamma orders of at least 32 when no Bernoulli terms are kept.

```sh
python3 check.py &&
python3 challenge.py
```

### [Cosmology](studies/horizons/README.md)

`horizons` · CAMB calculations at three table resolutions match all three target reductions to within one part in a million. In that example the predicted angle of the sound pattern is 6.95% too small compared with the reference. The example fails that extra test.

```sh
uv run --python 3.12 check.py
```

### [Mathematical diffraction](studies/visible/README.md)

`visible` · We counted 161 allowed cells in a 15-by-15 test. The two predicted intensity numerators are about 0.382 and 2.618. A direct calculation at 1,189 frequencies agrees with the correction. Lean verifies the polynomial disagreement exactly.

```sh
python3 check.py
```

### [Quantum thermodynamics](studies/quietpower/README.md)

`quietpower` · Rational bisection encloses the noise floor and rational series bound the available power. Separate computations check 14,966 finite filters, reverse currents, two narrow energy windows and direct integration of a working filter.

```sh
python3 check.py &&
python3 challenge.py
```

### [Computational social choice](studies/verdict/README.md)

`verdict` · An exhaustive check examined 1,424,798 partial tables across 1,336 losses, including secondary disclosure costs. Larger samples compared the formula with a search over all rival groups.

```sh
python3 check.py &&
python3 challenge.py
```

### [Planetary climate dynamics](studies/thaw/README.md)

`thaw` · For an infinitesimal shift along the cycle, the estimate after 25 resets is positive for about 62% of starting phases. Interval bounds check the orbit, extrema and finite experiment separately. A numerical control varies solver tolerances and step sharing.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py &&
uv run --python 3.12 check.py --bdf
```

### [Mathematical relativity](studies/horizon/README.md)

`horizon` · Exact tests compare angular costs on 1,320 spherical and 2,320 anisotropic paths. They include null motion and different ways of allocating the same travel budget.

```sh
python3 check.py &&
python3 challenge.py
```

### [Discrete geometry](studies/richcircles/README.md)

`richcircles` · Exact arithmetic verifies all six spherical polynomials, 334 periodic breakpoints, 63 gap inequalities and the parameter budgets. Auxiliary tests include 90 graph risks, 15,354 clipping examples and two exact 36-row changes of basis.

```sh
python3 check.py &&
python3 challenge.py
```

### [Relativistic optics](studies/snapshot/README.md)

`snapshot` · Direct integration at 42 settings, 24,555 perturbed return samples and 46,020 rotated disk tests challenge the estimates. A separate control loses angular precision when the contraction rates are too far apart.

```sh
python3 check.py &&
python3 challenge.py
```

### [Stochastic fluid dynamics](studies/transport/README.md)

`transport` · Exact fractions check 4,116 ordered frequency shifts and 1,026 shear projection cases. Two formulas for Brownian exit agree at 26 deformation scales.

```sh
python3 check.py &&
python3 challenge.py
```

### [Fluid dynamics](studies/vortex/README.md)

`vortex` · Two smooth stretching vortices give exact ordinary and optimal variance. Independent quadrature and a radial moment equation check 24 stretch factors in each. A three-dimensional test checks all 81 gradient covariance entries and 500 ordered products.

```sh
python3 check.py &&
python3 challenge.py
```

### [Algorithms](studies/sparserows/README.md)

`sparserows` · Rational arithmetic checks every one of 16,384 binary basis coefficients, all seven price bounds, the moment estimates and the 28 charges. Three perturbed certificates are rejected.

```sh
python3 check.py &&
python3 challenge.py
```

### [Markov chains](studies/incidence/README.md)

`incidence` · Exact elimination checks 4,340 inequalities on seven chains. A second computation checks all 28 coefficients in the polynomial proof and rejects two false simplifications.

```sh
python3 check.py &&
python3 challenge.py
```

### [Stochastic fluid dynamics](studies/noisy/README.md)

`noisy` · Exact rational Fourier tests check 612 output modes and detect 12 omitted terms. Nine adaptive probability trees test overlapping trial windows, with 30 offset checks. An energy cycle tests how close the waiting-time bound can be.

```sh
python3 check.py &&
python3 challenge.py
```

### [Celestial mechanics](studies/duplex/README.md)

`duplex` · Inverts the Kepler time equation, checks two-ended phase cancellation, decodes trial numbers and tests exact finite probability tables.

```sh
python3 check.py &&
python3 challenge.py
```

### [Algorithms](studies/threeprice/README.md)

`threeprice` · Exact rational interpolation checks 5,184 basis coefficients. An independent calculation rejects four near misses, and a relaxed numerical example comes within two hundred-billionths of the price ceiling.

```sh
python3 check.py &&
python3 challenge.py
```

### [Magnetohydrodynamics](studies/induction/README.md)

`induction` · Exact Fourier sums check 729 output modes and opposite energy transfers. Rational arithmetic checks 202 matrix inequalities and encloses the decay coefficient between 0.00073197938593 and 0.00073197938594.

```sh
python3 check.py &&
python3 challenge.py
```

### [Probability](studies/mixing/README.md)

`mixing` · Compares 60 power norms, 12 total variation values and 12 information measurements with a solvable reflected model. A separate integration checks 42 height and time pairs before exit.

```sh
python3 check.py &&
python3 challenge.py
```

### [Solar system gravity](studies/belt/README.md)

`belt` · Reconstructs the scores in five models and checks all 6,998 intervals per model using the supplied tables. The optional full run starts from the archived transits, refits 3,437 orbits and repeats the analysis with half-size integration steps.

```sh
python3 check.py &&
python3 challenge.py
```

### [Singularity formation](studies/multisite/README.md)

`multisite` · Compares two exact solutions of 45 finite transfer problems and checks 240 changes of variables. A further 216 heat-flow probes test a possible flaw in the continuity argument.

```sh
python3 check.py &&
python3 challenge.py
```

### [Climate attribution](studies/thermostat/README.md)

`thermostat` · The offline check reconstructs the attributions from 17 saved trajectories per scenario. A separate full run tested 49,152 direct simulations across three scenarios. The largest annual difference was below five quadrillionths of a degree.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Time-delay cosmography](studies/sheargap/README.md)

`sheargap` · Interval arithmetic verifies twelve nonlinear systems and inequalities over all radii. A separate smooth example solves fifteen equations and matches the shear throughout the observed part of the halo.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 challenge.py
```

### [Quantum information](studies/qubitnoise/README.md)

`qubitnoise` · A direct 108-digit matrix calculation checks both effects, complete and partial dephasing, amplitude damping and a measurement followed by state preparation.

```sh
python3 check.py &&
uv run --python 3.12 balls.py &&
python3 challenge.py
```

### [Delivery scheduling](studies/dispatch/README.md)

`dispatch` · Checks every tie choice on 41,496 inputs, then tests larger examples with ratios approaching 1.5 and verifies the rounding bounds on a rational grid.

```sh
python3 check.py
```

### [Fatigue monitoring](studies/rainflow/README.md)

`rainflow` · The continuation test compares 304,045 pairs of histories over small grids. It also checks 58,504 pairs from the lower bound. Other tests check ordered segment storage, cycle counting and the optimized curve.

```sh
python3 check.py &&
python3 rain_xu.py &&
python3 rain_increments.py &&
python3 packing.py &&
python3 challenge.py
```

### [Statistical physics](studies/mobius/README.md)

`mobius` · Direct counts checked all 54,792 small configurations. Exact calculations on 36 rectangles tracked the zeros. In the tested squares of side three to eight the complex pair moved from 108 to over five million units from zero. We also checked 400,000 simulations and low-lying reflection signs through eleven rows.

```sh
python3 check.py --sample &&
uv run --python 3.12 law.py &&
uv run --python 3.12 zeros.py &&
uv run --python 3.12 reflection.py &&
uv run --python 3.12 sturm.py
```

### [Phase transitions on curved surfaces](studies/cusp/README.md)

`cusp` · We checked the reflected waves by two methods at five levels and six numerical runs of the transition profile. For the simplest surface, the predicted energy gain divided by its exponential scale approaches 0.131921. The calculation checks the ingredients of this limit. At level 6, which has four ends, two sign patterns compete. In direct numerical solutions the predicted pattern gained 6.703 times as much energy as its rival. The predicted limit is 6.705.

```sh
uv run --python 3.12 --with mpmath==1.3.0 check.py
```

### [Nonlinear dynamics](studies/twist/README.md)

`twist` · We restored the connection in the original clock equations for four transitions on rings of 64 to 512 clocks. On a 512-clock ring with one turn, the advance was 0.7499877 coupling times. The answer changes on either side of that threshold.

```sh
uv run --python 3.12 check.py
```

### [Gravitational waves](studies/kerr/README.md)

`kerr` · Both verification rounds, the stored wave calculations, reconstruction bounds, orbit checks, direct horizon shooting and Lean. Full flux generation is separate.

```sh
sh publication/run.sh &&
uv run --python 3.12 shooting.py
```

### [Random walks](studies/traps/README.md)

`traps` · All 35,960 placements on an 8-by-4 grid were checked. There are eight winners. On a 5-by-5 grid with the same four sensors the preferred layout changes with jump length, as confirmed by all 12,650 choices.

```sh
python3 check.py
```

### [Condensed matter](studies/crystal/README.md)

`crystal` · Saved raw aggregates, identities and transport checks. Full sampling is separate.

```sh
(cd crystal/direct &&
python3 aggregate.py) &&
(cd crystal/study &&
for f in verify center filling cusp; do uv run --python 3.12 "$f.py" || exit 1; done)
```

### [Quantum dynamics](studies/scar/README.md)

`scar` · For a six-site chain we applied the full 729-dimensional evolution. The hardest infinitesimal error fell by half after 8,874 iterations at step size 1/80. The leading formula predicted 8,872.28.

```sh
uv run --python 3.12 check.py
```

### [Oceanography](studies/rossby/README.md)

`rossby` · Saved counts, arithmetic and signed checks, plus small direct counts. See the full protocol for the large sweep.

```sh
python3 compare.py &&
python3 signed.py &&
python3 arithmetic.py &&
python3 demo/reproduce.py
```

### [Astronomical imaging](studies/ghost/README.md)

`ghost` · We checked 1,743 empty positions two ways and simulated 1,024 exposures at each of three frame counts. A target in the hardest spot moved from below to above the strongest false signal on the predicted sides of the threshold. In a separate test the simple decoder missed a faint source in all 500 trials. A decoder that corrects for the known shadows found it in 499.

```sh
uv run --python 3.12 --with numpy==2.3.5 python check.py
```

### [Number theory](studies/ford/README.md)

`ford` · We compared two calculations. The first adds up the segments inside the circles. The second adds up repeating patterns. At a spacing of 12 the predicted correlation was 0.1182. The shorter scan gave 0.0801 and the longer one gave 0.1173. The one-sixth limit takes a growing spacing too.

```sh
uv run --python 3.12 --with numpy==2.6.0 python check.py
```

### [Astronomical imaging](studies/crescent/README.md)

`crescent` · We checked the optimum with rational arithmetic, then integrated finite examples another way. For patterns of degree 32, with features roughly six degrees across, and no background light, a crescent about 9.5 degrees wide gave 25.7 times the information of the half-lit view. With background at 1% of the half-lit signal it gave 3.4 times. A wider crescent of about 23 degrees gave 5.8.

```sh
python3 check.py
```

### [Statistical physics](studies/heading/README.md)

`heading` · We checked 2,000 reconstructions and simulated 40,000 randomly turning paths per test size. With a progressively more precise heading, 18.96% passed the mathematical test. The limit is 19.04%. Treating the number of turns and the last turn’s timing as independent gave 30.85%.

```sh
uv run --python 3.12 check.py &&
python3 windows.py
```

### [Gas dynamics](studies/scatter/README.md)

`scatter` · Exact arithmetic certifies 2,022 pieces of the upper boundaries for 75 eligible squared radii through 100. Three indices go below the lower continuum limit. Two go above its upper limit. They represent three distinct shapes after rescaling.

```sh
uv run --python 3.12 check.py
```

### [Voting theory](studies/percentile/README.md)

`percentile` · Exact checks covered 209 score vectors, 555 examples reaching a factor of five, and 22,189 small ballot profiles. The program uses all candidate subsets for matching and shortest paths for distances.

```sh
python3 check.py &&
uv run --python 3.12 challenge.py
```

### [Quantum Hall physics](studies/hall/README.md)

`hall` · We calculated 40 Hall labels directly from the quantum states and certified six bounds by covering the whole map in small squares. With cell sizes through 1,024 the scaled radius lies between 0.778921 and 0.780782. Its limit is about 0.774962. With only sizes from 512 to 1,024 it is still about 1.7 percent below its limit. The computation is a consistency check. The constants come from the proof.

```sh
uv run --python 3.12 check.py
```

### [Ultrafast optics](studies/induced/README.md)

`induced` · A polynomial response that is nonzero almost everywhere gives identical signals for two different pulses in 39 test slices. In the wave model, inputs that differ up to 0.6 and reach 1 give signals that differ up to 1.6. Balfagon’s code tests the same edges and finds the same constant.

```sh
python3 check.py
```

### [Discrete geometry](studies/paths/README.md)

`paths` · Small examples and interval bounds using two quadrature methods.

```sh
python3 compare.py &&
uv run --python 3.12 bounds.py &&
uv run --python 3.12 gauss.py
```

### [3D printing](studies/scaffolds/README.md)

`scaffolds` · A separate search matched all 220 test cases. At four contacts the greedy rule used 60.25 units and the best arrangement used 59. At eight contacts an optimized tree used 47 units, compared with 192 for straight posts.

```sh
python3 check.py
```

### [Quantum dynamics](studies/watch/README.md)

`watch` · The code checked 10,328 restrictions on the possible waves. A timing control breaks the guarantee by making different waves look identical. For the waiting time we wrote down a wave that the ten-step loop almost never sees and bounded how fast repeated checks can catch it.

```sh
python3 check.py
```

### [Mathematical origami](studies/origami/README.md)

`origami` · The checker ignores the face labels and counts the cubes directly for six through twelve creases. A four-crease sheet has 24 three-dimensional cubes, showing why the general formula starts at six.

```sh
python3 check.py
```

### [Space geodesy](studies/flyby/README.md)

`flyby` · At degree ten one flight path detects 94 of 121 combinations. A second coplanar arc raises the number to 118. A known nonzero spin raises it to 121 for one arc. Exact arithmetic verifies these counts, and a slow-spin case shows how small the remaining signal can be.

```sh
python3 check.py
```

### [Quantum computing](studies/pulses/README.md)

`pulses` · Rational certificates, block identities and a numerical benchmark.

```sh
python3 verify.py &&
python3 blocks.py &&
uv run --python 3.12 benchmark.py &&
uv run --python 3.12 pulse_history.py &&
uv run --python 3.12 pulse_virtual.py
```

### [Geometry and gas simulations](studies/shells/README.md)

`shells` · Two coefficient calculations agreed at a million starting indices and 78,497 odd primes. We also checked 1,992 instances by directly counting grid points.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 products.py
```

### [Fluid dynamics](studies/ripples/README.md)

`ripples` · The limiting height is −0.350784 times the first wave. In the published geometry, doubling the cutoff in the nonlinear solver takes the off-grid residual from 2.32 × 10⁻⁹ to 9.25 × 10⁻¹⁵.

```sh
python3 check.py &&
PYTHONDONTWRITEBYTECODE=1 uv run --python 3.12 branches.py
```

### [Astronomical optics](studies/coronagraph/README.md)

`coronagraph` · A rational calculation checks the uniform-disk design. An independent calculation encloses the optima for four nonzero stellar radii, checking every point on each disk and including bounds for omitted modes.

```sh
python3 check.py &&
python3 flat.py &&
uv run --python 3.12 finite.py
```

### [Statistical physics](studies/magnet/README.md)

`magnet` · The code checked 8,184 bond words and 8,192 spin configurations for the last pair. At one setting the three-step correlations were about −0.0283 and +0.0258. A separate exact calculation repeated the pattern four times.

```sh
python3 check.py
```

### [Electrical engineering](studies/pickup/README.md)

`pickup` · We tested 1,540 weighted networks and three sizes of close-packed coil. Reversing just one sign still failed on the seven-turn example, regardless of winding order. In the energy-consistent alternative, positive resistance makes every nonconstant mode decay.

```sh
python3 check.py
```

### [Composite structures](studies/laminate/README.md)

`laminate` · Two enumerations find 29,505 ways to group the layers at the exact minimum. A separate search minimizes the spread for thinner stacks, then checks the stiffness integrals with exact fractions.

```sh
python3 check.py &&
uv run --python 3.12 crosscheck.py &&
python3 laminate_tolerance.py
```

### [Exoplanet surveys](studies/cadence/README.md)

`cadence` · Analytic schedule checks, archived catalogue comparison, uncertainty ranges and sensitivity threshold.

```sh
python3 survey.py &&
uv run --python 3.12 compare.py &&
uv run --python 3.12 second.py &&
uv run --python 3.12 blocks.py &&
uv run --python 3.12 catalogue.py &&
uv run --python 3.12 popcheck.py &&
uv run --python 3.12 ranges.py &&
uv run --python 3.12 ranges.py --check &&
python3 threshold.py
```

### [Computer networks](studies/polarfly/README.md)

`polarfly` · Checks 344,904 small cases and 1,950 exact comparisons for the fixed number of surviving cables. Two simulations with 20,000 trials each illustrate how conservative the bounds are.

```sh
python3 check.py &&
python3 polar_quota.py &&
python3 polar_paths.py
```

### [Wireless scheduling](studies/updates/README.md)

`updates` · An independent calculation recovered the same average and both price endpoints in 2,130 cases. The four examples with positive correlation are computed directly one slot at a time.

```sh
python3 check.py &&
uv run --python 3.12 recheck.py &&
python3 changes.py &&
python3 updates_priority.py &&
uv run --python 3.12 updates_blocks.py
```

### [Statistical physics](studies/flight/README.md)

`flight` · Simulated motion on the covering plane, different tail regimes and a coarse-observation control.

```sh
uv run --python 3.12 test.py &&
uv run --python 3.12 regimes.py &&
uv run --python 3.12 adversary.py
```

### [Neutrino astrophysics](studies/neutrinos/README.md)

`neutrinos` · The formula and a separate disk-intersection method agree on 420 flux pairs. The higher-moment example allows at most 12.237973% common mass. An explicit arrangement of beams reaches the bound.

```sh
python3 check.py
```

### [Materials science](studies/powder/README.md)

`powder` · Direct counts of lattice points reproduce 156 indistinguishable pairs up to the final reading and recover 780 signed mixtures exactly. Two independent methods also agree on the first 50,000 coefficients produced by fitting the wrong lattice.

```sh
python3 check.py &&
python3 powder_noise.py
```

### [Wave optics](studies/talbot/README.md)

`talbot` · The exact search considered 1,142,245 extensions of partial phase sequences. A second method reproduced the first nine bandwidths. Increasing the phase tolerance to 9° can bring the shortcut back.

```sh
python3 check.py
```

### [Astronomical spectroscopy](studies/spectra/README.md)

`spectra` · The exact calculation and a direct fit of the full calibration model agree on both error limits across nine redshifts. One published observation lacked a different line from the best trio. Restricting the design to its nine listed transitions gives 1.478 parts per million.

```sh
python3 check.py &&
uv run --python 3.12 crosscheck.py &&
python3 hd_lines.py
```

### [Particle physics](studies/waves/README.md)

`waves` · Moment and infeasibility witnesses, a second verifier and numerical checks.

```sh
uv run --python 3.12 proof.py &&
uv run --python 3.12 independent.py &&
uv run --python 3.12 numeric.py &&
python3 shells.py &&
uv run --python 3.12 scan.py
```

### [Exoplanets](studies/shadow/README.md)

`shadow` · Across a patch of the star the masks differ in opacity by 48% of the full scale on average. Their missing light differs by less than 54 parts per trillion of the first mask’s signal. Exact bounds cover the whole interval. We checked 2,417 positions by a second integration method.

```sh
python3 check.py &&
uv run --python 3.12 recheck.py &&
uv run --python 3.12 shadow_error.py
```

### [Mechanical design](studies/supports/README.md)

`supports` · A separate calculation builds the possible force combinations for each failure set. It checks exact distances on a hexagon, two different limiting directions for sixteen supports and an error test on 128 uneven layouts.

```sh
python3 check.py
```

### [Ionospheric sounding](studies/plasma/README.md)

`plasma` · The two synthetic atmospheres have identical timing at the reference frequency. For one shallow ray, a one-percent shift gives a first-order difference of about 45 trillionths of a second. We checked the reconstruction with 59 exact examples and integrated the two ray paths directly.

```sh
python3 check.py
```

### [Heat transfer](studies/diode/README.md)

`diode` · The four-layer ratio lies between 21.402 and 21.403. All 23 different orders of the same layers give less than 8.339 in the designated direction. The paper supplies bounds for other numbers of materials.

```sh
python3 check.py
```

### [Vibration control](studies/shaping/README.md)

`shaping` · Four optimal designs checked over continuous intervals, including three with uneven spacing. The script encloses the impulse times and weights and checks the separating function between impulses.

```sh
python3 check.py &&
uv run --python 3.12 shaping_offgrid.py
```

### [Cosmology](studies/sky/README.md)

`sky` · Likelihood identities, mixed wavelengths, direct integration and counterexamples.

```sh
python3 exact.py &&
uv run --python 3.12 broad.py &&
uv run --python 3.12 direct.py &&
uv run --python 3.12 attack.py
```

### [Computational geophysics](studies/rockloss/README.md)

`rockloss` · Exact fractions enclose all the peaks for three through eight variables. A separate calculation plugs the mechanical parameters back into the model at 2,001 frequencies for three loss strengths.

```sh
python3 check.py
```

### [Quantum optics](studies/photon/README.md)

`photon` · Harmonic bounds, limiting cases, inversion, calibration and finite examples.

```sh
uv run --python 3.12 pair.py &&
uv run --python 3.12 bounded.py &&
uv run --python 3.12 essential.py &&
uv run --python 3.12 inverse.py &&
python3 calibration.py &&
python3 quickcheck.py
```

### [Radio astronomy](studies/helicity/README.md)

`helicity` · Reversing the loop gave the same polarized signal at nine directions and five frequencies to better than one part in 100 billion in normalized units. A small added field that opened the curve gave a clear difference. A separate example preserves even the field at both faces.

```sh
python3 check.py
```

### [Cosmic microwave background](studies/dustscreen/README.md)

`dustscreen` · The replay checks nine combinations of channel sets and error limits. It bounds the whole allowed range of dust temperatures and spectra. With a 5 nanokelvin allowance the guaranteed gain from adding 270 GHz is under 0.0005 nanokelvin.

```sh
python3 check.py
```

### [Fair division](studies/faircuts/README.md)

`faircuts` · We tested 18,414 ordered cases and separately minimized the cut count over all divisions in 7,154 cases. Both tests include ratios between whole numbers. The paper also covers division of goods with the corresponding fairness condition.

```sh
python3 check.py &&
python3 faircuts_extension.py
```

### [Materials science](studies/cell/README.md)

`cell` · Tests the stored enclosure results, exact examples and interactive calculator. Regenerating the large grids is separate.

```sh
python3 certificate.py &&
python3 test_exact.py &&
node verifywidget.cjs
```

### [Radio astronomy](studies/radiopair/README.md)

`radiopair` · At a central frequency of 1 GHz the predicted changes for one full cycle are 2.235 MHz down and 2.247 MHz up. Direct wave integration and the two-ray approximation agree to within 0.000019 in normalized field.

```sh
python3 check.py
```

### [Mathematical crystallography](studies/lattice/README.md)

`lattice` · We compared direct sums over grid points with a separate Fourier calculation and checked how the value changes under reflection and a change of grid basis.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 lattice_noise.py
```

### [Quantum dynamics](studies/spin/README.md)

`spin` · Polynomial recurrence, stored prime results and spin dynamics.

```sh
uv run --python 3.12 polynomial.py &&
python3 check.py &&
uv run --python 3.12 motion.py
```

### [Wave sensing](studies/echo/README.md)

`echo` · Geometry and classification checks, the rank certificate and numerical sensing experiments.

```sh
python3 geometry.py &&
uv run --python 3.12 classify.py &&
uv run --python 3.12 ramification.py &&
uv run --python 3.12 independent.py &&
uv run --python 3.12 certify.py &&
uv run --python 3.12 experiment.py &&
uv run --python 3.12 counter.py &&
uv run --python 3.12 steer.py
```

### [Quantum chaos](studies/cavity/README.md)

`cavity` · Mode controls plus initial and held-out detector calculations. Requires a C++17 compiler.

```sh
c++ -O3 -std=c++17 -shared -fPIC bessel.cpp -o bessel.so &&
uv run --python 3.12 controls.py &&
uv run --python 3.12 detector.py &&
uv run --python 3.12 detector.py --holdout
```

### [Combinatorics](studies/ring/README.md)

`ring` · Curve data, group tests and statistics on the stored prime survey.

```sh
python3 frob.py &&
uv run --python 3.12 check.py &&
python3 stats.py
```
