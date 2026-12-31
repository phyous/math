## Adversarial audit

[Pandey and Bar Lev](https://arxiv.org/abs/2611.36263v2) explicitly ask in their closing paragraph whether the hard-rod mapping can determine leakage. Their equations (6)–(14) give the forward hopping strengths. [Turner et al.](https://arxiv.org/abs/1806.10933) give the commutator diagnostic and numerical normalized scaling in Appendix B. [Choi et al.](https://arxiv.org/abs/1812.05561) discuss the first defect and ways to deform the model. We searched PXP, hard rods, forward-scattering error and leakage. [Kerschbaumer et al.](https://arxiv.org/abs/2605.23873) develop leakage theory for a different spin model and subspace. The specific claim here is a finite backward-error calculation and strictly positive asymptotic profile with the two edge coefficients in the unmodified PXP chain. A later or differently indexed derivation could overlap it.

* A first attempt to count only individual rods would miss forward moves that join neighboring rods. An open chain also permits a final even-site flip. We include both and compare the finite formula to a configuration-space calculation of backward norms for every even length 4 through 18, omitting exceptional top shells only for the cyclic tiling test.
* Adjacent hopping strengths of order $L^2$ after squaring cancel at leading order. A leading equivalent for each term cannot justify their difference. The proof uses a saddle expansion with a smooth first correction and uniform remainder away from the ends.
* A small positive numerical difference is weak evidence for strict positivity. Five-cell rearrangements give a separate conditional-variance proof at every interior density. Disjoint windows are grouped by residue class before adding the bounds.
* The absolute squared leakage grows proportionally to $L$ while its ratio to the squared backward hopping falls like $1/L$. This is compatible with earlier numerical scaling. The result gives no fixed-time loss bound for the actual revival and no claim about experiments.
* The numerical profile uses truncated positive series. Endpoint checks use a different summation with the singular geometric part evaluated in closed form. The script compares exact finite tiling recursion through 192 sites. Lean verifies the all-slot variance calculation, finite diagonal bookkeeping and a subtraction. It does not formalize the saddle analysis or the spin model.


## Additional check before inclusion

We checked the closing question in Pandey and Bar Lev and how the counting handles the last flip in an open chain. The two neighboring large terms in the error cancel, so we checked the need for the smooth next term in the saddle expansion. We keep the result about leakage in one action of the Hamiltonian separate from a revival probability.
