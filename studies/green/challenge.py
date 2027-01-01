# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Check the sharp Green lower bound by Fourier transform on the Janus strip.
A numerical check of the fixed-scalar comparison, not a solution for the saddle.
"""

from math import cosh, log, sqrt

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre


def quadrature(b, degree, end, tol):
    # dy=dρ/a, g=a²(dy²+dσ²), N=a cosh σ. For G even in σ, use e^σ G²
    # in place of cosh σ G², and Plancherel for e^(σ/2) G.
    # Integrate over k=exp(t)-1 to make the high-frequency tail cheap.
    x, w = roots_legendre(degree)
    t = (x + 1) * log(end + 1) / 2
    k = np.expm1(t)
    w = w * log(end + 1) / 2 * np.exp(t)
    z = k + 0.5j
    rmax = 10 + 0.5 * log(1 / b)
    am = sqrt(0.5 * (1 + b * cosh(2 * rmax)))

    def ode(r, u):
        # f is the decaying solution of -f_yy+(2a²+z²)f=0, with
        # logarithmic derivative q=-f_y/f and weighted integral
        # F=∫_r^∞ a(ρ)² |f(ρ)/f(r)|² dρ. Neither variable grows at the pole.
        a = sqrt(0.5 * (1 + b * cosh(2 * r)))
        q = u[:degree]
        f = u[degree:]
        return np.concatenate(
            ((q * q - 2 * a * a - z * z) / a, 2 * q.real * f / a - a * a)
        )

    # f asymptotic to const*exp(-2ρ).
    u0 = np.concatenate((np.full(degree, 2 * am + 0j), np.full(degree, 0.5 * am**2)))
    sol = solve_ivp(
        ode, (rmax, 0), u0, method="DOP853", rtol=tol, atol=tol * 0.01, t_eval=[0]
    )
    assert sol.success
    q, f = sol.y[:degree, -1], sol.y[degree:, -1].real
    assert np.min(f) > 0 and np.min(q.real) > 0
    # The source jump is -2 f_y(0)=1. Two even symmetries and the
    # Fourier normalization give the prefactor 16 times |f(0)|².
    z = 16 * np.dot(w, f / (4 * np.abs(q) ** 2))
    a0 = sqrt((1 + b) / 2)
    # High k: f≈exp(-k y)/(2k). Compare the cutoff and its double.
    return z + a0**3 / end**2


if __name__ == "__main__":
    for b in (1.0, 0.99, 0.8, 0.45, 0.1, 0.02, 0.001):
        q = quadrature(b, 42, 80, 1e-8)
        h = quadrature(b, 70, 160, 5e-10)
        n = sqrt((1 + b) / 2)
        print(
            f"b={b:.3f} N={n:.10f} Green={h:.10f} ratio={h / n:.10f} change={abs(h - q):.2g}",
            flush=True,
        )
        assert abs(q - h) < 3e-7
        if b == 1:
            assert abs(h - 1) < 5e-8
        else:
            assert h > n + 1e-5
