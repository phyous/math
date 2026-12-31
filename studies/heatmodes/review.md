## Adversarial audit on 31 December 2026

### What is new

Acciai and Sobrino, arXiv 2612.07836, Eq. (39), Fig. 4, Sec. IV and Appendix C, derive the circulation lower bound and give numerical evidence about its sharpness from samples with one channel per terminal. Their inequality survives. The problem addressed here is its attainability, and the distinction between numbers of reservoirs and modes. With at least four terminals, finite mode count in the measured lead imposes a denominator threshold at intermediate directional asymmetry. The other result is a sharp one-mode bound uniform in the number of terminals. The old uniform bound at inverse asymmetry one half is 0.66048. For one measured mode the sharp lower limit is 0.73794. An explicit five-terminal two-mode conductor beats that latter number.

### Priority search

Read the primary paper through Appendices B and C. Searched arXiv for the article number, authors, heat-current and coherent-conductor uncertainty relations, single-channel, chiral, asymmetric and broken-reciprocity variants. Checked 2502.07917 and 2507.01214 for related saturation results on particle currents, 2503.13851 for linear response with probes, 2611.27884 for response bounds, and 2612.04346 for chiral three-terminal machines. Their observables or constraints differ. Searched local AI research records by ID and subject. DataCite and Zenodo searches used 2612.07836, the title terms, and thermodynamic uncertainty with chiral and single channel. No equivalent denominator threshold or one-mode envelope was found. The sources do establish narrow-filter saturation, circulation arguments and binary relative entropy techniques in their own settings. This work does not claim priority over those methods.

### Main risks checked

* An unrestricted circulation need not come from a unitary. Whole permutation layers realize the desired rational mixture with enough measured modes. The converse uses row orthogonality and near-projection spectra. Squared amplitudes alone would miss that constraint. The proof allows large reflection blocks, including in the lead of minimum occupation.
* Taking a near optimizer to the boundary could lose the strictness of path splitting. The coordinate comparison, negative small-distance correction, and reverse cost at the opposite endpoint keep the limiting edge nondegenerate. Normalizing even when the total transmission tends to zero is essential. The integer distance error is little-oh of that transmission.
* The direction bound is on whole reservoir blocks. The entropy compression splits a copy of each outgoing direction using an extra reflecting mode of the same occupation. This preserves all measured quantities. It does not assume inequalities on individual modes. The compression retains the unmeasured coherence through the matrix variational bound. Partial reflection contributes a nonnegative noise penalty.
* For the numerical comparison the series have positive tails only starting at index three in the one-mode case. A rational Bernstein subdivision proves the global lower bounds. The five-lead example and upper endpoints have separate rational bounds. The 480 direct complex scattering checks include mode grouping. They are diagnostics. Lean checks identities, not the limiting or matrix inequalities.

### Limitations

This is an infimum for arbitrary energy-dependent unitary scattering at positive net emitted heat. The only directional restriction is at the observed lead. A lower bound on delivered heat, a prescribed implementation or fixed finite reservoirs for the one-mode global optimum may all raise the minimum. We prove a strict finite-mode gap in the forbidden cases without computing its size in general.

## Separate computational check

[challenge.py](challenge.py)

Test the integer support inequality on independent unitary block models and examine leakage in a proposed relaxation. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
