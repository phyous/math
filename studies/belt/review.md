## Adversarial review, January 1, 2027

### What is actually new

[Tsai, §7, Equation (8), Supplement S8.3–4](https://arxiv.org/abs/2612.31722v1) already introduced the finite-shell nonnegative profile test, with exterior densities and a trial-norm versus minimum-response check. The supplement itself shows degraded coverage from thinner injections. [Perivolaropoulos](https://arxiv.org/abs/2612.43910v1) supplies the nominal model, the larger overlapping transit set, smooth-force likelihood, brightness diagnostics and ring and recoil stress tests. We reuse the orbit software explicitly. Neither paper supplies a positive minimum over all infinitesimal shell locations for this experiment.

The new step couples continuous crossing integrals to a signed adjoint enclosure on real fitted astrometry. Four thin responses produce the upper bound in this numerical model. We also fit time and brightness dependent motion offsets, test uncertainty beyond an independent Gaussian model, and show why arbitrary shell atoms admit first variation in a smooth force model. The minimum-norm geometry, gravitational law, projected least squares, spherical Student ratio and centered-ball inequality are established tools. A repaired 256-bin comparator nearly matches the length of the repaired four-radius score. Data-dependent upper limits should be distinguished from this design-only comparison.

I screened arXiv through December 31, 2026, DataCite including Zenodo, Crossref and indexes including HexagonMath, RStation and Physics Commons on January 1. Queries included the two arXiv numbers, Gaia DR4 and asteroid gravity, spherical mass shells, solar system density and asteroid dark matter. The recent [motion calibration preprint](https://doi.org/10.5281/zenodo.25467032) motivated an explicit robustness fit. Planetary ephemeris and asteroid studies have other density assumptions. No earlier continuum result on these data was identified. Indexing delays and preprints without the search terms are possible.

### Hostile checks

* **Inaccessible radii.** Without force information at both boundaries the projected optimum could be zero. We include the endpoints and both exterior columns, plus the Sun and observer adjustments. Allowing arbitrary signed nuisance mass just outside the band actually destroys identifiability.
* **Discontinuous crossings.** A finite radial sample can miss a dip at an orbital turn. We bound any partial strip contribution with cubic Bernstein coefficients after splitting the radial polynomial into monotone arcs. The integral never depends on the value at a single crossing. The half-step replay checks discretization sensitivity. The interpolation and floating-point calculations still enter as assumptions.
* **Data reuse.** The score search used the projected columns and their geometric responses. The scale fit also removes the score and all 16 comparison columns. Unknown unmodeled radial structure can leave a nonzero mean in the residual. The coverage argument explicitly allows this. The orbit fit and transit selection remain fixed-design assumptions.
* **Calibration dependence.** Timing corrections estimated in 55 groups and additional ring and recoil columns move the nominal endpoint from about 2.97 to 5.24 in units of $10^{21}$ kg. White-noise assumptions and fixed-ephemeris approximations must accompany either value. The two-way cluster calculation is a sensitivity diagnostic. The parameter bounding anisotropy is not measured.
* **Numerical reproducibility.** The three imported third-party modules of the pinned public archive were inspected. An initial modular reconstruction and a new full run of the assembled optional program gave identical compact-reader output. The signed strip files matched byte for byte. The largest discrepancy among 2,967 numerical JSON fields divided by one plus the absolute original value was below $1.5\times10^{-13}$. Differences across machines are possible. The included file digests are SHA-256 for gravity.json, 08fc0b294c052deaccf76eb38b8f6bdee7eb14f6e3b12dd4b7b759cfc1bf30c7, and strips.csv, cd1aef485f94c3bf309a9f89612f13f3d81d8fa4b2a426f59478ad2c8f3d7440.
* **Scope of independent checks.** A separate internal reconstruction used the nominal fit outputs with a separately propagated Green response, a different crossing interpolant and linear solver. It recovered the reference 16-bin weights and the preliminary thin-grid support and also checked the Studentized coverage. The checks share the same upstream data and force conventions. No outside peer review or survey validation is implied.

### Independent checks of the mass limit

We checked the first variation at nontransverse crossings, the signed partial-strip bounds and the Student argument with a possibly shifted residual. The crucial assumption in the first variation is zero time spent exactly at the threshold. For the Student argument the least singular value after restricting off the score direction is controlled by distance to the score line. The step using spherical symmetry also requires the stated density condition.

The compact [challenge](challenge.py) uses the exported decimals as exact rationals. It checks positive definiteness, solves the contact equations by determinants, verifies the inequalities for every unused column, and obtains the variance from a determinant ratio. It confirms all ten rounded limits in the five-model comparison and checks the chart against the signed strips. Exact arithmetic here cannot correct orbit or observational errors.

The optional [orbit check](belt_challenge.py) uses a separate calculation at the four contact radii. It shares the nominal data and orbit convention. Across 3,437 objects and four model choices the largest normalized Gram discrepancy was below $1.21\times 10^{-9}$. This check alone gives no guarantee between radii. A separate calculation of the inclusion probability at the inner edge gave 0.85269.

To reproduce that second check after §7's full rebuild, use the same packages, verified archive and output directory. This command also **runs third-party code** from the archive.

    python3 belt_challenge.py --run-nominal-code GaiaDR4_AJ_analysis.zip run

## False variants and limits, January 1, 2027

The compact test integrates both sides of the signed strip envelopes against the volume weights in all 16 bins. It also checks the order of the five nested Gram matrices and inverts the stated ceiling to the implied Student quantile. The optional orbit check propagates 16 volume columns and four contact columns by direct forcing. The largest normalized discrepancy in the resulting 21 by 21 Gram matrices was below $1.21\times10^{-9}$. The new direct calculation gave $2.970024$ and $5.236146$ in $10^{21}$ kg for the reference and combined fits. Nine probes per model away from contact do not by themselves bound all radii. These limits depend on the calibration and do not constitute a mass detection.

From the repository root, run `python3 scripts/mutations.py belt` to test the [deliberate changes](mutations.json) on disposable copies.
