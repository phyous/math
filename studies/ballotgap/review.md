## Author’s adversarial check, 31 December 2026

The comparison is the existence question in [Kizilkaya, Kalayci, Kempe and Micha, §8, p. 24](https://arxiv.org/pdf/2612.20914v1#page=24). Their Theorems 7 and 8 concern different input classes. Appendix F.2 gives the weighted-tournament lower example used here. Their Definition 2 uses proper inclusion of in-neighborhoods. Requiring a common set of voters is essential to the proof here. The [recent finite-candidate bound](https://doi.org/10.5281/zenodo.25833411), checked via its DataCite abstract, works on a graph, approaches four and does not report a uniform strict separation. I checked recent arXiv titles and abstracts, AI research indexes, DataCite including Zenodo, and Crossref using the source ID or terms around percentile distortion, lotteries, full rankings and weighted tournaments. No prior separation surfaced. This search cannot establish priority.

I tried to break transitivity, the special column when the optimum is eliminated, repeated representatives, zero vertex weights, ties in distances and the passage from an expected loss to a percentile guarantee. The extra column is charged for voters outside the intersection of two sets. Charging only one complement for an eliminated rival would be unjustified. Every arc in the auxiliary graph is a majority arc on the original labels, even at a deleted target. This gives the crucial last edge of a triangle. The graph estimate includes the diagonal of the pair distribution. The lower-example averaging uses the same labeled counts, so no neutrality hypothesis is needed.

The exact replay checks the primal and dual solutions of the small games, two independent weightings on all five-vertex oriented graphs, and reachable winners from every near-voter subset in the sampled profiles. Twenty-four solved games used the special column alongside a nonempty eliminated set. The tests are finite and the Lean arithmetic is conditional on the combinatorial estimates. Neither checks the priority claim or replaces independent review. The constant need not be sharp. The argument proves no separation at the two endpoints.

## Separate computational check

[challenge.py](challenge.py)

Check sample elections by linear optimization over admissible distances. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
