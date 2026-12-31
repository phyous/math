"""High-precision real matrix arithmetic. Python 3.11 or newer, no packages."""
from decimal import Decimal as D, getcontext
getcontext().prec = 108
I = (D(1), D(0), D(0), D(1))
Z = (D(1), D(0), D(0), -D(1))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def times(c, a):
    return tuple(c * x for x in a)


def mul(a, b):
    x, y, z, w = a
    r, s, t, u = b
    return (x*r+y*t, x*s+y*u, z*r+w*t, z*s+w*u)


def tr(a):
    return a[0] + a[3]


def det(a):
    return a[0]*a[3] - a[1]*a[2]


def inv(a):
    return times(1/det(a), (a[3], -a[1], -a[2], a[0]))


def norm(a):
    return max(map(abs, a))


def logm(a):
    assert a[1] == a[2] and det(a) > 0 and tr(a) > 0
    k = 0
    while norm(add(a, times(-1, I))) > D('.18'):
        d = det(a).sqrt()
        a = times(1/(tr(a)+2*d).sqrt(), add(a, times(d, I)))
        k += 1
    y = mul(add(a, times(-1, I)), inv(add(a, I)))
    y2 = mul(y, y)
    p = total = y
    for j in range(3, 301, 2):
        p = mul(p, y2)
        total = add(total, times(D(1)/j, p))
        if norm(p) < D('1e-104'):
            return times(2**(k+1), total)
    raise ArithmeticError('logarithm series')


def expm(a):
    k = 0
    while norm(a) > D('.2'):
        a = times(D('.5'), a)
        k += 1
    total = term = I
    for j in range(1, 130):
        term = times(D(1)/j, mul(term, a))
        total = add(total, term)
        if norm(term) < D('1e-104'):
            for _ in range(k):
                total = mul(total, total)
            return total
    raise ArithmeticError('exponential series')


def cu(a, b, alpha=None):
    # None selects Q, the negative of the order-zero expression.
    h = add(logm(a), times(-1, logm(b)))
    t = -D(1) if alpha is None else D(alpha)-1
    k = tr(mul(a, expm(times(t, h)))).ln()
    return k if alpha is None else k/t


def phase(a, k):
    p = (1-k)/2
    return add(times(1-p, a), times(p, mul(Z, mul(a, Z))))


def amplitude(a):
    b = D('.5').sqrt()
    v = (D(1), D(0), D(0), b)
    return add(mul(v, mul(a, v)), times(a[3]/2, (1, 0, 0, 0)))


def prepare(a):
    # Measure the computational basis, then prepare 0 or +.
    return (a[0]+a[3]/2, a[3]/2, a[3]/2, a[3]/2)


def pair(e, u):
    x = u*(1-u*u).sqrt()
    return ((1-e, D(0), D(0), e),
            add(times(e, I), times(1-2*e, (1-u*u, x, x, u*u))))


def test():
    q = D('1.2')
    k = -D('.4')
    print('floor       Q in       Q out       D1.2 in    D1.2 out')
    for j in (3, 4, 5, 6, 7, 8, 9, 10, 12):
        a, b = pair(D(10)**(-j), D(1)/8)
        m = phase(b, k)
        vals = cu(a, b), cu(a, m), cu(b, a, q), cu(m, a, q)
        print(f'1e-{j:<2d}     ' + ' '.join(f'{v:10.6f}' for v in vals))
        assert (vals[1] > vals[0]) == (j >= 5)
        assert (vals[3] > vals[2]) == (j >= 7)
    a, b = pair(D('0.001'), D(1)/3)
    before = cu(a, b)
    after = cu(a, phase(b, -D(24)/25))
    assert D('1.22442511252') < before < D('1.22442511253')
    assert D('1.28808190371') < after < D('1.28808190372')
    assert abs(after-cu(a, phase(b, D(24)/25))) < D('1e-80')
    print('moderate floor', f'{before:.11f}', f'{after:.11f}')
    e = D(1)/(2**48+1)
    a, b = pair(e, D(1)/8)
    m = phase(b, k)
    assert det(m) > D('.01') and abs(m[1]) > D(1)/24
    assert norm(add(expm(logm(b)), times(-1, b))) < D('1e-80')
    v = cu(a, b), cu(a, m), cu(b, a, q), cu(m, a, q)
    print('finite certificate', *(f'{x:.9f}' for x in v))
    assert max(v[0], v[2]) < D(64).ln() < min(v[1], v[3])
    for sign in (1, -1):
        assert abs(cu(a, phase(b, D(sign)))-v[0]) < D('1e-78')
    assert abs(cu(a, phase(b, D(0)))) < D('1e-76')
    # The two exceptional vanishing orders in the channel classification.
    for j in (8, 32, 64):
        u = D(1)/j
        p, r = pair(D(0), u)
        assert abs(det(amplitude(r))-u**4/4) < D('1e-100')
        assert prepare(r)[1] == u**2/2
    # Test channel classes with a shrinking angle, including a measurement.
    for name, channel in [('amplitude', amplitude), ('preparation', prepare),
                          ('partial phase', lambda x: phase(x, k)),
                          ('complete phase', lambda x: phase(x, D(0)))]:
        a, b = pair(D('1e-53'), D(1)/122)
        x, y = channel(a), channel(b)
        assert det(x) > 0 and det(y) > 0
        assert cu(y, x, q)-cu(b, a, q) > 30
        if name != 'complete phase':
            assert cu(x, y)-cu(a, b) > 80
        else:
            assert abs(cu(x, y)) < D('1e-40')
    _, r = pair(D('1e-30'), D('.5'))
    s = (D('.7'), D(0), D(0), D('.3'))
    assert cu(r, s, '.5') < -40
    assert cu(phase(r, k), phase(s, k), '.5') > -1
    print('matrix logarithm, exponential, boundary and channel checks passed')


if __name__ == '__main__':
    test()
