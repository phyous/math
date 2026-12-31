## Adversarial review

- **Prior results.** Checked Biswas et al. (arXiv:2402.10384v2, Theorem 4 and §VII), Łobejko et al. (2401.15173), the discrete to continuous mapping (2510.24253), Sparaciari et al. (1701.01703, discussion following Eq. 29), Henao and Uzdin (2010.09070v3) and the [earlier unrestricted-size argument](https://github.com/blakestone-x/math/blob/0416ce941e6b590384dd39657bffa141720de0be/Mathematical-Physics/Biswas-Lobejko-Mazurek-Horodecki-Finite-Catalytic-Two-Stroke-Engine-All-Heat-Rays-20261226/main.md). We exclude priority for general enhancement and for equal-flow qubit cycles. The point is an all-unitary upper bound at the specified dimension, its saturation and the sharp additive error law. Searches on arXiv, Crossref and GitHub included the source ID, two-stroke engines, passivity activation and catalyst dimension. [PC-90984](https://openrsi.foundation/openrsi-physics/commons/p/PC-090984/) studies asymptotics of the maximum extracted work in a five-level example, a different objective. Broader activation and finite-catalyst literature remains a priority risk.
- **Ties and zero populations.** Allowing equal-population edges would incorrectly count reversible directions. Top subsets chosen to include precisely the gaining ties give a strict transfer decomposition. Zero catalyst populations can receive in an open path but cannot be in a strict closed cycle. Python tests mixtures of all pairs of permutations of three tied five-entry inputs, two with zeros.
- **Boundary attack.** At cold inverse temperature log 4 the putative best numerator and denominator give equal product probabilities. Exact optimization of all 40,320 three-qubit permutations gives efficiency 1/2 there and 3/4 at log 5, in accord with the strict formula. We also tested the cold-gap obstruction and qutrit products. The bound against coherent unitaries rests on a proof, beyond permutation enumeration.
- **Marginal attack.** The approximate-return extremizer has negative cold heat and expends catalyst purity. It saturates a linear inequality on a single stroke. It does not model a repeatable cycle. Choosing distinct body labels in each rotation forces all catalyst coherences to trace out.
- **Formal scope.** Lean 4 checks the signed-sum lemmas over rationals and the table's exact integer comparisons. It omits the decomposition into paths, the physical trace norm and the permutation construction. No experimental, external or global novelty claim.


## Additional check before inclusion

We checked how strict ordering survives ties by including only the receiving members of the tied set in a top subset. Cancelling adjacent labels preserves the product ratio and makes the final pairs disjoint. We also checked that the saturation example for an imperfect reset has negative cold heat and spends the helper’s initial state. The earlier unlimited-size argument is credited separately.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper independently and an adjudication compared them. Both found the theorems correct. One re-derived by hand the open-path count behind the $(d-1)$ factor in the law for imperfect return, and it holds. A separate linear program on random three-level bodies never exceeded that law, saturated it on a chain-shaped helper, and with exact return nothing beat $r$.

The main finding concerns priority. [Ruge Lin's Theorem 1](https://github.com/GoGoKo699/Catalytic-Engine-Work/blob/bcfb86058db0fb3c6b5873fc8bb2534b0f3026c5/science/frontier.md), public since 27 December 2026, already gives the best efficiency at every catalyst size for a pair of two-level bodies, by the same proof. The first version of this paper did not cite it, and the first review missed it. The example with steps at 3 and 11 levels is Lin's theorem in other units. We withdraw it as a discovery.

What changed in the paper:

- The abstract and the section on earlier work credit Lin's Theorems 1 and 2 and say what remains new. That is bodies with any finite spectra, the size criterion for any full-rank diagonal state and the sharp cost of imperfect return.
- The numerical section says that its two-level examples follow from Lin's theorem and gives the change of units.
- A new paragraph shows that the best efficiency can come with almost no work. The bound is credited to an earlier public manuscript and the work values were computed again.
- Two more public records are credited: the October 2026 proof that some finite catalyst always helps, and the note of 27 December 2026 that contains one direction of the size criterion.

Still open: independent expert review, and the largest work available at the best efficiency for general bodies. The optimum for general bodies reuses Lin's argument, so the law for imperfect return is the strongest new part.
