# Adversarial review

## How it compares

* Zmija et al. [equations (4)–(7)](https://arxiv.org/abs/2512.13485) supply the observable and sensitivity limitations. Núñez & Domiciano de Souza [simulation study](https://arxiv.org/abs/1507.07635) include both two- and three-telescope data. [Bojer et al.](https://arxiv.org/abs/2312.12168) discuss sign choices for redundant sampled closures.
* Targeted searches covered intensity interferometry, trigonometric closure signs, triple correlations, bispectral slices and uniqueness. The indexed abstracts of [Petropulu & Pozidis](https://doi.org/10.1109/78.655441) and [Abeyratne](https://doi.org/10.1049/ip-vis:19990643) address reconstruction of one-dimensional systems from slices. We did not review their paywalled full texts. Our specific claim is the exact shape classification for a two-dimensional compact sky, including an equilateral obstruction and equal-long-side proof with real triple data. Priority remains open.

## Checks and possible counterexamples

1. A naive shrinking argument for the longest side fails for an isosceles triangle with two equal longer sides. The alternate-shell recurrence resolves this case even at rational rotation angles. Lean confirms the integer proof. An explicit numerical trial with angle 2.49 radians shows a real triple-product difference about 0.00725 for this class.
2. Switching the conjugate branch at zeros could break uniqueness for general sampled phase data. The analyticity argument selects a single global branch only under the continuum hypothesis. Finitely many circles admit genuine ambiguities, demonstrated by a compact differential perturbation in the paper.
3. The positive eight-spot skies might have differed by a trivial motion. The verification program tests every possible translation and central inversion, then separately enumerates all 64 pair and 512 triple contributions. Both skies have identical maps of the 27 pair and 79 equilateral triple Fourier coefficients. A non-equilateral triple’s real part differs by 5/162 exactly, independently proving inequivalence. Numerical tests using physical positions probe 404 rotated and scaled equilateral arrangements.
4. Arbitrarily small changes away from equilateral geometry can make recovery badly conditioned over a bounded range. Sensitivity, source color variation, bandpass effects, sparse coverage and detector integration need further assessment. Direct reconstruction on measured data is unverified.

Run `python3 check.py` for exact enumeration and direct field evaluations. The Lean file checks the bounded recurrence, algebraic product identity and unequal triangle witness. The growth and analytic continuation arguments require mathematical review.


## Additional check before inclusion

Checked that the real triple observable fixes a single branch of conjugation by connectedness and real analyticity. For an isosceles triangle with two long sides, the alternating imbalance forces linear growth on a second circle, which compact support excludes. Recomputed the unequal edge Gram ratios and checked the two weighted sky maps in real and reciprocal coordinates. The result needs an open two-dimensional set of scales and angles, and does not justify replacing that set with a long finite list.


## Second review, 31 December 2026

Two AI-assisted reviews checked this draft and an adjudication combined them. The theorem and the eight-spot pair were confirmed. The triple products agree on random equilateral triangles to rounding error, and the unequal triangle separates them by 5/162.

**What changed.** For almost every shape the theorem follows from a moment expansion, and the first version did not say so. The paper now says it in the abstract and proves it. It credits [Lachaume (2003)](https://arxiv.org/abs/astro-ph/0304259) and [Faraji and Broderick (2026)](https://arxiv.org/abs/2608.23690) for expansions of closure phase in image moments. We added a second proof through the logarithm of the Laplace transform. It covers every unequal shape in one paragraph. The earlier proof stays. An example with sides 1, 1 and 0.6807604831 shows why dividing out one coefficient at a time does not cover every shape.

**Still open.** The data are ideal, with exact values over a continuous range of sizes and angles. We found no earlier statement of the classification, and nobody outside has confirmed that.
