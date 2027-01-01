# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Independent two-dimensional quadrature using projections of Gaussian columns.
Compares positive bias and noise components directly. No simulation or asymptotic expansion.
"""

import os

for name in (
    "OMP_NUM_THREADS",
    "OPENBLAS_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "MKL_NUM_THREADS",
):
    os.environ[name] = "1"
from functools import lru_cache
from math import lgamma, log, sqrt

import numpy as np


@lru_cache(None)
def nodes(n, level):
    # Z, Y, U have df n-1,1,n. Integrate U in log coordinates.
    # Use u = exp(v)/(n-1+t_i) for the reciprocal-square transform.
    L, R, step = (-33.0, 11.0, 0.2) if level == 0 else (-44.0, 14.0, 0.125)
    a = n / 2
    r = np.arange(L, R + step / 2, step) / sqrt(a)
    U = (n * np.exp(r))[:, None]
    gamma = np.exp(a * (log(n / 2) + r) - U[:, 0] / 2 - lgamma(a)) * (step / sqrt(a))
    assert abs(gamma.sum() - 1) < 2e-11
    v = np.arange(-42.0, 35.0, step)
    return U, gamma[:, None], np.exp(v)[None, :], step


@lru_cache(None)
def getrisk(n, tx, ty, level):
    U, mass, ev, dv = nodes(n, level)
    noise = 0
    diag = []
    for t, h in ((tx, ty), (ty, tx)):
        q = h / (h + U)
        # Project column i parallel and perpendicular to the other column.
        # S_ii=1/(t+Z+qY), p_2ii=S_ii^2*(1+YU/(U+h)^2)
        # and (SWS)_ii=S_ii^2*(Z+q^2*Y).
        u = ev / (n - 1 + t)
        Y = 1 / (1 + 2 * q * u)
        Z = (n - 1) / (1 + 2 * u)
        weight = (
            mass
            * dv
            * u
            * u
            * np.exp(-t * u - (n - 1) / 2 * np.log1p(2 * u))
            * np.sqrt(Y)
        )
        diag.append(t * t * np.sum(weight * (1 + Y * U / (U + h) ** 2)))
        noise += np.sum(weight * (Z + q * q * Y))
    return np.array([*diag, noise])


def penalties(n, tx, ty):
    k = n - 1
    for _ in range(40):
        k = n - 3 + tx / (tx + k) + ty / (ty + k)
    assert abs((n-1)-k - k/(k+tx) - k/(k+ty)) < 1e-12, "effective regularization trace identity"
    return (1 + 0.52 / k, 1 + 0.75 / k, 1 + 0.98 / k, 1 + 1 / n)


def isolated_coordinate():
    """Exercise both coefficients in (10) independently of the matrix expansion.

    At fixed n send the second penalty to infinity, keeping t1=n*tau.
    Schur projection gives its limiting bias term 1+E[U/(U+t1)^2]
    for U chi-square with sample-size degrees of freedom. Use the exact
    Laplace integral for the difference at the two sample sizes and test
    n^2 times that difference, taking n large only after this reduction.
    Leading n^2*t2^2 times P2 and Q2 are (1+tau)^-3 and (1+tau)^-2.
    """
    rules = []
    for order in (84, 104):
        nodes, weights = np.polynomial.legendre.leggauss(order)
        rules.append((40*(nodes+1), 40*weights))
    count, worst = 0, 0
    for n in (10**6, 10**9):
        for tau in (.01, 1., 4., 100.):
            k = float(n-1)
            for _ in range(10):
                k = n-2+(n*tau)/(n*tau+k)
            for c in (.52, .75, .98):
                pred = 2*(1-c)/(1+tau)**3 + (2*c-1)/(1+tau)**2
                obs = []
                for v, weights in rules:
                    # Change of variable: v=(1+tau)*n*Laplace_parameter.
                    u = v/(1+tau)
                    L = np.log1p(2*u/n)
                    ratio_log = np.log1p(1/n) - .5*L - tau*u*c/k
                    kernel = n*u*np.exp(-tau*u-(n/2+1)*L)
                    obs.append(weights@(kernel*(-np.expm1(ratio_log)))/(1+tau))
                assert abs(obs[0]/obs[1]-1) < 1e-9
                relative = abs(obs[1]/pred-1)
                assert relative < 100/n, "isolated-coordinate insertion coefficient"
                worst = max(worst, relative)
                count += 1
    print("Limiting coordinate probes and max relative error", count, f"{worst:.4g}")


def main():
    isolated_coordinate()
    checked = 0
    smallest = 1.0
    fails = []
    error = 0.0
    for n in (20, 35, 80, 150):
        for tx, ty in (
            (1.0, 1.0),
            (1e-4, 1e-2),
            (0.1, 20.0),
            (1.0, 1e3),
            (130.0, 1e6),
            (1e5, 1e5),
            (1e-5, 1e5),
        ):
            for label, ratio in zip(
                ("0.52", "0.75", "0.98", "per-observation"),
                penalties(n, tx, ty),
                strict=True,
            ):
                if label == "per-observation":
                    assert abs(n*ratio-(n+1)) < 1e-12, "average-loss penalty must be unchanged"
                data = []
                for level in (0, 1):
                    old = getrisk(n, tx, ty, level)
                    new = getrisk(n + 1, tx * ratio, ty * ratio, level)
                    assert np.all(new > 0) and np.all(old > 0)
                    data.append((old - new) / old)
                relative = np.abs((data[0] - data[1]) / data[1])
                error = max(error, float(relative.max()))
                assert relative.max() < 1e-4
                assert (np.sign(data[0]) == np.sign(data[1])).all()
                for i, value in enumerate(data[1]):
                    if n >= 80 or label != "0.98":
                        assert value > 0, "a positive comparison on the reference grid reversed"
                    if value < 0:
                        fails.append((n, tx, ty, label, i))
                        print(
                            "Increase",
                            n,
                            tx,
                            ty,
                            label,
                            "component",
                            i,
                            format(-value, ".5g"),
                        )
                    else:
                        assert value > 0
                        smallest = min(smallest, float(value))
                checked += len(data[0])
    # A separate small-n negative control, reported independently of sign checks above.
    assert (20, 1e5, 1e5, "0.98", 0) in fails, "lost the high-penalty negative control"
    print(checked - len(fails), "decreases and", len(fails), "small-sample increases")
    print("Smallest positive relative gain", format(smallest, ".5g"))
    print("Maximum relative disagreement between resolutions", format(error, ".5g"))


if __name__ == "__main__":
    main()
