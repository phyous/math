# Internal adversarial review

[Fullerton, Hu and Plaxton](https://arxiv.org/abs/2507.04485) proposed the lift and proved the two-site, unit-weight result. We keep the mechanism, improve the individual guarantee, handle arbitrary fixed site counts and metrics with an additional access coordinate, and prove a coalition comparison and the matching order of the small-welfare-loss tradeoff. Their same-dimensional Euclidean question remains outside our result. A different formulation of approximate group incentives could affect priority.

A coalition member need not end up assigned to the reported site nearest their true location. The proof first redirects these customers, then uses conservation of weighted demand to find a site meeting its original mass. Discarding this step would leave a gap. Exhaustive finite tests compare 1,560,000 ordered profile changes on line and cycle metrics. A separate example breaks the stronger claim that every coalition member's gain is bounded.

The unlifted lower-bound profile permits any ambient metric preserving the line and uses a forced dedicated site. Sending the size of its central group to infinity establishes an asymptotic uniform obstruction. It gives no tight constant for fixed population sizes or sharp dependence on the number of sites.


## Additional check before inclusion

We matched the baseline to mechanism M3 and Lemma 4.4, checked the conservation step after redirecting the deviating group, and rederived the lower bound with sites outside the line. The latter uses only distances between reports and the triangle inequality. A group bound does not limit the gain of every participant separately.

## Second review, 31 December 2026

Two AI-assisted reviews checked both theorems again. One rederived the individual bound and the lower bound and compared the baseline with Lemmas 4.1 and 4.4 of the source paper. The other compared 263,640 outcomes while varying every optimal choice of centers and every nearest-center tie, for the additive and the Euclidean lift. Neither found an error.

**What it found** · The summary did not say clearly that the guarantees are for a relaxed geometry in which each site has a charged access height. It also did not say that the conjecture for people and sites in the same space, which the authors of the rule mention under their most pressing question, is untouched.

**What changed** · The abstract, the model section and the public summary now state both points and credit the lift to Fullerton, Hu and Plaxton. We added that the lower bound holds with or without heights, which was already implied by its proof. No bound changed.

**Still open** · The dependence of the constants on the number of sites. The lower bound does not grow with it and the upper bound grows linearly. The coalition bound protects one member of each coalition, not all of them.
