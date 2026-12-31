## Adversarial audit

[Higuita-Díaz, López and Roldán-Correa, §5.5](https://arxiv.org/abs/2611.14718v3) explicitly ask if the full law for all two-row grids has this order. Their graph enumeration covers seven columns. [Chern, Hwang and Tsai](https://arxiv.org/abs/1406.0614) analyze a sequential dining-table problem, including comparisons with other sequential geometries. [Došlić et al.](https://arxiv.org/abs/2312.02747) compare limiting static and dynamic densities. We searched ladder adsorption, unfriendly seating and stochastic dominance. None of those sources proves the stated finite-distribution comparison.

**Reproduction.** The [Physics Commons record for PC-90400](https://openrsi.foundation/openrsi-physics/commons/p/PC-090400/) credits He with an earlier proof of the finite-ladder dominance result and reports stronger ratios between adjacent layers. We retain the argument below for its explicit conditional estimate and exclude the study from the discovery count.

* A naive ordering by inclusion of vacancy sets is problematic. Prohibiting the next mark changes the number of future opportunities. We compare counts through an explicit path recursion and verify its stochastic sandwich before using any conditional probability bound.
* Inserting an occupied column reverses the row choices on its right. The priority integrals remain comparable because the factors use only the nearest occupied columns. We checked both physical endpoints and runs of length one. Conditioning is on the other vacancy indicators, with row orientations summed out.
* A bound stricter than one third is false. In seven columns that conditional probability at the fourth column is exactly one third when the second and sixth are vacant and the rest of the specified columns occupied.
* The integral calculation and direct recursion on available seats agree in every pattern probability through ten columns. Exact rational tests cover all vacancy comparisons and all count thresholds through fourteen. Lean checks the three algebraic cases and the mixture identity. The integral representation, covariance comparison and induction use the written proof.

Other nearest-neighbor graphs of degree three can fail the comparison, as the source paper shows. The argument uses the two-row ladder geometry throughout.


## Additional check before inclusion

We checked the precise open question in the preprint’s section 5.5. The priority integral handles vacancies at distance two and at physical ends. We checked that the one-third inequality survives averaging over unseen indicators and that the final comparison is strict only at nontrivial thresholds.
