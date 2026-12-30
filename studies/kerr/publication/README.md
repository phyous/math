# Verification of the Kerr flux proposals

**29 December 2026 · Internal research draft for independent scrutiny**

[11-page preprint](../output/pdf/Kerr-verification.pdf) · [Forecast](forecast.json) · [Criteria fixed before running](protocol.md) · [Test output](tests.log) · [Larger truncations](stress.log)

## Claims a reviewer can challenge separately

1. The signed B9 expression in Eqs. (1)–(3) concerns the explicit q⁹ v¹⁹ term in the angular momentum bracket of Castillo et al. The first 11 even eccentricity coefficients through e²⁰ are public. The 10 further even coefficients through e⁴⁰ agree with our proposed closed form. A failure of the field calculation at e²², with the same basis and normalization, would be particularly informative. It is the first coefficient outside the original series and removes a one-dimensional ambiguity within the proposed degree bounds.
2. The [general sequence](../family/combined.md) predicts a precession contribution beginning at spin powers 19 and 21 in the angular and energy leading sequences. The earliest affected orders are v³⁹ and v⁴³. The first *changes of order* occur at q²¹ v⁴¹ and q²³ v⁴⁵ respectively. The lowest nonzero eccentricity power for the precession contribution is e⁴. The angular coefficient of q²¹ v⁴¹ e⁴ is 117396186233749 / 149646281959190016. An additional independent contribution at the same weight could invalidate the general sequence without invalidating B9.

Here v = 1/√p. These are coefficients inside the normalized outgoing brackets at leading mass ratio on equatorial eccentric geodesics. Use the unshifted spin-function basis of the [B9 review](b9review/README.md). The power of spin extracted this way is different from a Taylor coefficient of the complete flux in spin. Circular, extremal and joint strong-field limits require separate analysis.

## What changed after the first review draft

The [initial fixed-spin checks](../full/README.md) and their 780 input points are development data. The only new production calculations in the second round are below. Each holds the spin fixed until the full mode sum is assembled. The forecast and criteria were saved locally first. The implementation and its authors had access to the hypothesis. The checks are internal and share a solver lineage. The hash file provides a consistency record and no trusted time stamp.

| Observable | Points | New test | Result |
|---|---:|---|---|
| Angular momentum at v¹⁹ | 94 | Four even orders e³⁴ through e⁴⁰ over three fresh fields | All reconstructed fractions match |
| Angular momentum through v⁴⁵ | 88 | Four leading terms q²² through q²⁵ with π nonzero | All agree modulo 709999981 through e⁸ |
| Energy through v⁴⁵ | Same 88 | New specialization and new spins for the energy transition | All agree in the same field through e⁸ |

The 94 points use [batch A](testdata/eccA.json), [batch B](testdata/eccB.json) and [batch C](testdata/eccC.json). The [joint result](testdata/joint.json) uses one set of mode amplitudes for both observables. There are 39,160 new comparisons to published values, 94 × 20 × 11 plus 88 × 21 × 5 × 2. These include zeros and repeated evaluations of the same series. Do not infer statistical significance from their number. Two pilot points for the joint solver and four local wider-cutoff reruns are excluded from the count.

The [joint solver](joint/run.cpp) sets π to 13 in the field, treats frequency signs separately where needed, restores even zeta terms, and keeps the axisymmetric energy modes. Its [verifier](verify.py) checks published controls, both parities, denominator padding, unused points and the total against the isolated mode. A separate interpolation in t uses the pole at a square root of −1. Four selected points match under [wider truncations](stress.py) across all 3,680 entries, including zeros. A separate [Newton interpolation](bounds/check.py) tests both ends of the allowed degree range without consulting the predictions. Finite fields test formal coefficient identities. None of these computations evaluates a detector waveform or measures a physical flux in the sky.

## Analytical checks and limitations

- [B9 audit](b9review/README.md) evaluates the normalized radial solution via the horizon sum and derives the two polynomials by a separate radial-coordinate calculation. [Orbit quadrature](orbit.cpp) tests the projected formula directly at six real eccentricities to 0.999. Both depend on the spin-selection argument.
- [Regulated horizon construction](referee/README.md) gives a proposed way past the first singular pivot of the low-order radial treatment. Its argument uses a weighted sequence space, a noninteger multipole contour and zero-free normalization. Review the interchange of limits and matching on that contour carefully.
- [Finite interpolation bounds](bounds/README.md) and the [divisor argument](bounds/prime-reduction.md) explain why the polynomial interpolation is expected to identify the highest explicit coefficients through v⁴⁵, including nonzero π. They rely on an analytic continuation of the normalized wave and the special-function basis. The proposed proof for the exact formal problem does not certify the C++ implementation or each intermediate modular division.
- [Lean](../formal/Publication.lean) checks four further B9 fractions and ten leading slow-mode multipliers by exact rational calculation from the generating functions. It does not prove either underlying physical identification.
- The general rule for arbitrary spin power is a conjectured physical consequence of the supplied derivations. Finite computations cannot establish it for every spin power. The analytic methods, code and draft were developed with substantial AI assistance. No outside peer review or independent external replication is represented here.

## Reproduce from the archive root

Use Python 3.11 or later, uv, C++17, shasum and Lean via elan with the included toolchain. The wrapper pins SymPy 1.14.0 and python-flint 0.9.0. The local test host used Python 3.15.2, Apple clang 21 and Lean 4.37.1. Initial package or toolchain setup can require downloads. All test data are included.

    shasum -a 256 -c SHA256SUMS
    sh publication/run.sh
    sh publication/run.sh --stress

The regular check uses archived wave samples and recomputes the derivations and orbit quadratures. The optional stress run rebuilds four high-order samples with increased cutoffs. To rerun every new production sample in temporary directories and compare entries, run the separate, CPU-intensive replay. The batch option selects one group.

    python3 publication/replay.py --workers 4 --batch eccA
    python3 publication/replay.py --workers 4

For the original sweeps see [the first solver guide](../full/README.md). To regenerate the figure from the archived data and build the PDF from [TeX](../paper/verification.tex) install Tectonic and run the following.

    uv run --no-project --with reportlab --with pypdf python paper/verification.py

## Provenance

The [source paper](https://arxiv.org/abs/2611.30437v1) identifies the open B9 series in its conclusion and Appendix B. The official [28 December data version](https://github.com/UNC-Gravitational-Physics/EMRIs-Kerr-Eccentric-Equatorial-Null-Infinity-Fluxes/tree/09163036e4e7a119b6be7e4be0fef836955cd133) includes angular v3 and energy v2. The [original data attribution](../README.md#sources-and-data-rights) applies. No determination of publication priority follows from this source check.
