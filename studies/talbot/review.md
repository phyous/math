## Assessment

The result concerns a precise optimization over two physical variables and unbounded integer phase labels. Its main claim is the switch at fifteen orders under a fixed uniform phase tolerance. Classical self-imaging and near-perfect designs at particular pitch ratios are prior work.

### Attempts to disprove it

* Relaxing the restriction to the first exceptional phase branch changed the optimum. With eleven orders the winning phase labels start 27, 111, so the second label exceeds four times the first by **three**. Screening only a single quartic correction would exclude this solution. The published search loops over all labels that can still beat the upper bound, including ordinary returns and the grazing endpoint.
* For 4 through 12 positive orders we independently eliminated the variable proportional to inverse pitch squared via linear inequalities in distance. The weaker necessary test admits only the same phase labels and the same exact distance. At 13 through 47 we rely on rational interval elimination. At 48 and above we rely on the analytic argument in the paper. The Lean declarations check the exact strip certificates for the four designs around the transition and two algebraic identities. They leave the search and analytic proof to inspection.
* Rounding the optimal pitch or the observation distance can violate the tolerance at an active order. A slightly longer nine-order solution permits a 30-parts-per-million wavelength excursion in either direction and fails at 40 parts per million on the high side. The 15-order conclusion fails under a relaxed tolerance of nine degrees. Neither the pitch nor lateral shifts can be treated as free if the experiment predetermines them.
* Error control applies relative to the central mode. Intensity contrast alone could admit many more designs. We do not equate period-averaged complex field error to lithographic resolution.

### Closest sources

We checked the exact propagation formula and prior-work discussion in [Ring et al.](https://arxiv.org/abs/1204.5994) and the rational-rate criterion in [Hall](https://doi.org/10.1364/opticaopen.34070454). Searches covered nonparaxial Talbot imaging, perfect and nearly perfect grating revivals, arithmetic revival distances, fourth-order corrections and papers citing [Thomae et al.](https://doi.org/10.1364/JOSAA.32.002365). The latter is a significant priority risk. Its abstract gives a method and examples beyond five orders up to pitch-to-wavelength ratios near twelve. The full paper was unavailable in this check. An individual ratio or a way of finding low-error ratios may already appear there. No source located in this targeted survey gave the global threshold, including the upper bound on exceptional bandwidths, for the specific metric used here. Novelty and correctness need outside review.


## Additional check before inclusion

Recomputed the worst-case constants used to extend the result beyond the search. The sixth derivative bound is below 0.30643, the bound on the cube of the auxiliary rate is below 0.007184, and the final fourth derivative bound is below 0.021214. Checked that the comparison fixes the set of consecutive orders and error tolerance while allowing both distance and pitch to vary. Priority relative to the earlier near-revival literature needs independent review.

## Reassessment · 31 December 2026

Thomae, Sandfuchs and Brunner already investigated near-perfect refocusing outside the usual phase pattern. The result retained here is a shortest-distance guarantee at a fixed tolerance. Changing that tolerance can move the switch at fifteen orders.

The calculation is for the specified contiguous band, normal incidence and a phase tolerance on every order, with both pitch and propagation distance free. The counterexample at nine degrees prevents treating the crossover as universal. The finite elimination and the proof for large bands are separate checks. We do not claim the observation of irregular refocusing itself.
