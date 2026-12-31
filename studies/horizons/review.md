## Adversarial audit

- We used the 7% three-length benchmark from Pedrotti [3]. That study reconstructs expansion histories with integral responses, an equality condition and smoothness priors. Conversion of vacuum-like to stiff behavior also appears in acoustic dark energy [2]. Our proposed contribution is a sharp comparison theorem subject to separate conservation and slope bounds, plus a controlled example of how recomputing ionization changes the endpoint requirement. These ingredients do not establish priority.
- The theorem requires a decreasing kernel ratio and ordered switches. Both numerical grids check those conditions and reproduce CAMB's sound length and diffusion wavenumber. Retuning the sound condition after lowering the endpoint by 5% or 15% fails the diffusion target.
- Ionization feedback is the main attack. The smoothed frozen solution misses the 7% diffusion target by nearly three percentage points after recomputation. A three-parameter retune gives a much smaller endpoint share, with all three targets reproduced to better than one part in a million in absolute fractional reductions. Mesh refinements and a direct background comparison check the CAMB input. This is a numerical existence test in one implementation, without a global optimum or a second recombination code.
- The retuned model fails the angular test even after changing the late vacuum density to give a present rate near 73.04. We do not model perturbation stability, fit spectra, infer extra energy or resolve the Hubble tension. A pressure bound on the background permits histories which may be ruled out as microphysical models. The equality convention and fixed ordinary densities are material assumptions.


## Additional check before inclusion

Checked the direction of the slope restrictions before and after the plateau and the sign of the weighted difference after the crossing. The frozen optimum assumes the ordered solution exists. The new history is a numerical example at the original last-scattering epoch. The angular-scale failure must accompany any interpretation.

## Second review, 31 December 2026

Two AI-assisted reviews read the paper independently and an adjudication compared them. Both accept the frozen theorem and the responding example. The 22.3% minimum was reproduced by a direct optimization, and the responding example by a separately written three-level recombination code. That code gives reductions of 7.00%, 7.02% and 7.01% for the sound, damping and equality lengths. With ionization frozen the same history gives only 5.1% for damping. We reran it for this revision. This answers the earlier remark that a second recombination code was missing.

What changed in the paper:

- The first version did not say that [Pedrotti 2026](https://arxiv.org/abs/2604.25813) presents about 15% as a stringent lower bound on the increase at last scattering. The paper now says so and says that the bound fails once ionization responds, with 8.05% in place of 15%.
- The 24.3% peak near redshift 1689 now stands next to that number, in the abstract as well. The example has less extra expansion at last scattering and more of it earlier.
- [Knox and Millea 2019](https://arxiv.org/abs/1908.03663), Appendix A, are credited for describing the ionization effect without calculating it, and Hou et al. for including it for extra neutrinos.
- We added a test of Pedrotti's own logistic step. A 7% shorter damping length needs an amplitude of 0.119 with ionization recomputed and 0.181 with it frozen.

Still open: a sharp minimum when ionization responds, perturbations, and a fit to data. The example misses the observed angular scale by about 7%, so it is a counterexample to a bound and not a candidate universe. Independent expert review is pending.
