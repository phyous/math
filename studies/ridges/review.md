## Adversarial review, 31 December 2026

This is the drafting researcher's audit. My initial independent construction, using widely spaced triangles and one extra peak per near coincidence, was already beaten by [Tarkenton's two-sided planar arrangement](https://doi.org/10.5281/zenodo.25646920). I read that paper, including §7's question about $2/3$, and his [universal extension](https://doi.org/10.5281/zenodo.25642053). I also checked [Kabata, Matsumoto and Okuno](https://arxiv.org/abs/2608.01776) and [Pang, Lemma 2.1](https://arxiv.org/pdf/2612.22240#page=2). The use of a growing list of prefixes and the lift itself belong to earlier work. The change here is an additional family of peaks within previously nearly parallel lines, with a positive surplus even after paying for every lost within-middle crossing. This yields a strictly larger leading coefficient, with no claim about the upper bound.

I searched arXiv, recent AI listings, and DataCite including Zenodo for the two arXiv IDs, Gaussian mixture mode bounds, planar mode conjecture, Sturmfels, triple concurrence, Tarkenton and the two Zenodo record numbers. The [direct-sum report](https://doi.org/10.5281/zenodo.25646915) addresses other parameter regimes according to its abstract. No larger planar coefficient appeared in these searches. New drafts, nonindexed reports or variants of the construction remain possible.

I checked the most sensitive parts separately. Equality of Gaussian masses uses the determinant of the original linear coordinates and the full longitudinal normalizer. At large separation the multiplier may grow as $\exp(C/\epsilon)$, so transverse decay must be at least $\exp(-c/\epsilon^2)$. The integer gap between slope exponents ensures this. If the middle amplitude is held fixed at its initial value, the central inward sign check fails. Missing-middle crossings require a separate tail estimate after dividing by 1.1. The replay includes that endpoint. The geometry of the three-list pattern was checked with the transverse variables and the varying longitudinal amplitude retained. The Newton counts do not establish a numerical size from which the global asymptotic improvement is visible.

The proof takes a finite list first and then a sufficiently small deformation. Constants in the boundary losses do not depend on the final list length, since there are only two local widths and each prefix sees only logarithmically many band boundaries. The dimension lift need not preserve equal weights. Independent verification of the construction and priority is still needed.

A further search on 31 December checked the HexagonMath and RStation listings by source identifier and name or subject synonyms. It found no matching result for this study. These listings can miss very recent work.

## Separate computational check

[challenge.py](challenge.py) and [assembly.py](assembly.py)

Test the local chart using interval arithmetic, then construct a finite mixture with approximately solved stationary points. The latter is a numerical stress test with discarded tails. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
