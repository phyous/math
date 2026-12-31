# Adversarial audit on 31 December 2026

**Novelty and comparator.** I checked Nguyen, Le, Rinaldo and Ho 2612.46005v1, especially §8, Theorems 3.3, 4.5, 7.9(ii), 7.12(ii), and Lemmas G.12 and G.15. Their known-count separation exponents and inverse moment inequalities are inputs. Section 8 suggests a minimal-order moment fit and explicitly asks if simultaneous adaptation works. Haocheng Zhang 2612.49006v1, Theorems 2, 7 and 8, already obtains global unshared adaptation for the losses in question and uses a median-of-means selector with refitting. I therefore assign no priority to the selector or that global result. The contribution is the separated-risk comparison and, in particular, the impossibility and sharp price under covariance sharing, with a new adjacent-count construction even near the equal-weight limit. Gassiat and Naulet 2612.04129v1 obtain quantitative order-testing results for known identity covariance, using a discrete Chebyshev construction. Our count exponents concern two different unknown-covariance classes at fixed dimension and budget. Wu and Yang's adaptive result 1807.07237, Theorem 2, concerns clustering.

I searched arXiv, DataCite, recent AI listings and Luminary Research Archive for unknown-count Gaussian mixtures, number of components, separation-dependent minimax bounds, adaptation under Wasserstein loss and the new source ID. I inspected the public text of Schubr LO-2026-0187 edition 6, DOI 10.5281/zenodo.25644955. It develops sharp unknown-covariance risks and other adaptations, including to contamination. I did not identify the adjacent-order adaptation comparison there. The issue is timely and the source preprints appeared almost simultaneously. This search cannot exclude a competing solution.

**Main failure modes.**

* Applying the oracle benchmark at a separation outside its range could manufacture an apparent logarithmic price. Here the constructed minimum separation is at least a fixed constant times the density scale $h$ and the comparison class is exactly the class with that separation lower bound. The benchmark's linear term is active by a factor growing like $\sqrt{\log n}$.
* Selection by an ordinary sample moment at logarithmic confidence is unjustified for high powers. The selector uses a block median. The final fit uses ordinary empirical moments, and the event-restricted risks are bounded by unconditional first moments. Errors from selecting too many components cost only the bounded diameter times a small failure probability.
* A shared-covariance example must not rely on tiny weights or the ability to split one peak while retaining the others unchanged. The folded moment equations move all free outer nodes. For odd order the zero node must become positive, which follows from its differentiated equation. The $k=3$ case lacks a nonzero outer node and uses a separate exact identity.
* On the line, equality of folded moments controls only the even powers. Symmetry supplies all required odd moments. Exact agreement fails at degree $2k$ since the wider law gives a strictly positive expectation to the squared annihilating polynomial of the narrower law. The likelihood comparison requires a squared-density bound with the smaller model in the denominator. Margins on both variances justify it.
* The unshared lower examples for count testing use only variance differences and hence give no mean-estimation lower bound. The latter benchmark is prior work. The testing and adaptation claims use different comparisons.

**Checks.** The determinant search through $k=12$ is independent of the path constructed by implicit differentiation. Bracket signs use exact fractions. The positivity and accuracy checks for the reconstructed laws are numerical, including the deliberately failed weight-floor example. The equal-weight cosine cancellation is checked by rational Fourier sums through $k=100$. Lean covers the stated polynomial and likelihood arithmetic only. The statistical proof depends on the cited inverse theorems.

A further search on 31 December checked the HexagonMath and RStation listings by source identifier and name or subject synonyms. It found no matching result for this study. These listings can miss very recent work.

## Separate computational check

[challenge.py](challenge.py)

Check the limiting constants using exact Schur complements. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
