# Reproducing the research

[Collection](README.md) · [Lean index](formal/README.md) · [Source statements](studies/source/README.md)

## Three ways to check a result

1. Run `python3 scripts/check.py` with Python 3.11 or later. This verifies study manifests where supplied, checks the theorem registry and compares selected certificate inputs against the tables. Keep assertions enabled.
2. With [Elan](https://github.com/leanprover/elan) installed, `lake build` builds the collection. Then `python3 scripts/check.py --lean` rechecks each Lean file separately, including axiom reports. The allowable standard axioms are `propext`, `Classical.choice` and `Quot.sound`.
3. Install [uv](https://docs.astral.sh/uv/), a C++17 compiler, Node.js, [Tectonic](https://tectonic-typesetting.github.io/) and the tools above. Use a Unix shell with `shasum`. Run `python3 scripts/replay.py queue` for a single study, or `python3 scripts/replay.py` for the selected checks across all studies. By default the runner handles two studies at a time. Set `JOBS=1` for sequential execution. Logs go to `tmp/replay/`. The first run can download toolchains and Python packages.

The commands below run inside temporary copies of the indicated study folders. The longer instructions linked in each heading include additional computations, such as the full wave count and the black hole flux generation. Some computations need substantial time or memory. The script tests the archived work. Its success establishes that the listed commands completed with their assertions enabled. Independent verification of the proofs and priority requires further work.

## Rebuild the collection

- `python3 scripts/readme.py` regenerates the indexes and study guides from [catalog.json](catalog.json). Use `--check` to verify the checked-in copies.
- `uv run --python 3.12 press/build.py` typesets the papers prepared for this collection, regenerates the figures, then binds those PDFs with the four earlier papers. It uses Pandoc, ReportLab, pypdf and Tectonic. With a populated TeX cache, add `--offline` to avoid TeX downloads. Use `--bind-only` to build the volume from existing PDFs. The script checks all internal links after binding.
- `uv run --python 3.12 scripts/references.py --check` compares the [source index](REFERENCES.md) with the links embedded in all study PDFs. Update the [title list](press/titles.json) for any new or removed identifiers and omit `--check` to regenerate the index.
- Earlier articles retain their original PDFs and LaTeX sources. For those four see the study-specific manuscript instructions. The [pinned revisions](sources.json) identify the original projects.
- `python3 scripts/site.py` writes the static landing page using the same catalogue. Run `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs` to preview it at <http://127.0.0.1:8000/>. GitHub Pages serves `/docs` from the main branch.
- `python3 scripts/art.py` redraws the study covers. `python3 scripts/check_site.py` checks all internal links in the generated pages, the cover files and the dimensions of the sharing image. Each illustration is a schematic. The interactive figures explain their data and assumptions.
- For browser tests install Playwright for Node.js with Chromium and WebKit, then serve the site as above. Run `node scripts/browser.cjs` to test the catalogue, navigation, calculators and layouts. Run `node scripts/preview.cjs` to refresh the sharing card from the local preview.

The papers and guide files document which assumptions are required. The [release audit](studies/source/README.md) is a separate check on the form of six exported statements.

## Checks by study

### [Nonequilibrium physics](studies/dissipation/README.md)

`dissipation` · Two calculations agreed on 500 networks. One computed the chances of hitting each sensor. The other summed over paths by eliminating the hidden states one at a time.

```sh
python3 check.py
```

### [Numerical integration](studies/corner/README.md)

`corner` · Two different tests certify the signs on continuous intervals. Four exact weight calculations reach the stated limits. A tempting alternative to the last test fails at a point between two values that both look safe.

```sh
python3 check.py
```

### [Public transport](studies/timetable/README.md)

`timetable` · Two solvers agreed with exhaustive enumeration on 480 examples. A second check allowed half-ticks and fractional costs on 95 more networks. The large-period test used 102 events with a repeat period over a quadrillion ticks.

```sh
python3 check.py &&
uv run --python 3.12 crosscheck.py
```

### [Communications](studies/queue/README.md)

`queue` · We compared 1,048,576 pairs of actual and predicted streams with a separate optimizer. We included ties, surprises within a batch, two capacities and two ways of ending service.

```sh
python3 check.py
```

### [Delivery scheduling](studies/dispatch/README.md)

`dispatch` · We checked all tie choices on 41,496 inputs. A two-parcel example breaks the guarantee when a drone that can fly the first trip is barred from the second.

```sh
python3 check.py
```

### [Swarm robotics](studies/formation/README.md)

`formation` · We checked 125,409 pairs of partitions through 16 robots, 7,160 symmetric allocations, 2,526 partial reference patterns and 256 ways of moving a group on a line.

```sh
python3 check.py
```

### [Sports scheduling](studies/fixture/README.md)

`fixture` · The four saved seasons improve on the 2022 table of Xue, Ma and Shigeno for seasons of this kind at 14, 16, 18 and 20 teams. Two counting programs agree and a separate enumeration checks 117,600 pairs of transitions. Lean checks the complete 20-team season.

```sh
python3 check.py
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

### [Signal processing](studies/polyspectra/README.md)

`polyspectra` · We found a seven-frequency example where every frequency appears but a sign is still ambiguous. At first coverage, 37 of 40 trials succeeded for complex signals of length 96, compared with two of 40 at length 12. The guarantee concerns the limit as signals grow.

```sh
python3 check.py
```

### [Kinetic theory](studies/corridors/README.md)

`corridors` · Exact counts of lattice points through squared length 4,096 check the four- and eight-dimensional identities. Direct enumeration checks small cases and a separate calculation tests the effect of averaging over obstacle sizes.

```sh
python3 check.py
```

### [Planetary science](studies/tides/README.md)

`tides` · We checked the boundary by integrating a separate equation on 12 model interiors and testing 295 randomly layered planets in the relevant range. We also checked the two key polynomial signs with a second method.

```sh
python3 check.py
```

### [Traffic flow and statistical physics](studies/traffic/README.md)

`traffic` · We compared two descriptions of a traffic update on 16,369 short circular roads. We also simulated 20 roads of 32,768 sites each. At update 512 they gave a scaled gap of 0.268 with a sampling error of 0.013. The exact limit is 0.256.

```sh
uv run --python 3.12 check.py
```

### [Statistical physics](studies/mobius/README.md)

`mobius` · All 54,792 small configurations agree with direct path counts. A separate 400,000 simulations across four aspect ratios and two resolutions test the limiting predictions. On strips up to eleven rows wide, the lowest levels also carry the signs that the reflection rule predicts.

```sh
python3 check.py --sample
```

### [Quantum transport](studies/clockwalk/README.md)

`clockwalk` · Two exact polynomial tests put the limiting standard deviation between 0.484846237 and 0.484846238. At 322 sites we separately verified a conservative finite guarantee using 1,008 choices of modes. A shortcut left 16 zero or repeated columns in a test that requires every remaining column to be distinct and nonzero.

```sh
python3 check.py
```

### [Geometry](studies/geodesic/README.md)

`geodesic` · Typesets the analytic argument. Use the Lean file for the finite identities. The spectral estimates require mathematical review.

```sh
cd paper &&
tectonic paper.tex
```

### [Stellar astronomy](studies/starbands/README.md)

`starbands` · We counted the missing patterns exactly for maps through degree 22. At 36 sampled latitudes, a hidden pattern gave a signal smaller than 0.000000000000003 in model units. In the second filter it reached 0.032.

```sh
python3 check.py
```

### [Cosmology](studies/horizons/README.md)

`horizons` · CAMB calculations at three table resolutions match all three target reductions to within one part in a million. In that example the predicted angle of the sound pattern is 6.95% too small compared with the reference. The example fails that extra test.

```sh
uv run --python 3.12 check.py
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

### [Neutrino tomography](studies/massscan/README.md)

`massscan` · A separate three-state calculation recovered the heights of three layers within 0.00002 in model units, despite two exact frequency overlaps. We also checked the rapid loss of contrast in a limited energy window.

```sh
python3 check.py
```

### [Gravitational waves](studies/kerr/README.md)

`kerr` · Both verification rounds, the stored wave calculations, reconstruction bounds, orbit checks and Lean. Full flux generation is separate.

```sh
sh publication/run.sh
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

### [Mathematical diffraction](studies/visible/README.md)

`visible` · We counted 161 allowed cells in a 15-by-15 test. The two predicted intensity numerators are about 0.382 and 2.618. A direct calculation at 1,189 frequencies agrees with the correction. Lean verifies the polynomial disagreement exactly.

```sh
python3 check.py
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

### [Planetary science](studies/albedo/README.md)

`albedo` · All 40,320 permutations of eight latitude ranks reproduce the small-grid optimum. Exact bounds enclose the continuous optimum. A second pair that reflects between 10% and 90% locally still differs by more than nine percentage points.

```sh
python3 check.py
```

### [Oceanography](studies/rossby/README.md)

`rossby` · Saved counts, arithmetic and signed checks, plus small direct counts. See the full protocol for the large sweep.

```sh
python3 compare.py &&
python3 signed.py &&
python3 arithmetic.py &&
python3 demo/reproduce.py
```

### [Optical interferometry](studies/triangle/README.md)

`triangle` · We compared every pair and triple of points in the two images, including 512 ordered triples per image. With one unequal triangle the real parts of the signals differ by exactly 5/162.

```sh
python3 check.py
```

### [Gravitational lensing](studies/lensmap/README.md)

`lensmap` · We checked the earlier switching construction and extended it to very low surface density with controlled bending. A mirror argument from Tsuzurugi's paper shows that two paths at right angles are not enough, even for a true bowl. We also found a false match using just seven samples, a warning that the positive result assumes continuous data.

```sh
python3 check.py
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

### [Quantum thermodynamics](studies/catalyst/README.md)

`catalyst` · We tried all 40,320 ways to permute eight joint states at each of three temperature settings. We also checked an example with three-level bodies and one where the helper comes back changed. In the example shown, the best efficiency with nineteen helper states allows less than one hundredth of the work that the engine gives without a helper.

```sh
python3 check.py
```

### [Astronomical imaging](studies/crescent/README.md)

`crescent` · We checked the optimum with rational arithmetic, then integrated finite examples another way. For patterns of degree 32, with features roughly six degrees across, and no background light, a crescent about 9.5 degrees wide gave 25.7 times the information of the half-lit view. With background at 1% of the half-lit signal it gave 3.4 times. A wider crescent of about 23 degrees gave 5.8.

```sh
python3 check.py
```

### [Geometry and number theory](studies/compass/README.md)

`compass` · Five angular tests on 126,931 occupied rings across 512 forms gave 634,655 nonzero sums. Changing to a lower frequency produced 1,822 exact zeros where the field symmetry permits them.

```sh
python3 check.py
```

### [Statistical physics](studies/heading/README.md)

`heading` · We checked 2,000 reconstructions and simulated 40,000 randomly turning paths per test size. With a progressively more precise heading, 18.96% passed the mathematical test. The limit is 19.04%. Treating the number of turns and the last turn’s timing as independent gave 30.85%.

```sh
uv run --python 3.12 check.py
```

### [Gas dynamics](studies/scatter/README.md)

`scatter` · Exact arithmetic certifies 2,022 pieces of the upper boundaries for 75 eligible squared radii through 100. Three indices go below the lower continuum limit. Two go above its upper limit. They represent three distinct shapes after rescaling.

```sh
uv run --python 3.12 check.py
```

### [Statistical physics](studies/alias/README.md)

`alias` · An independent calculation combines two Poisson jump counts. It gives a probability distance of about 2.27 × 10⁻⁸ at the first interval. The second produces a measurable sine average of about 0.001418.

```sh
python3 check.py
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

### [Statistical physics](studies/bose/README.md)

`bose` · We checked every permutation through seven particles and 64 pairs of thresholds. For seven particles one joint probability is 91.77%, while multiplying its two probabilities gives 89.79%. In a model with about 34,000 energy states the two records still had a correlation of 0.57. Independence only emerges in the limit.

```sh
uv run --python 3.12 --with mpmath==1.3.0 python check.py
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

### [Warehouse logistics](studies/warehouse/README.md)

`warehouse` · Two methods agree on all 19 sets of visited locations on a small warehouse map. We checked 662 ways of adding route fragments. In 42 cases adding just one copy would have broken the return-trip guarantee.

```sh
python3 check.py
```
