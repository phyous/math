# Angular momentum loss at order q⁹ for eccentric equatorial Kerr orbits

**29 December 2026 · Proposed derivation, pending independent review**

**Current verification** · [11-page preprint](output/pdf/Kerr-verification.pdf) · [Review guide](publication/README.md) · [Exact forecasts](publication/forecast.json) · [Test output](publication/tests.log)

The additional verification round recovered the four further B9 terms e³⁴ through e⁴⁰. The proposed leading angular terms at spin powers 22 through 25 matched a new finite-field calculation through e⁸. See the separate [B9 audit](publication/b9review/README.md), [radial construction](publication/referee/README.md) and [interpolation argument](publication/bounds/README.md) for the assumptions still requiring independent review. From a fresh copy run `sh publication/run.sh` to check both rounds. The remainder of this overview describes the first round.

[Nine-page review note](output/pdf/Kerr-review.pdf) · [Fixed-spin tests and job ledger](full/README.md) · [General rule](family/combined.md) · [202 coefficient functions](family/leading.json)

**B9.** The proposed closed form passed a second calculation that solves for the waves at fixed spin and selects the explicit spin power only after summing the flux. It recovered all three recorded predictions and the next three terms through e³². The same calculation agreed with the predicted spin-11 angular coefficient at 11.5PN through e²². These are exact finite-field tests and rational reconstructions subject to the bounds in the [horizon argument](fixedproof/fixed-spin.md) and [extension](fixedproof/extension.md).

**A second prediction.** For generic eccentricity, the slowly turning ellipse changes the leading spin sequence. In angular momentum the precession logarithm changes the spin-19 and spin-20 coefficients. At spin 21 it brings the first contribution forward by one PN order, from 21.5PN to 20.5PN. Energy has the same sequence two spin powers later. The [precession derivation](soft/README.md), [epicyclic check](soft/epicyclic.md) and [fixed-spin computations](full/README.md) test different parts of this argument. The high-order interpolation is checked on extra inputs. A proof covering the entire physical sequence and an external replication remain open.

**Scope.** All results concern formal, outgoing fluxes at leading mass ratio. The direct physical size of these terms is very small in the weak field. These findings do not establish a new observation, priority or a practical improvement in detection. The original predictions and [first-stage note](output/pdf/Kerr-B9.pdf) remain unchanged. Their status statements refer to the time before the fixed-spin calculation.

## The missing angular coefficient

A small object moving around a spinning black hole loses angular momentum to gravitational waves. How does one particular spin correction to the outgoing radiation change as the orbit stretches from a circle into a highly eccentric orbit?

