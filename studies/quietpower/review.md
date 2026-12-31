## Adversarial audit, 31 December 2026

I checked [Sobrino, Fazio and Acciai](https://arxiv.org/pdf/2607.11704v2), their paragraph after Eq. (4), End Matter p. 9 and supplementary Eqs. (S30)–(S40). The words about a jump have two readings. Their bound of one half is sharp uniformly over all hotter ratios. It is not sharp with the temperatures held fixed. The main new comparison is the exact continuous fixed-ratio floor, the entropy-dependent bound with its flat branch, and the matching power law on the sub-Poissonian side. Their threshold and freely optimized power formula are retained.

I searched arXiv under heat-engine and thermoelectric Fano factors, sub-Poissonian currents, minimum fluctuations, coherent transport, boxcars and thermodynamic uncertainty. I checked recent problem and research indexes and searched Zenodo and DataCite by ID and by Fano factor with thermoelectric. The authors' [numerical data](https://doi.org/10.5281/zenodo.21038772) concern their figures. [Timpanaro et al., Theorems 1–2](https://arxiv.org/pdf/2106.10205) already give bang-bang optimization with linear constraints. Their level-set method underlies the tail argument. The related [heat-current study](https://arxiv.org/pdf/2612.07836v1) bounds a different ratio. I found no earlier fixed-temperature clipping result or matched power asymptotics. Priority remains open.

I challenged the argument with reverse currents, partial transmissions, high-energy carriers with vanishing occupation and finite positive power. Jensen on signed currents would fail. A supporting line and the nonnegative partition term cover those cases. Approaching the flat branch can cost arbitrarily much in lost power. A separate constrained problem supplies the maximum available power when the count noise is strictly below one. Its bounds are on a supremum, with equality at the cutoff approached by slightly raising that cutoff. A rational calculation encloses the table values. The finite-grid enumeration and tail quadrature are independent numerical diagnostics. No laboratory data or finite-bandwidth implementation is asserted.

## Separate computational check

[challenge.py](challenge.py)

Recompute the illustrative ratios from the hyperbolic cosine formula and its series. This check targets a possible failure in the argument. It cannot certify priority or replace review of the proof.
