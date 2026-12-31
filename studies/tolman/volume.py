# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1", "numpy==2.6.0", "iapws==1.5.5"]
# ///
"""Independent finite-radius route using integrals of specific volume."""

from iapws import IAPWS97
from iapws.iapws97 import _Region1, _Region2
from scipy.integrate import quad
from scipy.optimize import brentq


def test():
    temp = 300
    liquid = IAPWS97(T=temp, x=0)
    vapor = IAPWS97(T=temp, x=1)
    ps = liquid.P
    r = vapor.rho / liquid.rho
    k = liquid.xkappa
    # Five-point stencil for the derivative of the liquid compressibility.
    dp = 0.0008

    def compress(n):
        return _Region1(temp, ps + n * dp)["kt"]

    derivative = (compress(-2) - 8 * compress(-1) + 8 * compress(1) - compress(2)) / (
        12 * dp
    )
    A = 1 + derivative / k**2
    assert abs(A + 4.421296) < 0.000001
    print(f"five-point A is {A:.9f}")

    def integral(f, z):
        return (
            z
            * quad(
                lambda x: f(temp, ps + x * z)["v"], 0, 1, epsabs=1e-14, epsrel=1e-12
            )[0]
        )

    for delta, expected in (
        (-0.90, [-0.05461, -0.05543, -0.05565]),
        (-0.55, [0.05306, 0.05376, 0.05395]),
    ):
        for radius, reported in zip((19.5, 47.25, 75), expected, strict=True):
            jump = 2000 * liquid.sigma / radius * (1 - 0.2 * delta / radius)
            supersat = brentq(
                lambda z, jump=jump: integral(_Region2, z) - integral(_Region1, jump + z),
                0,
                ps / 2,
                xtol=1.0e-18,
            )
            q = k * supersat
            h = 2000 * liquid.sigma * k / radius
            d = delta / (1e4 * liquid.sigma * k)
            ratio = (A - 2 * d - 2 * A * q * d) / (
                (-2 * (1 - r) * q / r + A * q * q + 2 * h * (1 + A * q)) / h**2
            )
            print(f"{delta:+.2f} angstrom, {radius:.2f} nm, ratio {ratio:+.8f}")
            assert round(ratio, 5) == reported


if __name__ == "__main__":
    test()
