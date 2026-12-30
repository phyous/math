"""A rational uniform error certificate and independent trigonometric checks."""
from fractions import Fraction as F
from math import asin, comb, fsum, sqrt

# Piecewise constant change in opacity and endpoints of the seven sub-bands.
W = [F(s) for s in (
    "0.1164815734535922", "-0.532286040558444", "1",
    "-0.9869143048611579", "0.5384731442687682",
    "-0.1535790509035807", "0.01782467842704035",
)]
Y = [F(i, 100) for i in range(39, 54, 2)]


def exact_certificate():
    for i, w in enumerate(W):
        assert 0 <= i % 2 + w <= 1
    distance = sum(map(abs, W)) / 7
    assert F(".4779") < distance < F(".4780")
    # v = 1 - 2 x^2, delta = v - 2 y^2. Square root expanded about 1/2.
    beta_min = 1 - F(3, 4)**2 - Y[-1]**2
    assert 2 * beta_min - 1 > -F(7, 10)
    assert 1 - 2 * Y[0]**2 < F(7, 10)
    assert beta_min > F(39, 100)**2
    # I(mu)=.4+.8mu-.2mu^2 increases throughout the visible disk.
    lower = (F(".4") + F(".8")*F(".39") - F(".2")*F(".39")**2) * F(".06")
    assert lower > F(".04")
    degree = 95
    rt = F(7071067811865475244, 10**19)
    assert rt**2 < F(1, 2) < (rt + F(1, 10**19))**2
    h = [rt * F(4, 5)]
    for j in range(1, degree+1):
        h.append(h[-1] * F(3-2*j, 2*j))
    # I = 3/10 - delta/10 + 4 sqrt((1+delta)/2)/5
    h[0] += F(3, 10)
    h[1] -= F(1, 10)
    tail = F(14, 100) * F(4, 5) * (F(7, 10)**(degree+1) + F(1, 10**19)) / F(3, 10)

    def moment(j):
        p = 2*j+1
        return (-2)**j * sum(w*(b**p-a**p) for w, a, b in zip(W, Y, Y[1:])) / p

    m = list(map(moment, range(degree+1)))
    # Power coefficients of v after exact integration term by term.
    p = [sum(h[k]*comb(k, j)*m[k-j] for k in range(j, degree+1))
         for j in range(degree+1)]
    # Substitute v=1-9u/8. Divide power coefficients by binomial(degree, j).
    q = [(-F(9, 8))**j * sum(p[k]*comb(k, j) for k in range(j, degree+1))
         / comb(degree, j) for j in range(degree+1)]
    # Convert each monomial into the nonnegative Bernstein basis on [0,1].
    b = [sum(q[j] * comb(i, j) for j in range(i+1)) for i in range(degree+1)]
    upper = max(map(abs, b)) + tail
    assert upper < F("2.18e-12")
    assert upper / lower < F("5.4e-11")
    print(f"Mean absolute opacity difference {float(distance):.9f}")
    print(f"Upper bound {float(upper):.6g}, including tail {float(tail):.4g}")
    return list(map(float, b))


def integral(x, y):
    # Independent antiderivative for the same brightness, with a circular arc.
    s = 1-x*x
    return (.4-.2*s)*y + .2*y**3/3 + .4*(y*sqrt(s-y*y) + s*asin(y/sqrt(s)))


def flux(x, intervals):
    return [integral(x, v)-integral(x, u) for u, v in zip(intervals, intervals[1:])]


def trigonometric_check(bernstein):
    n = len(bernstein)-1
    diff = []
    for j in range(1501):
        x = j / 2000
        u = (x/.75)**2
        signal = fsum(w*a for w, a in zip(map(float, W), flux(x, list(map(float, Y)))))
        estimated = fsum(v*comb(n, i)*u**i*(1-u)**(n-i) for i, v in enumerate(bernstein))
        assert abs(estimated-signal) < 1.0e-15
        diff.append(abs(signal))
    assert 2.15e-12 < max(diff) < 2.18e-12
    print(f"Maximum on 1501 direct integrals {max(diff):.6g}")

    # A different limb law increases the discrepancy but it stays small.
    def other(x, y):
        s = 1-x*x
        return .4*y + .3*(y*sqrt(s-y*y)+s*asin(y/sqrt(s)))
    u, v = list(map(float, Y[:-1])), list(map(float, Y[1:]))
    perturbed = fsum(float(w)*(other(.75, b)-other(.75, a)) for w, a, b in zip(W, u, v))
    assert 8e-11 < abs(perturbed) < 9e-11
    print(f"Different brightness law at x=.75 gives {perturbed:.5g}")


def lower_bound_example():
    # Change three adjacent bands without changing the first two profiles.
    edges = [.37, .43, .49, .55]
    f = flux(.15, edges)
    g = flux(.72, edges)
    q = [f[(i+1)%3]*g[(i+2)%3] - f[(i+2)%3]*g[(i+1)%3] for i in range(3)]
    q = [v / -q[1] for v in q]
    assert 0 < q[0] < 1 and 0 < q[2] < 1 and q[1] == -1
    for x in (.15, .72):
        assert abs(fsum(a*b for a, b in zip(q, flux(x, edges)))) < 1e-14
    residual = fsum(a*b for a, b in zip(q, flux(.50, edges)))
    assert abs(residual) > 1e-6
    print(f"Two-profile null tested at x=.50 gives {residual:.5g}")


if __name__ == "__main__":
    trigonometric_check(exact_certificate())
    lower_bound_example()
