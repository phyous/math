# Cosmic topology · reproducibility

Work in a copy of the unzipped sky directory with Python 3.12 and uv. Keep assertions enabled.

    python3 exact.py
    uv run --python 3.12 broad.py
    uv run --python 3.12 direct.py
    OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 uv run --python 3.12 attack.py

Read note.md for the claim, assumptions and prior work. All data are exact calculations or simulations. No telescope observations were used. The experiments assume exactly equal class priors. The orientation is independently selected once per sky in the blind experiment.

## Exact coefficient algorithm

In the eigenframe of a unit tensor Q, take the first row v of a uniform rotation. Put z = v^T Q v and e = v^T Q² v. The remaining two rows are a uniform angle in the perpendicular plane. Its restricted tensor has trace -z and squared eigenvalue gap 2 - 4e + z². Thus the diagonal energy is 3z²/2 + (1-2e+z²/2)w, where w is independent and has the arcsine distribution on [0,1].

For eigenvalues l_i, the product of (1-u l_i-v(1-2l_i²)) raised jointly to power -1/2 generates mixed moments of z and 1-2e. Multiply the u^i v^j coefficient by i! j!/(3/2)_(i+j), by the Dirichlet(1/2,1/2,1/2) law of row squares. The polynomial P in exact.py stores the product before taking its power, omitting the constant 1. Its last variable is tr(Q³). The recurrence follows by differentiating along radial scaling, 2P dF = -F dP. Everything through integration is rational, except the known-axis column for one shell which uses floating point. A strictly monotone truncated polynomial in s² suffices for each table row. The actual likelihood need not be monotone for the enclosure.

- accuracy.csv encloses blind accuracy at eight wave shells. N counts signed vectors. series.csv checks both signs and the weak-contrast limit. moments.csv lists the polynomial coefficients in ascending powers of s², one row per degree k.
- broad.csv encloses the all-wavelength toy values. Arb interval arithmetic and explicit remainders bound the wave sum. The certified contrast interval is replaced by a nearby rational for the exact series. On [0,1/2], the absolute derivative of the log density is at most 7, so the Bayes score changes by at most twice the contrast displacement. The table prints outward-rounded limits. scaled_contrast is just an illustration.
- direct.csv is an independent floating-point check of broad.csv. The original frequencies are summed up to radius 300, then the omitted analytic tail is bounded using the exact expression for j_2. The padded-cube comparison uses |x| ≤ |k|+√3/2. These bounds concern the tail, excluding roundoff.
- attack.py enumerates Gaussian covariances directly, integrates over rotations using Euler angles and tests samples of waves, degenerate covariances, doubled shells and the shared-frame control. It also builds 100,000 coefficients by theta multiplication and checks a family of Hecke recurrences. spectrum.csv summarizes finite contrasts. These finite tests cannot prove an asymptotic bound.
- run.txt records the numerical checks in one run. Last digits and Monte Carlo output may vary by platform.

Theoretical upper exponents require the stated automorphic hypotheses. Numerical agreement is not a verification of those hypotheses, the release, or priority.
