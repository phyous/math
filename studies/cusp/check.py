"""Check scattering, cut positions and nonlinear trial energies at 50 digits.

These are tests of components, not an eigensolver for an arithmetic surface.
Run with uv run --python 3.12 --with mpmath==1.3.0 check.py
"""
from mpmath import mp as m

m.dps = 50


def Lambda(s):
    return m.pi**(-s / 2) * m.gamma(s / 2) * m.zeta(s)


def base(r):
    return Lambda(2j*r) / Lambda(1 + 2j*r)


def local(s, primes, signs):
    return m.fprod(1 + e*p**s for p, e in zip(primes, signs))


def phi(r, primes, signs):
    s = m.mpc("0.5", r)
    return base(r) * local(1-s, primes, signs) / local(s, primes, signs)


def compare_matrix(primes):
    # Diagonalize via the character table and compare with matrix inversion.
    n = 2**len(primes)
    ds = [m.fprod(p for j, p in enumerate(primes) if i & (1 << j)) for i in range(n)]
    H = m.matrix([[(-1)**((i & j).bit_count()) for j in range(n)] for i in range(n)])
    assert H*H == n*m.eye(n)
    for r in [m.mpf("0.00001"), m.mpf("0.03"), m.mpf("0.31")]:
        s = m.mpc("0.5", r)
        incoming = m.matrix([[ds[i ^ j]**s for j in range(n)] for i in range(n)])
        outgoing = base(r) * incoming.apply(m.conj)
        S = outgoing * incoming**-1
        assert m.norm(S*S.H - m.eye(n)) < 1e-44
        D = H*S*H/n
        for i in range(n):
            signs = [(-1)**((i >> j) & 1) for j in range(len(primes))]
            assert abs(D[i,i] - phi(r, primes, signs)) < 1e-43
            D[i,i] = 0
        assert m.norm(D) < 1e-44


def offset(primes, signs):
    # The limit of L - pi/r at a near-zero cut root.
    return (m.log(4*m.pi) - m.euler -
            m.fsum(e*m.sqrt(p)*m.log(p)/(1+e*m.sqrt(p))
                   for p, e in zip(primes, signs)))


def cut(primes, signs):
    shift = offset(primes, signs)
    errors = []
    for length in [80, 160, 320]:
        def real(r):
            return 2*r*length - 2*m.pi - m.arg(-phi(r, primes, signs))
        r = m.findroot(real, (m.mpf("0.95")*m.pi/length, m.mpf("1.05")*m.pi/length))
        z = m.exp(1j*r*length)
        assert abs(z + phi(r, primes, signs)/z) < 1e-43
        errors.append(abs(length - m.pi/r - shift))
    assert errors[-1] < m.mpf("0.002")
    assert 3.6 < errors[-2]/errors[-1] < 4.5
    print("level", int(m.fprod(primes)), "character", signs, "cut shift", m.nstr(shift, 11),
          "error at L=320", m.nstr(errors[-1], 6))


def trial(R):
    # Two opposite cusps, shifted to height t=0. Integrate in the
    # original (unconjugated) field to check the change of measure.
    eps = (m.pi/R)**2
    ell = R + 1
    k = m.pi/ell
    def u(t):
        return m.exp(t/2) * m.sin(k*t)
    def du(t):
        return m.exp(t/2) * (m.sin(k*t)/2 + k*m.cos(k*t))
    D = 2 * m.quad(lambda t: ((m.mpf("0.25")+eps)*u(t)**2-du(t)**2)*m.exp(-t), [0, ell])
    Q = 2 * m.quad(lambda t: m.exp(-t)*u(t)**4, [0, ell])
    assert abs(D/((eps - k*k)*ell) - 1) < 1e-37
    exact = 48*m.expm1(ell)*k**4/((1+4*k**2)*(1+16*k**2))
    assert abs(Q/exact-1) < 1e-37
    gain = m.exp(R)*D**2/(2*Q)
    print("trial R", R, "scaled gain", m.nstr(gain, 12))
    return gain


if __name__ == "__main__":
    for primes in [(2,), (11,), (2,3), (2,3,5), (7,11)]:
        compare_matrix(primes)
    print("15 direct scattering matrices passed")
    for params in [((2,), (-1,)), ((11,), (-1,)), ((2,3), (-1,1)), ((2,3,5), (-1,-1,-1))]:
        cut(*params)
    vals = [trial(r) for r in (10, 40, 160, 640, 2560)]
    limit = 1/(24*m.e)
    assert all(abs(b-limit) < abs(a-limit) for a,b in zip(vals, vals[1:]))
    assert abs(vals[-1] / limit - 1) < m.mpf("0.002")
    # Control: half as much length makes the quadratic deficit negative.
    assert all((m.pi/r)**2 - (m.pi/(r/2))**2 < 0 for r in (10,40,160))
    print("short intervals fail as expected, scaled trial limit", m.nstr(limit, 14))


def front(step_count, eta):
    """Reverse from the stable direction near +1/2. Independent RK4 control.
    Return normalized linear intercept and normalized fourth integral.
    Uses binary64, separate from the high-precision scattering calculation.
    """
    import math as f
    def rhs(y):
        v, w = y
        return w, w-v/4+v*v*v
    def shift(y, k, a):
        return tuple(x+a*z for x,z in zip(y,k))
    h = -192.0/step_count
    y = (.5-eta, (f.sqrt(3)-1)*eta/2)
    mass = 0.
    for j in range(step_count):
        k1 = rhs(y)
        k2 = rhs(shift(y,k1,h/2))
        k3 = rhs(shift(y,k2,h/2))
        k4 = rhs(shift(y,k3,h))
        last = y
        y = shift(y, (a+2*b+2*c+d for a,b,c,d in zip(k1,k2,k3,k4)), h/6)
        assert 0 < y[0] < last[0] < .5 and y[1] > 0
        mass += (-h/2)*(f.exp(-j*h)*last[0]**4 + f.exp(-(j+1)*h)*y[0]**4)
    slope = f.exp(96)*(y[0]/2-y[1])
    normalized_b = f.exp(96)*y[0]/slope - 192 + 2*f.log(slope)
    return normalized_b, mass/slope**2


if __name__ == "__main__":
    controls = []
    for n in [19200, 38400, 76800]:
        for eta in [1e-5, 1e-7]:
            b, mass = front(n, eta)
            print("reverse front", n, eta, "intercept %.10f, quartic %.10f" % (b,mass))
            controls.append(b)
            assert abs(mass-2)<1e-6
    assert max(controls)-min(controls) < 2e-6
    for primes in [(2,), (11,), (2,3), (2,3,5)]:
        prefactor = (2**len(primes))*m.exp(controls[-1]-offset(primes, [-1]*len(primes)))
        print("predicted scaled gain", int(m.fprod(primes)), m.nstr(prefactor, 7))
