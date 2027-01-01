"""Rational enclosures and finite models. Python 3.10+ standard library."""
from fractions import Fraction as Q
from math import comb, factorial
from random import Random

P = Q(314159265358979323846, 10**20)
DELTA = Q(1, 10**20)


def pi_check():
    # Machin identity and alternating series at positive real arguments.
    def bound(n):
        lo = sum(Q((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(18))
        return lo, lo + Q(1, 37*n**37)
    a, b = bound(5)
    c, d = bound(239)
    assert P < 16*a-4*d < 16*b-4*c < P+DELTA


def band_enclosure(k, degree=14):
    """Enclose the largest sinc-operator eigenvalue at B*L/(2*pi)=k."""
    assert 0 < k <= 1
    # Even polynomial in t in [-1,1], with integration measure dt/2.
    # Kernel k*sinc(pi*k*(t-u)/2). Truncate cosine inside sinc.
    terms = [k*(-1)**j*(P*k/2)**(2*j)/factorial(2*j+1)
             for j in range(degree+1)]
    err = k*(DELTA*k/2+(P*k)**(2*degree+2)/factorial(2*degree+3))
    table = [[terms[j]*comb(2*j, 2*i) if j >= i else 0
              for j in range(degree+1)] for i in range(degree+1)]

    def apply(v):
        moments = [sum(x/(2*j+2*i+1) for i, x in enumerate(v))
                   for j in range(degree+1)]
        return [sum(row[j]*moments[j-i] for j in range(i, degree+1))
                for i, row in enumerate(table)]

    v = [Q(1)]
    scale = 10**17
    for _ in range(17):
        w = apply(v)
        v = [Q(round(scale*x/w[0]), scale) for x in w]
    w = apply(v)
    lower = v[0]-sum(abs(x) for x in v[1:])
    assert lower > 0
    lam = w[0]/v[0]
    eps = (sum(abs(a-lam*b) for a, b in zip(w, v))
           +err*sum(abs(x) for x in v))/lower
    assert eps < Q(1, 10**13)
    lo, hi = lam-eps, lam+eps
    assert 0 < lo < hi < k
    unit = 10**12
    a, b = (lo*unit)//1, -((-hi*unit)//1)
    print("B L/(2*pi)", str(k), "lambda x 10^12 in", (a, b))
    return lo, hi


def compare_profiles():
    # The polynomial time profile sqrt(30)*s*(1-s), 0 <= s <= 1,
    # has squared derivative norm 10. Asymmetric shifts drop all overlap.
    assert 30*(Q(1, 3)-Q(1, 2)+Q(1, 5)) == 1
    assert 30*(1-2+Q(4, 3)) == 10
    # Two windows a distance 1.5 apart in Sec. 8. Bound the improvement
    # from reversing the second amplitude by its worst cross kernel.
    # For 1.4..1.6, -sin(pi*x) >= 1-(pi/10)^2/2.
    floor = (1-((P+DELTA)/10)**2/2)/((P+DELTA)*Q(8, 5))
    gain = 4*5*Q(1, 100)*floor
    assert gain > Q(37, 1000)
    print("opposite-sign gain >", 37, "/ 1000")


def moving_mask():
    # Exact discrete model, integer signed amplitudes. A time step shifts a
    # state on signed remaining times down by one, preserving label and channel.
    rng = Random(39105)
    checks = 0
    for n in (2, 5, 11, 17):
        amp = {(y, s, j): rng.randrange(-9, 10)
               for y in range(5) for s in range(1, n+1) for j in range(3)}
        for pieces in (1, 2, 5):
            for width in (1, 2, 3, n+1):
                # v_A(t) shifted, before the common normalization.
                v = {}
                for t in range(n):
                    for c in range(pieces):
                        v[c, t] = {(y, s-t, j): a
                                   for (y, s, j), a in amp.items()
                                   if y%pieces == c and t < s <= t+width}
                for lag in range(n+2):
                    actual = sum(z*v[c, t+lag].get(i, 0)
                                 for (c, t), u in v.items() if t+lag < n
                                 for i, z in u.items())
                    expected = sum(min(s, width)*a*amp.get((y, s+lag, j), 0)
                                   for (y, s, j), a in amp.items())
                    assert actual == expected
                    checks += 1
                    if width == 1 and lag == 0:
                        assert actual == sum(a*a for a in amp.values())
    print("moving mask autocorrelations", checks)


def changing_labels():
    n = 512
    one = {(0, i): 1 for i in range(n)}
    separate = {(i, i): 1 for i in range(n)}
    for lag in range(n):
        same = sum(v*one.get((y, i+lag), 0) for (y, i), v in one.items())
        split = sum(v*separate.get((y, i+lag), 0) for (y, i), v in separate.items())
        assert same == n-lag and split == n*(lag == 0)
    # A unitary DFT across time places mass 1 in the zero mode for the
    # constant single-label vector and only 1/n when all labels differ.
    for a, expected in ((one, Q(1)), (separate, Q(1, n))):
        by_label = {}
        for (y, _), v in a.items():
            by_label[y] = by_label.get(y, 0)+v
        assert Q(sum(x*x for x in by_label.values()), n*n) == expected
    print("zero mode masses with common time marginal", 1, "and 1/"+str(n))


if __name__ == "__main__":
    pi_check()
    compare_profiles()
    moving_mask()
    changing_labels()
    bounds = [band_enclosure(k) for k in (Q(1, 10), Q(1, 4), Q(1, 2), Q(3, 4), Q(1))]
    assert all(a[1] < b[0] for a, b in zip(bounds, bounds[1:]))
