# Reproducing the research

[Collection](README.md) · [Lean index](formal/README.md) · [Source statements](studies/source/README.md)

## Three ways to check a result

1. Run `python3 scripts/check.py` with Python 3.11 or later. This verifies study manifests where supplied, checks the theorem registry and compares selected certificate inputs against the tables. Keep assertions enabled.
2. With [Elan](https://github.com/leanprover/elan) installed, `lake build` builds the collection. Then `python3 scripts/check.py --lean` rechecks each Lean file separately, including axiom reports. The allowable standard axioms are `propext`, `Classical.choice` and `Quot.sound`.
3. Install [uv](https://docs.astral.sh/uv/), a C++17 compiler, Node.js, [Tectonic](https://tectonic-typesetting.github.io/) and the tools above. Use a Unix shell with `shasum`. Run `python3 scripts/replay.py echo` for a single study, or `python3 scripts/replay.py` for the selected checks across all studies. By default the runner handles two studies at a time. Set `JOBS=1` for sequential execution. Logs go to `tmp/replay/`. The first run can download toolchains and Python packages.

The commands below run inside temporary copies of the indicated study folders. The longer instructions linked in each heading include additional computations, such as the full array search and raw-data analysis. Some computations need substantial time or memory. The script tests the archived work. Its success establishes that the listed commands completed with their assertions enabled. Independent verification of the proofs and priority requires further work.

## Rebuild the collection

- `python3 scripts/readme.py` regenerates the indexes and study guides from [catalog.json](catalog.json). Use `--check` to verify the checked-in copies.
- `uv run --python 3.12 press/build.py` typesets the papers prepared for this collection including the Roman report, regenerates the figures, then binds those PDFs with the six earlier papers. It uses Pandoc, ReportLab, pypdf and Tectonic. With a populated TeX cache, add `--offline` to avoid TeX downloads. Use `--bind-only` to build the volume from existing PDFs. The script checks all internal links after binding.
- `uv run --python 3.12 scripts/references.py --check` compares the [source index](REFERENCES.md) with the links embedded in all study PDFs. Update the [title list](press/titles.json) for any new or removed identifiers and omit `--check` to regenerate the index.
- Earlier articles retain their original PDFs and LaTeX sources. For those six see the study-specific manuscript instructions. The [pinned revisions](sources.json) also identify the Roman source archive.
- `python3 scripts/site.py` writes the static landing page using the same catalogue. Run `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs` to preview it at <http://127.0.0.1:8000/>. GitHub Pages serves `/docs` from the main branch.
- `python3 scripts/art.py` redraws the study covers. `python3 scripts/check_site.py` checks all internal links in the generated pages, the cover files and the dimensions of the sharing image. Each illustration is a schematic. The interactive figures explain their data and assumptions.
- For browser tests install Playwright for Node.js with Chromium and WebKit, then serve the site as above. Run `node scripts/browser.cjs` to test the catalogue, navigation, calculators and layouts. Run `node scripts/preview.cjs` to refresh the sharing card from the local preview.

The papers and guide files document which assumptions are required. The [release audit](studies/source/README.md) is a separate check on the form of six exported statements.

## Checks by study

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

### [Classical mechanics](studies/billiards/README.md)

`billiards` · Finite placement bounds, profiles, sign checks, rational rates and precision tests.

```sh
python3 exact.py &&
uv run --python 3.12 certify.py &&
uv run --python 3.12 finite_bound.py &&
python3 profiles.py &&
uv run --python 3.12 cross_window.py &&
uv run --python 3.12 signs.py &&
python3 rational_rate.py &&
python3 precision.py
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

### [Gravitational waves](studies/kerr/README.md)

`kerr` · Both verification rounds, the stored wave calculations, reconstruction bounds, orbit checks and Lean. Full flux generation is separate.

```sh
sh publication/run.sh
```

### [Signal processing](studies/antennas/README.md)

`antennas` · Stored optimal layouts, failure checks and signal simulation controls. The two full enumerations are separate.

```sh
python3 verify.py &&
(cd census &&
python3 reliability.py) &&
(cd experiment &&
uv run --python 3.12 validate.py)
```

### [Quantum dynamics](studies/spin/README.md)

`spin` · Polynomial recurrence, stored prime results and spin dynamics.

```sh
uv run --python 3.12 polynomial.py &&
python3 check.py &&
uv run --python 3.12 motion.py
```

### [Cosmology](studies/sky/README.md)

`sky` · Likelihood identities, mixed wavelengths, direct integration and counterexamples.

```sh
python3 exact.py &&
uv run --python 3.12 broad.py &&
uv run --python 3.12 direct.py &&
uv run --python 3.12 attack.py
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

### [Combinatorics](studies/ring/README.md)

`ring` · Curve data, group tests and statistics on the stored prime survey.

```sh
python3 frob.py &&
uv run --python 3.12 check.py &&
python3 stats.py
```

### [Oceanography](studies/rossby/README.md)

`rossby` · Saved counts, arithmetic and signed checks, plus small direct counts. See the full protocol for the large sweep.

```sh
python3 compare.py &&
python3 signed.py &&
python3 arithmetic.py &&
python3 demo/reproduce.py
```

### [Materials science](studies/cell/README.md)

`cell` · Tests the stored enclosure results, exact examples and interactive calculator. Regenerating the large grids is separate.

```sh
python3 certificate.py &&
python3 test_exact.py &&
node verifywidget.cjs
```

### [Quantum chaos](studies/cavity/README.md)

`cavity` · Mode controls plus initial and held-out detector calculations. Requires a C++17 compiler.

```sh
c++ -O3 -std=c++17 -shared -fPIC bessel.cpp -o bessel.so &&
uv run --python 3.12 controls.py &&
uv run --python 3.12 detector.py &&
uv run --python 3.12 detector.py --holdout
```

### [Discrete geometry](studies/paths/README.md)

`paths` · Small examples and interval bounds using two quadrature methods.

```sh
python3 compare.py &&
uv run --python 3.12 bounds.py &&
uv run --python 3.12 gauss.py
```

### [Quantum computing](studies/pulses/README.md)

`pulses` · Rational certificates, block identities and a numerical benchmark.

```sh
python3 verify.py &&
python3 blocks.py &&
uv run --python 3.12 benchmark.py
```

### [Condensed matter](studies/crystal/README.md)

`crystal` · Saved raw aggregates, identities and transport checks. Full sampling is separate.

```sh
(cd crystal/direct &&
python3 aggregate.py) &&
(cd crystal/study &&
for f in verify center filling cusp; do uv run --python 3.12 "$f.py" || exit 1; done)
```

### [Statistical physics](studies/flight/README.md)

`flight` · Simulated motion on the covering plane, different tail regimes and a coarse-observation control.

```sh
uv run --python 3.12 test.py &&
uv run --python 3.12 regimes.py &&
uv run --python 3.12 adversary.py
```

### [Geometry](studies/geodesic/README.md)

`geodesic` · Typesets the analytic argument. Use the Lean file for the finite identities. The spectral estimates require mathematical review.

```sh
cd paper &&
tectonic paper.tex
```

### [Observational astronomy](studies/roman/README.md)

`roman` · Recomputes selections and measurement summaries from tables. The linked image archive provides the full imaging workflow.

```sh
python3 check.py
```

### [Geometry and gas simulations](studies/shells/README.md)

`shells` · Two coefficient calculations agreed at a million starting indices and 78,497 odd primes. We also checked 1,992 instances by directly counting grid points.

```sh
uv run --python 3.12 check.py &&
uv run --python 3.12 products.py
```

### [Exoplanets](studies/shadow/README.md)

`shadow` · Across a patch of the star the masks differ in opacity by 48% of the full scale on average. Their missing light differs by less than 54 parts per trillion of the first mask’s signal. Exact bounds cover the whole interval. We checked 2,417 positions by a second integration method.

```sh
python3 check.py &&
uv run --python 3.12 recheck.py
```

### [Wireless scheduling](studies/updates/README.md)

`updates` · We checked 4,016 schedules with two wait lengths and made 49,128 comparisons allowing other waits. We found a counterexample for strict deadlines. The best average can still mean more readings that arrive too late.

```sh
python3 check.py &&
uv run --python 3.12 recheck.py
```

### [Optical interferometry](studies/triangle/README.md)

`triangle` · We compared every pair and triple of points in the two images, including 512 ordered triples per image. With one unequal triangle the real parts of the signals differ by exactly 5/162.

```sh
python3 check.py
```

### [Wave optics](studies/talbot/README.md)

`talbot` · The exact search considered 1,142,245 extensions of partial phase sequences. A second method reproduced the first nine bandwidths. Increasing the phase tolerance to 9° can bring the shortcut back.

```sh
python3 check.py
```

### [Gravitational lensing](studies/lensmap/README.md)

`lensmap` · Earlier work had already shown ambiguity along any finite list of straight paths. We checked that construction and extended it to very low surface density. We also found a false match using just seven samples, a warning that the positive result assumes continuous data.

```sh
python3 check.py
```

### [Computer networks](studies/polarfly/README.md)

`polarfly` · The pair census covers 492,528 pairs. We checked every one of 512 link patterns on the smallest graph and compared the exact rational calculation with the integer certificate in Lean.

```sh
python3 check.py
```

### [Power engineering](studies/radial/README.md)

`radial` · All 4,096 small systems of pair constraints give the expected solution counts. The separate electrical test computes losses for every one of 3,723 spanning trees on two small grids.

```sh
python3 check.py
```

### [Statistical physics](studies/mobius/README.md)

`mobius` · All 54,792 small configurations agree with direct path counts. A separate 400,000 simulations across four aspect ratios and two resolutions test the limiting predictions.

```sh
python3 check.py --sample
```

### [Neutrino astrophysics](studies/neutrinos/README.md)

`neutrinos` · The formula and a separate disk-intersection method agree on 420 flux pairs. The higher-moment example allows at most 12.237973% common mass. An explicit arrangement of beams reaches the bound.

```sh
python3 check.py
```

### [Radio astronomy](studies/radiopair/README.md)

`radiopair` · At a central frequency of 1 GHz the predicted changes for one full cycle are 2.235 MHz down and 2.247 MHz up. Direct wave integration and the two-ray approximation agree to within 0.000019 in normalized field.

```sh
python3 check.py
```

### [Sports scheduling](studies/fixture/README.md)

`fixture` · The four saved seasons improve the published comparison at 14, 16, 18 and 20 teams. Two counting programs agree and a separate enumeration checks 117,600 pairs of transitions. Lean checks the complete 20-team season.

```sh
python3 check.py
```

### [Materials science](studies/powder/README.md)

`powder` · Direct counts of lattice points reproduce 156 indistinguishable pairs up to the final reading and recover 780 signed mixtures exactly. Two independent methods also agree on the first 50,000 coefficients produced by fitting the wrong lattice.

```sh
python3 check.py
```

### [Fluid dynamics](studies/ripples/README.md)

`ripples` · The limiting height is −0.350784 times the first wave. In the published geometry, doubling the cutoff in the nonlinear solver takes the off-grid residual from 2.32 × 10⁻⁹ to 9.25 × 10⁻¹⁵.

```sh
python3 check.py &&
PYTHONDONTWRITEBYTECODE=1 uv run --python 3.12 branches.py
```

### [Robotics](studies/pose/README.md)

`pose` · All 126 ways of keeping five of nine pairs recover three test poses exactly. The replay also recovers a pose for all 36 ways of placing two wrong readings. With eight pairs it builds an ambiguity.

```sh
python3 check.py
```

### [Gravitational-wave astronomy](studies/pulsars/README.md)

`pulsars` · For three pulsars, two positive model skies give exactly the same pair signals yet differ in total power by a factor of 8/7. Direct polarization calculations at 8,192 directions check the response formula.

```sh
python3 check.py
```

### [Energy storage](studies/leakage/README.md)

`leakage` · The replay compares the rule with 16,502 checks of the corners of feasible regions and tests 726 decisions against deliberately conflicting futures. A four-bit forecast always suffices with the stated 6.25% reserve.

```sh
python3 check.py
```

### [Vibration control](studies/shaping/README.md)

`shaping` · For four harmonics the optimal command takes 1.6 fundamental periods, compared with 2.083 for four filters in series. A second numerical integration checks 72 values and the sign rule passes 810 progression cases.

```sh
python3 check.py
```

### [Statistical physics](studies/alias/README.md)

`alias` · An independent calculation combines two Poisson jump counts. It gives a probability distance of about 2.27 × 10⁻⁸ at the first interval. The second produces a measurable sine average of about 0.001418.

```sh
python3 check.py
```

### [Geometry and number theory](studies/compass/README.md)

`compass` · Five angular tests on 126,931 occupied rings across 512 forms gave 634,655 nonzero sums. Changing to a lower frequency produced 1,822 exact zeros where the field symmetry permits them.

```sh
python3 check.py
```

### [Planetary science](studies/albedo/README.md)

`albedo` · All 40,320 permutations of eight latitude ranks reproduce the small-grid optimum. Exact bounds enclose the continuous optimum. A second pair that reflects between 10% and 90% locally still differs by more than nine percentage points.

```sh
python3 check.py
```

### [Cosmology](studies/horizons/README.md)

`horizons` · CAMB calculations at three table resolutions match all three target reductions to within one part in a million. In that example the predicted angle of the sound pattern is 6.95% too small compared with the reference. The example fails that extra test.

```sh
uv run --python 3.12 check.py
```

### [Random walks](studies/traps/README.md)

`traps` · All 35,960 placements on an 8-by-4 grid were checked. There are eight winners. On a 5-by-5 grid with the same four sensors the preferred layout changes with jump length, as confirmed by all 12,650 choices.

```sh
python3 check.py
```

### [Heat transfer](studies/diode/README.md)

`diode` · The four-layer ratio lies between 21.402 and 21.403. All 23 different orders of the same layers give less than 8.339 in the designated direction. The paper supplies bounds for other numbers of materials.

```sh
python3 check.py
```

### [Phase transitions on curved surfaces](studies/cusp/README.md)

`cusp` · We checked the reflected waves by two methods at five levels and six numerical runs of the transition profile. For the simplest surface, the predicted energy gain divided by its exponential scale approaches 0.131921. The calculation checks the ingredients of this limit.

```sh
uv run --python 3.12 --with mpmath==1.3.0 check.py
```

### [Public transport](studies/timetable/README.md)

`timetable` · Two solvers agreed with exhaustive enumeration on 480 examples. A second check allowed half-ticks and fractional costs on 95 more networks. The large-period test used 102 events with a repeat period over a quadrillion ticks.

```sh
python3 check.py &&
uv run --python 3.12 crosscheck.py
```

### [Astronomical spectroscopy](studies/spectra/README.md)

`spectra` · The exact calculation and a direct fit of the full calibration model agree on both error limits across nine redshifts. One published observation lacked a different line from the best trio. Restricting the design to its nine listed transitions gives 1.478 parts per million.

```sh
python3 check.py &&
uv run --python 3.12 crosscheck.py
```

### [Composite structures](studies/laminate/README.md)

`laminate` · The search found 29,505 partitions at 128 layers. Only one can achieve eight right-angle transitions. A direct integration over 97 directions confirmed equal response for the new stack and exposed a difference in the 48-layer comparison.

```sh
python3 check.py &&
uv run --python 3.12 crosscheck.py
```

### [Nonlinear dynamics](studies/twist/README.md)

`twist` · We restored the connection in the original clock equations for four transitions on rings of 64 to 512 clocks. On a 512-clock ring with one turn, the advance was 0.7499877 coupling times. The answer changes on either side of that threshold.

```sh
uv run --python 3.12 check.py
```

### [Astronomical optics](studies/coronagraph/README.md)

`coronagraph` · Rational bounds put the limiting ratio between 34.26 and 34.27. In a small finite example, if the actual radius was 20% larger than assumed, the comparison filter passed 4.57 times as much light at that same outer edge.

```sh
python3 check.py
```

### [Quantum dynamics](studies/watch/README.md)

`watch` · The code checked 10,328 restrictions on the possible waves. A timing control breaks the guarantee by making different waves look identical. The proof gives eventual detection and leaves open how quickly it happens on a large grid.

```sh
python3 check.py
```

### [Ionospheric sounding](studies/plasma/README.md)

`plasma` · The two synthetic atmospheres have identical timing at the reference frequency. For one shallow ray, a one-percent shift gives a first-order difference of about 45 trillionths of a second. We checked the reconstruction with 59 exact examples and integrated the two ray paths directly.

```sh
python3 check.py
```

### [Quantum Hall physics](studies/hall/README.md)

`hall` · We calculated 40 Hall labels directly from the quantum states and certified six bounds by covering the whole map in small squares. With cell sizes through 1,024 the scaled radius lies between 0.778921 and 0.780782. Its limit is about 0.774962.

```sh
uv run --python 3.12 check.py
```

### [Seismology](studies/shearlayers/README.md)

`shearlayers` · Exact arithmetic recovered four stacks from seven measurements. We tried two irregular sets of six, including a tight cluster. At the six selected channels both stacks agreed to within 4 parts in 100 trillion. At another frequency their lines were orthogonal.

```sh
python3 check.py &&
uv run --python 3.12 placement.py
```

### [Statistical physics](studies/magnet/README.md)

`magnet` · The code checked 8,184 bond words and 8,192 spin configurations for the last pair. At one setting the three-step correlations were about −0.0283 and +0.0258. A separate exact calculation repeated the pattern four times.

```sh
python3 check.py
```

### [Distributed computation](studies/averaging/README.md)

`averaging` · Of 1,679,616 eight-call schedules on four people, 888 give the exact average even after any one call is skipped. We tested the splitting rule on every one and checked larger protocols against one and two losses.

```sh
python3 check.py
```

### [Radio astronomy](studies/helicity/README.md)

`helicity` · Reversing the loop gave the same polarized signal at nine directions and five frequencies to better than one part in 100 billion in normalized units. A small added field that opened the curve gave a clear difference. A separate example preserves even the field at both faces.

```sh
python3 check.py
```

### [Fair division](studies/faircuts/README.md)

`faircuts` · We tested 18,414 ordered cases and separately minimized the cut count over all divisions in 7,154 cases. Both tests include ratios between whole numbers. The paper also covers division of goods with the corresponding fairness condition.

```sh
python3 check.py
```

### [Granular mechanics](studies/collapse/README.md)

`collapse` · Integer powers bracket both edges for block lengths 2 through 125. A separate simulation recovers 1,280 successive collisions for length 20 by always selecting the first pair to meet.

```sh
python3 check.py
```

### [Mechanical design](studies/supports/README.md)

`supports` · A separate calculation builds the possible force combinations for each failure set. It checks exact distances on a hexagon, two different limiting directions for sixteen supports and an error test on 128 uneven layouts.

```sh
python3 check.py
```

### [Mathematical origami](studies/origami/README.md)

`origami` · The checker ignores the face labels and counts the cubes directly for six through twelve creases. A four-crease sheet has 24 three-dimensional cubes, showing why the general formula starts at six.

```sh
python3 check.py
```

### [Computational geophysics](studies/rockloss/README.md)

`rockloss` · Exact fractions enclose all the peaks for three through eight variables. A separate calculation plugs the mechanical parameters back into the model at 2,001 frequencies for three loss strengths.

```sh
python3 check.py
```

### [Quantum many-body physics](studies/blockade/README.md)

`blockade` · Direct spin flips and backward projections through 18 sites check the counting method. Exact sums at up to 192 sites test the limiting formula. The relative squared error falls like the reciprocal of the chain length.

```sh
python3 check.py
```

### [Dark matter detection](studies/darkwind/README.md)

`darkwind` · Nine synthetic measurements recover the mass, mean velocity and spread. A ten-part-per-million perturbation in one input moves a five-date mass estimate from 100 to 101.33 GeV. A low-energy cutoff hides a whole range of velocities.

```sh
python3 check.py
```

### [Fatigue monitoring](studies/rainflow/README.md)

`rainflow` · The replay checks 255 families of states, compares 78,125 short histories to direct cycle counting and tries every small partition at five tolerances. Longer tests run the packed memory update.

```sh
python3 check.py
```

### [Stochastic thermodynamics](studies/pump/README.md)

`pump` · Exact ranks for 65,712 binary programs agree with the formula. Separate simulations of the changing probabilities test a triangle, a four-state pump and the effect of three locked barriers.

```sh
python3 check.py
```

### [Cosmic microwave background](studies/dustscreen/README.md)

`dustscreen` · The replay checks nine combinations of channel sets and error limits. It bounds the whole allowed range of dust temperatures and spectra. With a 5 nanokelvin allowance the guaranteed gain from adding 270 GHz is under 0.0005 nanokelvin.

```sh
python3 check.py
```

### [Gas dynamics](studies/scatter/README.md)

`scatter` · Exact arithmetic certifies 2,022 pieces of the upper boundaries for 75 eligible squared radii through 100. Three indices go below the lower continuum limit. Two go above its upper limit. They represent three distinct shapes after rescaling.

```sh
uv run --python 3.12 check.py
```

### [Interpretable machine learning](studies/stump/README.md)

`stump` · Exact polynomial bounds on 1,053 intervals place the fourth-power factor between 13.4802 and 13.4803. A separate five-feature example exceeds 13.47999 after allowing the centers to move.

```sh
python3 check.py
```

### [Kinetic theory](studies/corridors/README.md)

`corridors` · Exact counts of lattice points through squared length 4,096 check the four- and eight-dimensional identities. Direct enumeration checks small cases and a separate calculation tests the effect of averaging over obstacle sizes.

```sh
python3 check.py
```

### [Mathematical diffraction](studies/visible/README.md)

`visible` · We counted 161 allowed cells in a 15-by-15 test. The two predicted intensity numerators are about 0.382 and 2.618. A direct calculation at 1,189 frequencies agrees with the correction. Lean verifies the polynomial disagreement exactly.

```sh
python3 check.py
```

### [Gravitational-wave cosmology](studies/induced/README.md)

`induced` · For two inputs differing up to 0.6 with shared cutoff 1, direct integration puts the edge of disagreement at 1.6. With 96 input oscillations the largest difference at eleven output frequencies is about four ten-billionths in normalized units.

```sh
python3 check.py
```

### [Combinatorial reconfiguration](studies/slide/README.md)

`slide` · The replay checks every legal triple and every move on boards up to 21,306 spaces. Dropping one digit of the labeling creates 432 positions where only 288 were intended, including branches in the path.

```sh
python3 check.py
```

### [Network scheduling](studies/spiders/README.md)

`spiders` · Simulations checked every arm partition for 2 to 24 locations across delay bounds up to the network size, then 1,500 larger instances with varied delays. A published four-hub example breaks the guarantee.

```sh
python3 check.py
```

### [Statistical mechanics](studies/ladder/README.md)

`ladder` · Two independent calculations agree for every pattern through ten columns. Exact integration checks the conditional bound and every headcount comparison through fourteen columns. The proof covers all lengths.

```sh
python3 check.py
```

### [Black hole theory](studies/hyperhole/README.md)

`hyperhole` · Exact integer interval arithmetic checks both sides of each transition and two further pairs for wrapped horizons. The two plane thresholds are about 0.381206 and 0.007733 times the temperature at zero mass parameter.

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

### [Quantum transport](studies/clockwalk/README.md)

`clockwalk` · Two exact polynomial tests put the limiting standard deviation between 0.484846237 and 0.484846238. At 322 sites we separately verified a conservative finite guarantee using 1,008 choices of modes. A shortcut left 16 zero or repeated columns in a test that requires every remaining column to be distinct and nonzero.

```sh
python3 check.py
```

### [Warehouse logistics](studies/warehouse/README.md)

`warehouse` · Two methods agree on all 19 sets of visited locations on a small warehouse map. We checked 662 ways of adding route fragments. In 42 cases adding just one copy would have broken the return-trip guarantee.

```sh
python3 check.py
```

### [Astronomical imaging](studies/crescent/README.md)

`crescent` · We checked the optimum with rational arithmetic, then integrated finite examples another way. For patterns of degree 32, a crescent about 9.5 degrees wide gave 25.7 times the information of the half-lit view in the model.

```sh
python3 check.py
```

### [Space geodesy](studies/flyby/README.md)

`flyby` · At degree ten one flight path detects 94 of 121 combinations. A second coplanar arc raises the number to 118. A known nonzero spin raises it to 121 for one arc. Exact arithmetic verifies these counts, and a slow-spin case shows how small the remaining signal can be.

```sh
python3 check.py
```

### [3D printing](studies/scaffolds/README.md)

`scaffolds` · A separate search matched all 220 test cases. At four contacts the greedy rule used 60.25 units and the best arrangement used 59. At eight contacts an optimized tree used 47 units, compared with 192 for straight posts.

```sh
python3 check.py
```

### [Electrical engineering](studies/pickup/README.md)

`pickup` · We tested 1,540 weighted networks and three sizes of close-packed coil. Reversing just one sign still failed on the seven-turn example, regardless of winding order. In the energy-consistent alternative, positive resistance makes every nonconstant mode decay.

```sh
python3 check.py
```

### [Numerical integration](studies/corner/README.md)

`corner` · Two different tests certify the signs on continuous intervals. Four exact weight calculations reach the stated limits. A tempting alternative to the last test fails at a point between two values that both look safe.

```sh
python3 check.py
```

### [Signal processing](studies/polyspectra/README.md)

`polyspectra` · We found a seven-frequency example where every frequency appears but a sign is still ambiguous. At first coverage, 37 of 40 trials succeeded for complex signals of length 96, compared with two of 40 at length 12. The guarantee concerns the limit as signals grow.

```sh
python3 check.py
```

### [Planetary science](studies/tides/README.md)

`tides` · We checked the boundary by integrating a separate equation on 12 model interiors and testing 295 randomly layered planets in the relevant range. We also checked the two key polynomial signs with a second method.

```sh
python3 check.py
```

### [Quantum thermodynamics](studies/catalyst/README.md)

`catalyst` · We tried all 40,320 ways to permute eight joint states at each of three temperature settings. At one boundary the tempting extra gain moves no heat at all. The largest possible efficiency changes only after the temperature passes that boundary.

```sh
python3 check.py
```

### [Network planning](studies/coverage/README.md)

`coverage` · We checked every tree shape from four to thirteen people and all 26,704 connected networks on six labeled people. We also checked 1,840 larger examples. At 100 people and 39 messengers, extending the earlier rule beyond its range would promise nine too many.

```sh
python3 check.py
```

### [Number theory](studies/ford/README.md)

`ford` · We compared two calculations. The first adds up the segments inside the circles. The second adds up repeating patterns. At a spacing of 12 the predicted correlation was 0.1182. The shorter scan gave 0.0801 and the longer one gave 0.1173. The one-sixth limit takes a growing spacing too.

```sh
uv run --python 3.12 --with numpy==2.6.0 python check.py
```

### [Traffic flow and statistical physics](studies/traffic/README.md)

`traffic` · We compared two descriptions of a traffic update on 16,369 short circular roads. We also simulated 20 roads of 32,768 sites each. At update 512 they gave a scaled gap of 0.268, close to the 0.259 estimated from the random walk.

```sh
uv run --python 3.12 check.py
```

### [Delivery scheduling](studies/dispatch/README.md)

`dispatch` · We checked all tie choices on 41,496 inputs. A two-parcel example breaks the guarantee when a drone that can fly the first trip is barred from the second.

```sh
python3 check.py
```

### [Mathematical crystallography](studies/lattice/README.md)

`lattice` · We compared direct sums over grid points with a separate Fourier calculation and checked how the value changes under reflection and a change of grid basis.

```sh
uv run --python 3.12 check.py
```

### [Wave imaging](studies/conecenters/README.md)

`conecenters` · We checked polynomial ranks through degree 16 and integrated angular patterns directly. We tested successful sensor pairs, failed placements and the case where the sensor sits right on the support boundary.

```sh
python3 check.py
```

### [Statistical physics](studies/bose/README.md)

`bose` · We checked every permutation through seven particles and 64 pairs of thresholds. For seven particles one joint probability is 91.77%, while multiplying its two probabilities gives 89.79%. Independence only emerges in the limit.

```sh
uv run --python 3.12 --with mpmath==1.3.0 python check.py
```

### [Swarm robotics](studies/formation/README.md)

`formation` · We checked 125,409 pairs of partitions through 16 robots, 7,160 symmetric allocations, 2,526 partial reference patterns and 256 ways of moving a group on a line.

```sh
python3 check.py
```

### [Nonequilibrium physics](studies/dissipation/README.md)

`dissipation` · Two calculations agreed on 500 networks. One computed the chances of hitting each sensor. The other summed over paths by eliminating the hidden states one at a time.

```sh
python3 check.py
```

### [Celestial mechanics](studies/orbitclock/README.md)

`orbitclock` · At an orbit with the same period as the station, we used Newton’s equation to check both local ranks exactly. We also reproduced indistinguishable signals for an equatorial station and for circular orbits.

```sh
python3 check.py
```

### [Neutrino tomography](studies/massscan/README.md)

`massscan` · A separate three-state calculation recovered the heights of three layers within 0.00002 in model units, despite two exact frequency overlaps. We also checked the rapid loss of contrast in a limited energy window.

```sh
python3 check.py
```

### [Quantum dynamics](studies/scar/README.md)

`scar` · For a six-site chain we applied the full 729-dimensional evolution. The hardest infinitesimal error fell by half after 8,874 iterations at step size 1/80. The leading formula predicted 8,872.28.

```sh
uv run --python 3.12 check.py
```

### [Communications](studies/queue/README.md)

`queue` · We compared 1,048,576 pairs of actual and predicted streams with a separate optimizer. We included ties, surprises within a batch, two capacities and two ways of ending service.

```sh
python3 check.py
```

### [Astronomical imaging](studies/ghost/README.md)

`ghost` · We checked 1,743 empty positions two ways and simulated 1,024 exposures at each of three frame counts. A target in the hardest spot moved from below to above the strongest false signal on the predicted sides of the threshold.

```sh
uv run --python 3.12 --with numpy==2.3.5 python check.py
```

### [Stellar astronomy](studies/starbands/README.md)

`starbands` · We counted the missing patterns exactly for maps through degree 22. At 36 sampled latitudes, a hidden pattern gave a signal smaller than 0.000000000000003 in model units. In the second filter it reached 0.032.

```sh
python3 check.py
```

### [Statistical physics](studies/heading/README.md)

`heading` · We checked 2,000 reconstructions and simulated 40,000 randomly turning paths per test size. With a progressively more precise heading, 18.96% passed the mathematical test. The limit is 19.04%. Treating the number of turns and the last turn’s timing as independent gave 30.85%.

```sh
uv run --python 3.12 check.py
```

### [Statistics](studies/selection/README.md)

`selection` · We tested all 32,768 graphs on six named points. In 60 cases a simple three-way choice failed and a larger mix worked. We also checked 15,401 ways to distribute the budget around a cycle and tried 80 ways to extend the exceptional configuration.

```sh
python3 check.py
```
