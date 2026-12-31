"""Sharp crossing-depth tests with first moments and independently supplied pressures."""
from fractions import Fraction as F
from itertools import combinations
from math import cos, fsum, hypot, sin, sqrt
from random import Random


def dot(a, b):
    return fsum(x*y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def mul(k, a):
    return tuple(k*x for x in a)


def overlap(a, f, b, g):
    """The geometric formula in the paper. Flux inputs are absolute vectors."""
    d = hypot(*sub(f, g))
    if d <= abs(a-b):
        return min(a, b), "contained"
    A, B = (a*a-dot(f, f))/2, (b*b-dot(g, g))/2
    if A <= 1e-15 or B <= 1e-15:
        if A <= 1e-15:
            return B / (b-dot(g, f)/a), "beam"
        return A / (a-dot(f, g)/b), "beam"
    h0 = (a+b-d)/2
    v0 = sub(f, mul((a-h0)/d, sub(f, g)))
    if hypot(*v0) <= h0:
        return h0, "tangent"
    U, V = mul(1/A, f), mul(1/B, g)
    N = hypot(*sub(U, V))
    s = (a/A-b/B)/N
    n = mul(1/N, sub(U, V))
    axis = dot(U, n)
    perp = hypot(*sub(U, mul(axis, n)))
    v = s*axis + sqrt(max(0, 1-s*s))*perp
    return 1 / (a/A - v), "boundary"


def intersect(disks):
    """Independent plane test. Try all centers and all circle intersections."""
    def inside(pt):
        return all(hypot(*sub(pt, c)) <= r + 1.0e-12 for c, r in disks)
    if any(inside(pt) for pt, _ in disks):
        return True
    for (c, r), (d, s) in combinations(disks, 2):
        dx, dy = sub(d, c)
        h = hypot(dx, dy)
        if h == 0 or h > r+s or h < abs(r-s):
            continue
        t = (r*r-s*s+h*h)/(2*h*h)
        u = sqrt(max(0, (r/h)**2-t*t))
        for v in (-u, u):
            p = c[0]+t*dx+v*dy, c[1]+t*dy-v*dx
            if inside(p):
                return True
    return False


def bisect(a, f, b, g):
    lo, hi = 0, min(a, b)
    for _ in range(50):
        h = (lo+hi)/2
        if intersect([((0, 0), h), (f, a-h), (g, b-h)]):
            lo = h
        else:
            hi = h
    return (lo+hi)/2


def check_flux():
    rng = Random(420191)
    gap = 0
    seen = {}
    for _ in range(420):
        a = rng.uniform(.5, 1.8)
        b = rng.uniform(.5, 1.8)
        t = rng.uniform(0, 3.1415926)
        f = (a*rng.uniform(.02, .999), 0.)
        g = mul(b*rng.uniform(.02, .999), (cos(t), sin(t)))
        h, kind = overlap(a, f, b, g)
        seen[kind] = seen.get(kind, 0)+1
        # A pair of vectors can always be put into this plane by rotation.
        gap = max(gap, abs(h-bisect(a, f, b, g)))
    assert gap < 1e-8 and min(seen.values()) > 10 and len(seen) == 3
    print("Three-disk checks", seen, "maximum gap", gap)
    assert overlap(1, (1, 0), 1, (1, 0))[0] == 1
    assert overlap(1, (1, 0), 1, (0, 1))[0] == 0
    assert overlap(1, (1, 0), 1, (0, 0))[0] == .5

    for s, t in [(.96, .24), (.999, .04), (.50, .24)]:
        f, g = (s, t), (s, -t)
        h, kind = overlap(1, f, 1, g)
        assert abs(h-bisect(1, f, 1, g)) < 1e-8
        side = t if s+t <= 1 else (1-s)/2 + t*t/(2*(1-s))
        assert abs(1-h-side) < 1e-9
        print(f"Shared flux {s}, opposite flux {t}, minimum unmatched {side:.8f}, {kind}")

    # Synthetic point within the reported merger feature ranges. Mass a
    # labels the more abundant species here. Angle cosine 24/25.
    a, b = 1.8, 1.
    f, g = (a*.98, 0), (.97*24/25, .97*7/25)
    h, _ = overlap(a, f, b, g)
    assert abs(h-bisect(a, f, b, g)) < 1e-8
    print("Unequal example h, minor unmatched and signed-only lower bound",
          h, b-h, (hypot(*sub(f, g))-(a-b))/2)


def capmoments():
    # Uniform caps n dot axis >= c. Two pairs lie in perpendicular planes.
    c, s, delta = F(999, 1000), F(4, 5), F(1, 20)
    m = s*(1+c)/2
    B = c*(1+c)/2
    background = (1-B)/3
    z = B*s*s + background
    v = background + B*delta*(1-s*s)
    u = background + B*(1-delta)*(1-s*s)
    assert z+u+v == 1 and u > v and z > m*m
    # The four caps are disjoint, as each pair of axes has dot at most s^2.
    assert s*s < 2*c*c-1
    return m, z, u, v


def pressure():
    m, z, u, v = capmoments()
    lo, hi = 2*v/(1-z), z+2*v
    assert m*m > hi*z and 0 < lo < hi < 1

    def allowed(h):
        y = h-2*v
        A, B = h*y, (1-h)*(z-y)
        assert A >= 0 and B >= 0
        x = m*m-A-B
        return x <= 0 or x*x <= 4*A*B

    assert allowed(lo) and not allowed(hi)
    for _ in range(50):
        h = (lo+hi)/2
        if allowed(h):
            lo = h
        else:
            hi = h
    assert F(".12237972") < lo < hi < F(".12237973")
    print("Pressure overlap bracket", float(lo), float(hi))
    print("Minimum crossing depth index", float((1-hi)/2))

    # Independently realize the limiting solution by assigning point mass
    # to beams at two axial coordinates. For each collection four azimuths
    # suffice. Verify both pressure matrices and both fluxes from the atoms.
    h = float((lo+hi)/2)
    x1 = sqrt((h-2*float(v))/h)
    x2 = sqrt((float(z)-h+2*float(v))/(1-h))
    assert 0 < x2 < x1 < 1
    for swap in [False, True]:
        entries = []
        for axis in [1, 2]:
            for sign in (-1, 1):
                n = [x1, 0., 0.]
                n[axis] = sign*sqrt(1-x1*x1)
                entries.append((h/4, n))
        for sign in (-1, 1):
            n = [x2, 0., 0.]
            n[2 if swap else 1] = sign*sqrt(1-x2*x2)
            entries.append(((1-h)/2, n))
        diag = [z, v, u] if swap else [z, u, v]
        for i in range(3):
            flux = fsum(w*n[i] for w, n in entries)
            assert abs(flux-(float(m) if i == 0 else 0)) < 1e-12
            for j in range(3):
                q = fsum(w*n[i]*n[j] for w, n in entries)
                assert abs(q-(float(diag[i]) if i == j else 0)) < 1e-12
    print("Pressure extremizer verified by explicit directional sums")


if __name__ == "__main__":
    check_flux()
    pressure()
