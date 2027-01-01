# /// script
# requires-python = ">=3.12"
# dependencies = ["mpmath==1.4.1"]
# ///
"""Laboratory-frame power series and a separate angular target check."""

from mpmath import mp

mp.dps = 55


def rotation(t):
    c, s = mp.cos(t), mp.sin(t)
    return mp.matrix([[c, -s], [s, c]])


def step(lam, h, t, order):
    # Integrate the two physical column vectors together, without
    # diagonalizing the angular-stage generator or solving in its frame.
    # y'(u) = q*(cos(wu)*B - sin(wu)*D)*y(u), 0 <= u <= 1.
    w = t * mp.cosh(2 * h)
    q = lam * t * mp.sinh(2 * h) / 2
    coeff = [(mp.zero, mp.one)]
    for j in range(1, order):
        s, c = coeff[-1]
        coeff.append((c * w / j, -s * w / j))
    x = [mp.mpc(1)]
    y = [mp.j]
    for n in range(order):
        dx = dy = 0
        for j in range(n + 1):
            s, c = coeff[j]
            X, Y = x[n - j], y[n - j]
            dx += c * Y - s * X
            dy += c * X + s * Y
        x.append(q * dx / (n + 1))
        y.append(q * dy / (n + 1))
    X, Y = mp.fsum(x), mp.fsum(y)
    motion = mp.matrix([[X.real, X.imag], [Y.real, Y.imag]])
    radial = mp.diag([mp.exp(lam * h), mp.exp(-lam * h)])
    return rotation(t / 2) * radial**-1 * rotation(-w / 2) * motion * radial


def simulate(lam, h, order):
    n = mp.nint(1 / h**3)
    m = mp.nint(mp.log(1 / h) * 343 / (1280 * h**3))
    t = -mp.mpf(2) / 3
    t2 = -4 * mp.cosh(h / 2) ** 2 * t
    assert abs(t * mp.sinh(h) ** 2 + t2 * mp.sinh(h / 2) ** 2) < mp.mpf("1e-45")

    def half(z):
        return step(lam, z / 2, t2, order) * step(lam, z, t, order)

    W = (half(-h) * half(h)) ** int(n)
    Q = (step(lam, -h, mp.pi, order) ** -1 * step(lam, h, mp.pi, order)) ** int(m)
    for M in (W, Q * W * Q**-1):
        assert abs(mp.det(M) - 1) < mp.mpf("1e-21")
        yield mp.degrees(mp.atan2(-M[0, 1], M[1, 1]))


def main():
    for inv, small, big in [
        (10, 0.577, 5.660),
        (20, 0.287, 5.551),
        (40, 0.143, 5.517),
        (80, 0.072, 5.507),
    ]:
        h = mp.one / inv
        angles = []
        for l in (mp.mpf(3) / 7, mp.mpf(5) / 7):
            u = list(simulate(l, h, 70))
            v = list(simulate(l, h, 92))
            assert max(abs(i - j) for i, j in zip(u, v)) < mp.mpf("1e-19")
            angles.append(v)
        gaps = [float(j - i) for i, j in zip(*angles)]
        print("inverse step", inv, "angle gaps", gaps)
        assert abs(gaps[0] - small) < 0.0005 and abs(gaps[1] - big) < 0.0005
    # Check a family of disjoint angular target intervals. Positive and
    # negative integers both matter since the second target is a quarter turn.
    alpha = (mp.sqrt(5) - 1) / 2
    best = mp.one
    tests = 0
    for N in range(1, 4097):
        for n in (-N, N):
            r = alpha * n - mp.one / 4
            best = min(best, abs(r - mp.nint(r)))
        assert mp.one / 100 < N * best < 3
        tests += 1
    print(tests, "quarter-turn spacing checks passed")


if __name__ == "__main__":
    main()
