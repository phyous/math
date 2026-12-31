# Review of the planar angular sums

**Scope of the advance.** This is a two-dimensional class-group result about simultaneous angular nonvanishing for a density-one set of levels. The earlier cubic-grid paper uses different ingredients and a different quantifier, a finite set of starting norms with all their square multiples. The angular result does not depend on that paper.

**Prior art.** [Bannai and Miezaki, Conjecture 7.1](https://arxiv.org/abs/1004.1520) gives the test degrees and asks about all nonempty shells. Their Theorems 1.5–1.6 and the [elementary follow-up](https://arxiv.org/abs/1003.4414) already cover important special cases. [Dias, Theorem 3](https://arxiv.org/abs/1404.6271) treats per-form discrepancy using one class per genus. [Bernays' result as summarized by Heimrath](https://arxiv.org/abs/2611.32160) concerns the presence of points in a genus and its form classes. Presence does not rule out cancellation. [Cheng, Hu and Yu](https://arxiv.org/abs/2611.10702) construct rational designs by selecting subsets. Full shells are essential here.

We checked the conjecture and the discrepancy argument in the original texts, the published chapter's incoming citations exposed by OpenAlex, and title and abstract searches for planar lattices, Lehmer-type problems, angular distribution of ideal numbers, harmonic strength and vanishing of CM forms. Some API searches were rate limited. The searches are not a priority guarantee.

**Adversarial tests**

* One Fourier mode of a character can be nonzero when the angular sum in an individual class vanishes. Lemma 1 is used only to start with at least one class. The growth argument is needed to reach the others.
* A bad intermediate product may disappear later. Excluding only final-step cancellations would be insufficient. Summing over multiples protects every intermediate ordering.
* A prime already in the level does not permit the two-term recurrence. The discriminant $-23$ check shows four products with multiplicity giving only three ideals of norm four. We use first powers exclusively for expansion.
* A prime dividing the conductor invalidates ordinary prime ideal factorization in the order. The separate reduction includes the parity constraint at two. The full field unit order is retained throughout.
* Uniformity in frequency is used differently in the two proofs. The simultaneous zero argument counts a union over integer frequencies. The discrepancy argument uses a sector estimate only up to a logarithmic cutoff. The latter divides out all unit copies and both split-prime orientations.

The computational replay enumerates reduced forms and uses integer complex coordinates. A rectangle scan independently checks one shell per form. Lean verifies algebra and finite growth lemmas. Independent review of the whole paper remains necessary, including the choice of character, prime-count estimates and the survey of earlier results.


## Additional check before inclusion

A second internal reading checked the injection for split primes, the count over intermediate divisors, the stabilizer step, conductor reduction at two, the class count and the general Riemann hypothesis estimate. The discrepancy proof now explicitly removes all unit copies of each ideal before accounting for split-prime orientations. The result is a density statement. It does not resolve all levels of the cited conjecture.

## Second review, 31 December 2026

Two AI-assisted reviews checked the split-prime recurrence, the argument that a fresh prime can cancel a given sum only once, the stabilizer step and the conductor reduction at two. One searched 387 forms and 50,232 occupied form-level pairs in exact arithmetic and found no vanishing sum. The other ran a sweep over 107 forms and 273,010 occupied shells, probed the conductor, repeated primes and the step before the last multiplication, and confirmed that restricting to primes that occur to the first power is essential. Neither found an error in the density theorem.

What changed. The abstract now states that this is the density version of Bannai and Miezaki's Conjecture 7.1, that their statement about every nonempty shell stays open, that the discrepancy estimate removes the one-class-per-genus hypothesis from Dias's Theorem 3 while keeping his exponent, and that the bound on how large the chosen primes must be is conditional. The body now spells out what Conjecture 7.1 asserts, what is added to Dias's Theorems 1 to 3, and how this question differs from the literature on nonvanishing of coefficients of CM forms, where Gun and Murty (Canad. J. Math. 63, 2011) count integers with $(n,a(n))=1$ for a weight-two CM eigenform. One review flagged that paper as the likeliest place for a prior density statement to hide. Reading its abstract did not turn one up.

Still open. Every occupied shell, as conjectured. The effective prime bound stays conditional. Theorem 2 is a compressed argument with internal review only, and the Lean file certifies the combinatorial skeleton rather than the analysis. We read only the abstract of the CM paper, so a small residual risk of overlap remains.