[Castillo, Munna, Nasipak, Brown and Evans](https://arxiv.org/pdf/2611.30437#page=19) give ten nonzero terms of this function in Eq. (B9). In [their conclusion](https://arxiv.org/pdf/2611.30437#page=16) they single it out as the gap among the leading spin terms of the angular momentum flux through 10PN. The [28 December data revision](https://github.com/UNC-Gravitational-Physics/EMRIs-Kerr-Eccentric-Equatorial-Null-Infinity-Fluxes/tree/09163036e4e7a119b6be7e4be0fef836955cd133) updates B7 and B10 and leaves B9 as a series. I found no later solution in the literature checked. Priority remains unverified.

## Proposed identity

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

## Evidence and independence

The three forecasts are in [predictions.json](predictions.json). Its original SHA-256 is `2b5372584c530cf858caef2f916002738c89f5252e93abeaf235fccd022518ca`. This file is the historical record of the conjecture at the time of forecasting. [proposal.md](proposal.md) preserves the plan as it stood before testing.

| Term of F | Actual rational mode sum | Check |
|---|---:|---|
| e²² | 107157425 / 16777216 | Recorded prediction matched |
| e²⁴ | 494399533 / 100663296 | Recorded prediction matched |
| e²⁶ | 520057741 / 134217728 | Recorded prediction matched |
| e²⁸ | 1675911495 / 536870912 | Extended sum agrees with the formula |
| e³⁰ | 16488031825 / 6442450944 | Extended sum agrees with the formula |
| e³² | 73172046935 / 34359738368 | Extended sum agrees with the formula |

- **Existing literature.** All ten nonconstant B9 terms, the circular limit and the nine other closed leading-spin angular momentum expressions in Appendix B agree. A second observable, the energy flux, gives 40 additional matching terms through e²⁰. The comparison with existing literature is retrospective.
- **Blinded replication.** A separate implementation received the orbital and source-moment references without the proposed formula or forecasts. It saved its [results](blind/predictions.json) before consulting B9 and B10. This replicates the calculation under the same physical assumptions. It is an internal replication.
- **Perturbation calculation.** The source and radial derivations were developed without the target values. A separate [mode program](harmonics/modes.py) uses the pre-integration spin −2 source and rational arithmetic. Its author had seen the predictions. The program and the workers receive no reference coefficients or candidate formula. The script also verifies integration by parts and the vanishing component of each amplitude. [compare_modes.py](compare_modes.py) combines the saved results afterward.
- **What changed from the initial plan.** The analytic argument in [matching.md](matching.md) eliminates higher multipoles and the lower spin powers before numerical expansion. This reduces thousands of possible modes to 54 through e²⁶ and 66 through e³², counting the positive-m representatives. A mistake in the projection could affect every one of these modes. The subsequent [C++ solver](full/README.md) retains the lower spin powers, higher multipoles and both radial solutions through the relevant orders. It checks the projections after the flux calculation. The two approaches share underlying perturbation equations, conventions and parts of the Fourier method.
- **Formal scope.** Lean checks the binomial series through e³², uniqueness from the first 12 rational coefficient equations for the stated degree bounds, and three polynomial identities in the radial calculation. The full field equations, contour argument and physical interpretation have not been machine verified.

## How the derivation fits together

1. [Radial matching](matching.md) controls explicit powers at fixed physical spin by keeping the paper's special-function basis. Supplement A shows why the second wave matters. Its whole tail cancels against the first wave at the retained orders. The two apparent singular terms below the tail cancel each other. Supplement B treats the modes whose leading Newtonian frequency is zero.
2. [The source reduction](derivation.md) applies the equatorial point-particle operators. It gives two moments in terms of the complex conjugate Y of the position Z used in [the local calculation](b9_local.md). The first is the complex conjugate of the mass moment I. The second is −4i/3 times the complex conjugate of the current moment J. Parseval's identity then gives exactly the two flux weights 1/32 and 1/36 used in the orbit average. The leading-spin source model was the discovery route. This source reduction supplies a derivation from the separated equation.
3. [The geodesic check](geodesic.py) starts with the Kerr radial potential, azimuth and time equations. [kerr.py](kerr.py) differentiates the moments and integrates them in an exact polynomial ring. [b9_local.py](b9_local.py) uses accelerations instead. Both keep eccentricity exact.
4. [The frequency calculation](harmonics/modes.py) represents the orbital anomaly with h = e exp(iχ) and k = e exp(−iχ). After removing the secular phase, mode n selects j−i = n in hⁱkʲ. Multiplying by the conjugate swaps the exponents in the second factor, leaving a diagonal power (hk)ᵈ. All exponents are nonnegative. Therefore h and k can each be truncated at degree 16 to recover the flux through e³². No small-frequency division is used in the resulting flux sum.

## Reproduce the checks

Use a shell with uv and Lean via elan. The local toolchain file selects Lean 4.37.1. There is no mathlib dependency. The Python packages are SymPy 1.14.0 and python-flint 0.9.0. Initial setup may fetch packages. The calculation itself uses the included source files. Run from this directory.

    sh check_research.sh

This checks the original derivation, the fixed-spin algebra, the proposed general sequence and all archived solver results. For the first stage alone use `sh run.sh`. To rebuild C++ samples and the two modified-mode experiments, see the [fixed-spin reproduction instructions](full/README.md).

To rebuild all 66 modes in a temporary directory and compare every rational entry to the saved results, use

    WORKERS=4 sh run.sh --recompute

To build the PDF, install Tectonic and run

    uv run --no-project --with reportlab --with pypdf python paper/review.py

The [PDF source](paper/review.tex) and all additional proofs are included. The calculations require no third-party account or external compute service.

## Archived modes

The [original output](results/base26.json) was extended in [two](results/extended2.json) [parts](results/extended1.json).

[Local pilot data](results/pilot.json) · [Clean replay log](results/replay.log)

The 54 overlapping modes agree individually to the common order. The complete sum agrees with 187 signed coefficients, including zeros, at spin orders zero through ten and all even eccentricity powers through 32. A clean local rerun reproduced every term of the 66 modes in 36.67 seconds with four workers. In a disposable copy, increasing the numerator of the e²² forecast by one made the comparison stop at that coefficient. The original file retained its recorded digest. Elapsed time and memory depend on hardware. Only exact coefficients are used for the comparison.

## Scientific scope

This concerns the explicit spin sector of a weak-field series at fixed e < 1 and leading mass ratio for an eccentric equatorial geodesic. It does not cover generic inclination, absorption by the horizon, second-order self-force or the full waveform. The direct size of this one correction is small in the weak field. The [projected quadrupole recurrence](family/README.md) gives a sequence of exact functions. Its proposed interpretation as a physical leading-spin sequence requires the corrections in the [combined rule](family/combined.md).

## Sources and data rights

The unmodified files in `data/` are by J. C. Castillo, C. Munna, Z. Nasipak, J. D. Brown and C. R. Evans, [Post-Newtonian expansion of the energy and angular momentum flux radiated to infinity, eccentric-equatorial orbits about a Kerr black hole](https://arxiv.org/abs/2611.30437) (2026), [UNC Gravitational Physics data release](https://github.com/UNC-Gravitational-Physics/EMRIs-Kerr-Eccentric-Equatorial-Null-Infinity-Fluxes/tree/09163036e4e7a119b6be7e4be0fef836955cd133), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Reference constants in the tests were transcribed and arranged by ascending power of e².

[Siemonsen, Steinhoff and Vines](https://arxiv.org/pdf/1712.08603#page=10) supply the source moments. [Henry and Khalil](https://arxiv.org/pdf/2308.13606#page=4) give the flux contractions. [M. Laxman](https://arxiv.org/pdf/2612.12376#page=4) gives the coordinate transformation. Applying these inputs to the missing eccentric coefficient is the conjectural step studied here.
