## Adversarial audit

* [Bendory, Edidin and Kreymer](https://arxiv.org/abs/2103.01551), §5, Conjecture 5.1 asks for linear random sampling. We refute that reading for uniform entries at each fixed order and prove a sharp hitting time with fixed erasure tolerance. The conjecture does not specify every sampling detail. The two precise laws we handle are stated explicitly. Dense generic linear measurements and carefully designed subsets [Mataigne et al.](https://arxiv.org/abs/2407.07655) are compatible with the result.
* A coupon-collector lower bound alone does not address uniqueness after coverage. The proof must exclude hidden torsion as well as real null directions. The seven-frequency determinant counterexample reaches ordinary full rank and still has an extra sign ambiguity. The universal abelian quotient controls this without choosing a finite list of possible phases.
* Related random binary matrix hitting results, e.g. [Cooper et al.](https://arxiv.org/abs/1806.04988), use different rows and a different coefficient field. We also screened high-order spectra and bispectrum inversion preprints and citing records. No competing proof covering the present model was identified. Priority has no external confirmation.
* Tuple coordinates can coincide. We use independence of distinct positions, count classes once for coverage and count positions for the singleton test. Distinct sampling can still repeat a product by permutation. Hypergeometric corrections, the real conjugacy exceptions and the union over fixed-size deletions are included.
* The rank replay uses exact arithmetic for complex and real cases and independently compares integer elimination with full minors. The finite experiments warn against trusting coverage at small lengths. They establish no stability in the presence of noise.


## Additional check before inclusion

We checked equation (1.4) and conjecture 5.1 in the original paper, including the distinction between sampling entries uniformly and measuring generic linear combinations. We reviewed the covolume bound after a rank change, cancellation of a single anomalous position, the missing-class obstruction and the different treatment needed at real self-conjugate frequencies. The conclusion is asymptotic and concerns the stated sampling laws.


## Second review, 31 December 2026

Two AI-assisted reviews checked this draft and an adjudication combined them. The lemmas were checked line by line, and independent exact simulations at first coverage behaved as the theorem predicts. No error was found.

**What changed.** The first version did not cite the closest earlier theorems. [Łuczak and Peled](https://arxiv.org/abs/1607.06985) proved in 2016 that integral homology of a random complex vanishes at the last coverage. [Xu](https://doi.org/10.5281/zenodo.23643868), Theorem E.2 and Corollary 11.5, proved integer recovery at coverage when each position has its own list. Xu's Lemmas D.1 and E.1 match our Lemmas 2 and 3 in method. [Balister, Illingworth, Scott and Tamitegama](https://arxiv.org/abs/2612.23357) proved a hitting time for reconstructing a group table from random entries. [Xu's second paper](https://doi.org/10.5281/zenodo.25267904), Theorem 2.1, already allows a shared list for third-order products of complex signals at some lengths, and the paper says so. The paper now presents the proof as an extension of this method to one shared list, real signals and erasures. It also says that the conjecture of Bendory, Edidin and Kreymer is refuted for uniform random entries only, since its authors do not define the random law.

**Still open.** The statement is asymptotic and small cases do fail. Priority for the shared-list case has no outside confirmation.
