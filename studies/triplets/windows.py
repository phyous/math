"""Additional four finite interpolation windows for Theorem 1."""
from check import F, BETA, TARGET, expo, seed, spin_trials, thermal_caps, up


def main():
    spin_trials()
    p, q = seed(thermal_caps())
    n, b = 70, 3 * BETA

    def update(a, z):
        u = 1 - (1 - a) ** 2 * (1 - z)
        assert 0 < u < 1
        return up(u**2 / (2 * (1 - u) ** 2), 10**90)

    for limit in (".000436", "1.24e-7", "1.25e-14", "1.51e-28"):
        p = update(p, q)
        h = 2 * q + 3 * p
        assert h < F(limit) < F(1, 2), "window defect"
        z = F(limit)
        assert z * expo(b * TARGET / 16)[1] ** 16 < 2 * (1 - z) ** 2, "window comparison"
        print(2 * n, 4 * n, float(h))
        q = update(q, p)
        n *= 2
        b *= 2
    assert n == 1120 and b == 504


if __name__ == "__main__":
    main()
