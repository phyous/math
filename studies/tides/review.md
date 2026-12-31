## Adversarial audit

* A first literature pass missed two public manuscripts. [EDGE-Public §§7–8](https://github.com/LUOLINGc325/EDGE-Public/blob/966754083afb10833d85582cd4d2590ecd8db476/papers/newtonian-moment-love-feasible-region/paper.md) already resolve sharpness and determine the quadrupole region up to $35/39$. [Zhang and Cui](https://github.com/DelicateNorman/planet-inertia-tides/blob/baaf51f567066a284a503e2e1043a5ed7bcd614e/proof.md) analyze a competing layer and density budget. The claim here is the **remaining exact branch above $35/39$**, including the sharp $5/2$ transition and a uniform-shell optimizer in the limiting class. The global constant is Ragazzo's and the matched-core idea is prior work. No external priority claim is made.
* Merely optimizing a few layers would leave arbitrary profiles untested. The key check is a comparison function on the two-dimensional state $(q,f)$. It has a decreasing or flat dependence on the local density fraction. A downward jump can only raise the barrier. Between jumps the uniform-shell flow and the affine slack prove the direction for arbitrary gradients.
* The algebraic branch could have folds or lose the sign of its slack. Integer Sylvester determinants and interval-to-half-line polynomial signs exclude both throughout the open interval. The script checks the differential identities by coefficient comparison and the critical expansion with an arbitrary second-order remainder.
* A singular density violates the admitted class. Twelve profiles replace its center, keep mass and inertia exactly and approach the endpoint, with the original Radau variable integrated separately. Moving the mantle interface in either direction at fixed moment lowers the objective in all four examples. Of 500 random monotone controls, 295 lie in the new moment range and each is strictly inside the interval.
* The Newtonian equilibrium model allows density jumps and no common upper cap on central density. Actual materials, finite resolution, elasticity or frequency dependence can impose stronger limits. The Lean fragment checks only the stated algebraic pieces.


## Additional check before inclusion

We separately reconstructed the derivative along a uniform shell and the matching of mass and moment through the central cap. A second symbolic calculation recovered the same two resultants. A root count by Sturm sequences found no zeros in the open unit interval. We checked the direction of the comparison when density jumps downward, contact at the seam and the strict deficit for regular centers. The previous sharpness result below 35/39 is credited to the public manuscript.

## Second review, 31 December 2026

Two AI-assisted reviews checked the paper again and agreed with it. Two separate optimizations over layered planets approached the curve from the allowed side and never crossed it. Ragazzo's paper and the EDGE-Public manuscript both leave this branch open, and both are credited.

What changed: nothing in the paper. The public summary now names Ragazzo's bound and says how small the improvement is, at most about 0.14%.

What is still open: elastic, frequency-dependent or relativistic interiors, and limits on the central density. The result does not change what we infer about any real planet.
