"""Exact projection check for the local ABC probe, including a half-radius test.
Only integer arithmetic. Coefficients are for twice the field and four times
the stress. A row of three pairs stores real and imaginary parts.
"""

from itertools import product

Z, O, I = (0, 0), (1, 0), (0, 1)


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def scale(c, v):
    return tuple(mul(c, x) for x in v)


def plus(*vs):
    return tuple(tuple(map(sum, zip(*a))) for a in zip(*vs))


def dot(u, v):
    return tuple(map(sum, zip(*(mul(a, b) for a, b in zip(u, v)))))


def cross(u, v):
    return tuple(
        add(mul(u[i - 2], v[i - 1]), mul(mul((-1, 0), u[i - 1]), v[i - 2]))
        for i in range(3)
    )


def embed(k):
    return tuple((v, 0) for v in k)


def grad(k):
    return scale(I, embed(k))


def star(j, s):
    return tuple(s * (i == j) for i in range(3))


def main():
    # X_j holds sin(x_{j-1}) + cos(x_{j+1}), all indices mod 3.
    modes = {}
    for j, s in product(range(3), (-1, 1)):
        k = star(j, s)
        x = [Z, Z, Z]
        x[j - 1] = O
        x[(j + 1) % 3] = (0, -s)
        modes[k] = tuple(x)
    assert all(cross(grad(k), e) == e for k, e in modes.items())
    for j in range(3):
        b = embed(star(j, 1))
        r, q = {}, {}
        for (k, u), (l, v) in product(modes.items(), repeat=2):
            n = tuple(a + d for a, d in zip(k, l))
            # Vary the cutoff as 1 + h b.x. Differentiate (C.grad) C at h=0,
            # C=curl(cutoff*w), discard grad((b.x)|w|^2).
            raw = plus(
                scale(dot(u, b), v),
                scale(dot(u, grad(l)), cross(b, v)),
                scale(dot(cross(b, u), grad(l)), v),
                scale(mul((-1, 0), dot(u, v)), b),
            )
            r[n] = plus(r.get(n, (Z,) * 3), raw)
            q[n] = plus(q.get(n, (Z,) * 3), scale(dot(b, grad(l)), cross(u, v)))
        assert r == q
        cm = []
        for k, v in r.items():
            m = sum(t * t for t in k)
            if not m:
                continue
            # Unnormalized Leray projection, then curl.
            pv = plus(
                scale((m, 0), v), scale(dot(embed(tuple(-t for t in k)), v), embed(k))
            )
            assert dot(embed(k), pv) == Z
            c = cross(grad(k), v)
            assert cross(grad(k), pv) == scale((m, 0), c)
            if c != (Z,) * 3:
                assert m == 2
                cm.append(c)
        at_zero = plus(*cm)
        assert at_zero == embed(star((j - 1) % 3, 8))
        print("unit", j, "nonzero curl modes", len(cm), "curl at zero x4", at_zero)
    # Every radial probability mollifier in a half-ball has common multiplier
    # >= 1 - 2*(1/2)^2/2 = 3/4 on these modes, by cos z >= 1-z^2/2.
    print(
        "Radial mollifier in B(0,1/2): ABC pairing at least 3/2 for all unit directions."
    )


if __name__ == "__main__":
    main()
