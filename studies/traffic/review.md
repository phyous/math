## Adversarial review

The 2004 article by Fukś, §6, reports a fit of −0.489 ± 0.005 under this exact rule. Kujala and Lukka derive the steady flow, and simpler one-car or one-space rules have exact transient laws. The earlier 2001 conjecture is mainly about piecewise linear diagrams. Here we address the nonlinear two-by-two case, with a density crossover and amplitude. Searched arXiv and Crossref for anticipatory traffic, deterministic traffic rules, nonlinear fundamental diagrams and critical convergence. GitHub searches by both source IDs, the rule and authors returned no close independent solution. Unindexed work is a priority risk.

Three easily missed issues were tested.

1. A gap can disappear. Treating groups as fixed initially gives a wrong critical density. The proof counts an injective set of surviving supports, then uses the fact that a moving empty pair cannot overtake them. The event restricting its past cone is checked locally by Lean and by all nonempty rings through thirteen sites.
2. A renewal cut must protect the *whole* eventual support on the left even though velocities can still change. Empty-pair ancestry and the birth/loss conditions limit which information can cross. The first thousand sampled blocks produced identical final supports alone and in the concatenation. This does not assert independence of velocities.
3. The expected maximum of the queue walk alone determines only cumulative loss. We used near-monotonicity for leader deficits and an exponential renewal estimate for the extra weighting by the number of cars. Independent binary updates at the critical density and on each side agree with the predicted asymptotic scale within simulation uncertainty and finite-time effects. This is a model check.

The number in radicals uses the equilibrium diagram in [1]. Its polynomial has constant term 16 times the square of A, so we used that primary expression in preference to the transcription in [2, Eq. (25)]. Existence of a drift zero, the renewal formula and the relaxation law at any such zero are proved directly. No claim about arbitrary deterministic rules or external review.


## Additional check before inclusion

We checked the −0.489 estimate in Fukś §6 and the equilibrium polynomial and transition in Kujala and Lukka. We examined the ancestry of adjacent empty gaps, the blocking argument at a renewal mark, the tree of dependencies used in the queue maximum and the size weighting that converts a group statistic to a per-car result. The exact density uses the earlier equilibrium analysis.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper again. Both accept the limit theorem and found no earlier proof for this rule. They found one weakness. The amplitude was given only as a random sampling estimate, 0.25852.

What changed. The variance in the theorem is exactly 2, so the amplitude is the transition density divided by the square root of pi, which is 0.255624. The old figure was about one percent high, a deviation of about one standard error. A new appendix proves this. It counts the words read by the stack algorithm of Kujala and Lukka up to the first time the stack is empty, and differentiates their generating function. We checked the stack count against direct evolution on 5,189,303 small blocks, checked the derivatives by computer algebra, and ran 60 million blocks under the original rule. That run gave a variance of 2.0010 with standard error 0.0014. The two predicted values in the density window were recomputed with the exact variance.

Still open. The appendix relies on the published correctness proof of the stack algorithm, supported here by the exhaustive comparison. The script check.py still prints the sampling estimate of the amplitude. That is a check and no longer the source of the number.
