**Archived proposal.** Written before the fleet runs. See [the current results](README.md) for what happened.

# A testable prediction for radiation from an eccentric Kerr orbit

**Research note · 29 December 2026 · Open conjecture**

A small object moving around a spinning black hole loses angular momentum to gravitational waves. How does one particular spin correction to the outgoing radiation change as the orbit stretches from a circle into a highly eccentric orbit?

[Castillo, Munna, Nasipak, Brown and Evans](https://arxiv.org/pdf/2611.30437#page=19) give ten nonzero terms of this function in Eq. (B9). In [their conclusion](https://arxiv.org/pdf/2611.30437#page=16) they single it out as the gap among the leading spin terms of the angular momentum flux through 10PN. The [28 December data revision](https://github.com/UNC-Gravitational-Physics/EMRIs-Kerr-Eccentric-Equatorial-Null-Infinity-Fluxes/tree/09163036e4e7a119b6be7e4be0fef836955cd133) updates B7 and B10 and leaves B9 as a series. I found no later solution in the literature checked. Priority remains unverified.

## What to try to prove

For a nonspinning test body on a bound equatorial Kerr orbit, let q be the signed dimensionless spin of the primary, p the dimensionless semi-latus rectum and e the Darwin eccentricity. Use the paper's normalization, at fixed 0 ≤ e < 1 in the weak-field expansion. The explicit ninth power of spin at relative 9.5 post-Newtonian order contributes

    (32/5) (μ²/M) (1−e²)^(3/2) p^(−13) q⁹ F(e)

to the orbit-averaged axial angular momentum carried to infinity. Use the outgoing-flux sign. The claim to test is

    x = e²
    F(e) = P(x) + (1−x)^(3/2) Q(x)

    P(x) = −45115/48 − (162765/32)x − (887113/256)x² − (83933/192)x³
           + (569857/4096)x⁴ + (134193/4096)x⁵ − (15/1024)x⁶

    Q(x) = 45115/48 + (34535/16)x + (82303/128)x²
           + (37851/512)x³ + (18573/2048)x⁴

This gives F(0) = 0 and F(0.5) ≈ −1446.490420904451. The tiny overall factor p⁻¹³ makes fitting a total flux a poor test. The target is the coefficient in the paper's decomposition. Differentiating nine times at q = 0 would mix in terms from logs and special functions.

**How we got here.** The known series suggested a family of functions. Trying the polynomial degrees from B7 and B10 failed for B9. The orbital period suggested separating the numerator (angular momentum emitted over one orbit) and the denominator (time per orbit). The denominator produces the fractional power of 1−e². We then derived the expression from a local quadrupole model, keeping eccentricity exact. The derivations consume zero fitted coefficients. The published results had already been seen, so comparisons with them are retrospective.

[Detailed derivation and assumptions](b9_local.md) · [First implementation](kerr.py) · [Second implementation](b9_local.py)

## Run the checks

From this directory, with Python and uv installed, run

    uv run --no-project --with sympy==1.14.0 python verify.py

With SymPy 1.14.0 already installed, run `python3 verify.py`. The two source data files are included. The verifier checks their published SHA-256 digests before parsing. It uses rational arithmetic for all comparisons.

| Test | Observed |
|---|---|
| Orbital differentiation versus acceleration and turning-point reduction | Exact agreement through spin power ten under shared assumptions |
| Angular momentum, nonspinning normalization and B1–B8, B10 | All ten functions agree exactly |
| Angular momentum, B9 | All ten nonzero coefficients through e²⁰ and the zero circular limit agree |
| Energy, leading spin powers 7 through 10 | All 40 nonzero coefficients through e²⁰ agree |
| Formal spin degree of 2,198 summands in the published 9.5PN angular flux | Only the ten explicit ninth-power terms reach degree nine under the stated counting |
| New coefficients from full Kerr perturbation theory | Pending |

## Three predictions to test independently

These are coefficients of F, including the overall sign in B9. The [prediction file](predictions.json) records them before any new Teukolsky calculation.

| Power of e | Predicted exact coefficient |
|---|---:|
| 22 | 107157425 / 16777216 |
| 24 | 494399533 / 100663296 |
| 26 | 520057741 / 134217728 |

Why the first one matters so much is a finite-dimensional result. A polynomial P of degree at most 6 and Q of degree at most 4 have twelve unknown coefficients between them. Including the circular value, the series through e²⁰ gives eleven independent constraints. Adding e²² gives a square matrix with determinant 3/2⁶⁴ in the basis above, as checked by [verify.py](verify.py). Therefore, **if** the true Kerr answer lies in this function space, the first twelve exact coefficients determine it uniquely. The next two terms remain independent tests. With no bound on the function space, even three more matches would leave infinitely many possible continuations.

## What would count as a solution

1. **Validate a separate calculation.** Implement the spin-weight −2 frequency-domain Teukolsky equation with an eccentric source and the Mano–Suzuki–Takasugi series method. Use the paper's spin convention, boundary conditions and orbital variables. Do not pass the local model or prediction values to the implementation. The paper reports a cross-check of spin weights +2 and −2 through 8PN, then extends +2 to 10PN. Start with the leading quadrupole modes, then reproduce B7 and the published B9 coefficients using the new code.
2. **Test new terms.** Have the independent calculation output signed rational coefficients and a reproducible breakdown by mode. Compare only after saving those results. Recompute a mismatch after increasing working orders, confirming harmonic coverage and checking signs and spin conventions. One confirmed mismatch refutes the claimed identity. Agreement gives evidence for the conjecture.
3. **Prove the bridge to the full equations.** Either reduce the full leading-spin flux to the orbit average in the derivation, or prove the above degree bounds and function space and certify the exact coefficients through e²². Both routes must account for the response of the black hole, propagation and coordinate conventions at the target order, for arbitrary fixed e. Present a derivation and reproducible exact checks for independent review. A finite set of sampled orbits cannot do this.

## Fleet plan and feasibility gate

The local symbolic checks take seconds. The uncertain cost is the separate perturbation calculation. Start with (ℓ,m,n) = (2,2,0) and (2,2,±1), measuring wall time, peak memory and expression growth as PN and eccentricity orders increase. Include a mode with m+n = 0 in the next benchmark because the leading frequency cancels. Recover a published lower order before scaling. Reuse the spin-weighted angular and radial expansions shared across harmonics. The public data contain final series. The eccentric source and mode expansion still require implementation.

For 9.5PN and e²⁶, the paper's mode bounds in Sec. II give ℓ = 2…11 and |n| ≤ 13. Axial angular momentum has no m = 0 contribution. This gives at most 3,510 mode triples before symmetry or more specific order counting. This is a work decomposition, not a time estimate. Check a few boundary modes and compare truncations before trusting a sum.


## Why pursue this

A single 9.5PN coefficient has a small direct effect in the weak field. The larger opportunity is to extract a family of leading spin functions from simple orbital averages. The authors raise this possibility in Sec. III. An exact expression could give future models of extreme mass-ratio inspirals a benchmark at high eccentricity, where a short eccentricity series becomes less useful. A waveform study would be needed to quantify the practical gain.

## Sources and data rights

The unmodified files in `data/` are by J. C. Castillo, C. Munna, Z. Nasipak, J. D. Brown and C. R. Evans, [Post-Newtonian expansion of the energy and angular momentum flux radiated to infinity, eccentric-equatorial orbits about a Kerr black hole](https://arxiv.org/abs/2611.30437) (2026), [UNC Gravitational Physics data release](https://github.com/UNC-Gravitational-Physics/EMRIs-Kerr-Eccentric-Equatorial-Null-Infinity-Fluxes/tree/09163036e4e7a119b6be7e4be0fef836955cd133), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Reference constants in the tests were transcribed and arranged by ascending power of e².

[Siemonsen, Steinhoff and Vines](https://arxiv.org/pdf/1712.08603#page=10) supply the source moments. [Henry and Khalil](https://arxiv.org/pdf/2308.13606#page=4) give the flux contractions. [M. Laxman](https://arxiv.org/pdf/2612.12376#page=4) gives the coordinate transformation. Applying these inputs to the missing eccentric coefficient is the conjectural step studied here.
