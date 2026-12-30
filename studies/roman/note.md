# Moving sources and repeat measurements in Roman WFI program 1400

## What the catalogue can tell us

A spot in one sky image could be a small body, a steady star or a detector artifact. A moving body should reappear in places we can predict from its earlier positions. In a long exposure it should also move between detector reads. We use both tests in the XMM-LSS field. The second test shares photons with the first. It can expose an instrumental explanation even though it cannot supply another independent observation.

Our unit of analysis is a fitted trajectory. We use the word *unmatched* for a trajectory without a convincing identification in the catalogues and orbit checks in this survey. No designation or discovery priority follows. All X, E, P, V and W identifiers are local. The release of mathematical claims discussed elsewhere in this collection plays no role here.

## Input and selection

The [Nancy Grace Roman Space Telescope archive at MAST](https://mast.stsci.edu/) supplies the WFI observations. The first search in program 1400 used 25 to 27 December 2026 UTC. The broader investigation covered 23 to 27 December. Across those five days the input consisted of 20,736 detector catalogues with 137,032,766 rows. The initial search used 75,583,002 rows. A row represents a measurement, and overlapping catalogues can contain many measurements of one source.

We linked repeated positions and checked the consistency of each short arc with apparent motion. The original 238 tracks included known or comparison sources. We concentrate on 133 submitted to the later position and orbit checks. The [source selection and calibration records](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/results/release) preserve the original search. Filters against stationary neighbours and bright stars and a limited range of apparent speeds make this a selected sample. We cannot infer an abundance of small bodies from it.

### Predicting withheld positions

The initial analysis reserved 24 December and, where the original fit omitted it, the F213 band. For a further test, we used the 23 December scans. We refitted the original centroids with repeat detections from the other two checks. A detection could enter that refit even when its group fell short of the original repeat threshold. Thus the three pass indicators are correlated.

On 23 December we required a semiminor axis below 0.39 arcseconds, no saturation bit and an aperture magnitude within 1.15 of the original median. For each predicted position we kept the nearest acceptable source within 1.2 arcseconds. A repeat had to fall within 0.75 arcseconds and have a second such match separated by more than 0.05 hours. We kept footprint eligibility separate from misses. The [motion analysis](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/review/motion) gives the full association rules.

Of 117 eligible tracks, 103 passed the additional day test. We shifted the predictions by 6, 11 and 16 arcseconds in each of 12 directions. Of those 36 translated controls, 35 recovered no tracks and one recovered a single track. These controls test chance alignments in the same field. They do not model all correlated artifacts or supply a false discovery rate.

### Screening for known objects

The [orbit comparison](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/review/solar) included JPL, MPC and Lowell data, comet checks and earlier positions. X044 and X128 are likely recoveries of 2015 PE159 and 2025 PO59. We removed both from the follow-up sample. A poorly known prior orbit, a previous unlinked detection or a delayed catalogue entry can still explain an unmatched track.

| Sequential selection | Tracks |
|---|---:|
| Submitted to the later orbit review | 133 |
| Without a likely identity after that review | 131 |
| At least one position test passed among those 131 | 118 |
| All three tests passed among those 131 | 34 |
| Also passed both exploratory checks | 9 |

We chose the two final tests after inspecting the data. First, hold out each visit in turn, refit to the remaining visits and calculate the median separation between forecasts and held-out positions. Take the largest such median. We required it to be below 0.75 arcseconds. Second, require the pixel contrast statistic to favour the fitted direction of motion. The resulting list is a priority queue for follow-up. A real object with valuable endpoint measurements can fail the deletion test.

## Light moves within a single exposure

An exposure lasts about 294 seconds. We compare four intervals of detector readings. Let $p_j$ be the measured centroid in interval $j$ projected along the predicted direction after registration, in detector pixels. A stringent diagnostic is $p_1<p_2<p_3<p_4$. We separately compare the forward and reversed time orders and the displacement between the early and late centroids. Intervals can share detector reads. The [measurement protocol and detector controls](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/extension/ramps/release) specify timing, extraction and nearby blank positions.

| Track | Fit exposures | Forward displacement | Four ordered centroids |
|---|---:|---:|---:|
| X001 | 11 | 11 | 11 |
| X014 | 12 | 12 | 10 |
| X017 | 11 | 11 | 11 |
| X018 | 11 | 11 | 11 |
| X020 | 10 | 10 | 10 |
| X023 | 9 | 9 | 9 |
| X035 | 10 | 10 | 10 |
| X042 | 15 | 15 | 15 |
| X063 | 9 | 9 | 9 |
| Total | 98 | 98 | 96 |

In all 98 fit exposures the measured motion has a positive projection and the forward time order scores higher than the reverse. The median absolute angular offset was 1.24 degrees. The two four-interval exceptions both occurred for X014. The centroid sequence also increased strictly in 17 of 18 matched exposures of known moving objects, and in 28 of 464 stationary comparison cases. These are descriptive comparisons. The selected tracks, reference measurements and repeated exposures cannot be treated as independent Bernoulli trials.

The jump flag was set for every one of the 98 fit detections. That flag is also present for 931 of 954 fit detections of 83 known comparison objects, with 75 of those 83 flagged throughout. A moving source changes the incident flux on successive pixels. The flag can be aggregated across a source segment. It warrants checking the readouts themselves. An impulsive change at one pixel alone would be a poor explanation for repeated motion along the predicted direction across several intervals.

## Range sensitivity and a second time window

A short arc can constrain present distance even when it permits many longer orbits. In the [extended position fits](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/extension/range/release), X014 has 28 observations over approximately 106 hours. The model places it 9.11 astronomical units from the Sun with a broad sensitivity interval of 8.83 to 9.42. X049, outside the nine, has 23 observations over about 107 hours and a fitted heliocentric distance of 16.73 astronomical units. Its corresponding interval is 15.82 to 17.84. The table of fits separates the original and extended positions. These intervals describe sensitivity to modelling assumptions. Neither gives a long-term orbital identification.

Fitting 23 to 25 December first and forecasting 26 to 27 December produced [25 additional trajectories](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/extension/scan). Of 292 prospective paths with at least three later opportunities, 196 repeated, 138 of which overlapped the original search. Joint astrometry, consistency with bound motion and catalogue vetoes reduced the remaining 58 to 25. The two searches share sky coverage and some epochs. Their lists have different selection rules.

## Other signals in the same field

**Close pairs.** Two peaks recur for all 20 pairs in the F106 and F129 bands. The [alternative image fits](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/review/pairs) leave one strong shared-motion candidate, P01, three plausible cases, four inconclusive motion tests and twelve pairs with resolution evidence alone. Five already appear separately in earlier catalogues. Even genuine common motion does not establish that a pair is gravitationally bound.

**Photometric cycles.** For V01, a period search in 350 ZTF measurements and another in 26 Roman measurements peak near 6.993 cycles per day. The joint fit gives 0.14300503 days, about 3.43 hours. Alternative daily aliases remain competitive when the samples are split. For V02, three faint F213 measurements fall close to the dip phase predicted from the optical series. Two unequal minima favour a 1.09847-day fold, with a half-period alternative. A [2020 ZTF alert](https://alerce.online/object/ZTF20ackqgpa) already records a dip. V03 lacks confirmed recurrence. The [period and contamination analysis](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/review/variables) discusses aliasing and blending. The [wider photometric search](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/extension/changes/release) also finds a roughly 2.875-hour cycle in W14 and a rise from 273 to 429 nJy in W53. A nearby faint object complicates the latter measurement.

**Galaxy shapes.** For each X-ray cluster, average the tangential component of the ellipticity of the selected background images and then give each centre equal weight. The first F106 scan gives $0.00729\pm0.00102$ over 56 centres, with a cross component of $-0.00067\pm0.00093$. The second F106 and the F129 scans give $0.00646\pm0.00100$ and $0.00885\pm0.00103$. Errors are standard errors between centres and omit calibration uncertainty. The three sets share galaxies and 52 centres. This pattern has the sign expected for weak gravitational lensing. The [cluster analysis](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/extension/deep/release) and [earlier HSC work](https://arxiv.org/abs/1909.10524) explain why the measurement does not establish a new lens, calibrated mass or cosmological parameter.

## What would settle the candidates?

For a moving object, the decisive next evidence would be separately timed astrometry outside the fitted interval and a new comparison against updated orbits. For a periodic signal we would use a later observation to distinguish the competing phase predictions. For galaxy shapes, independent calibration and source redshifts are necessary to interpret the measurements quantitatively.

The accompanying Python program recomputes selections, counts and cluster summaries from archived tables. Lean checks the shortlist and projected detector counts given compact copies of the rows. The full [public observing archive](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6) holds the image reconstruction scripts, catalogue provenance, control measurements and replay directions. The table checks cannot establish a new object, a physical classification or the correctness of the raw measurements.
