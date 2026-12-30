"""Exact tests of the overlap argument using the original radial ODE.

Standard library only.  Run with python3 check.py (assertions enabled).
No saved series, MST formulas or angular and radial solvers are imported.
"""
from fractions import Fraction as Q
from math import factorial, prod


def rising(x, k):
    return prod((x + j for j in range(k)), start=Q(1))


def scaled_radial(L, w, a, nmax, pmax, free=0):
    """Return local growing coefficients, exponent corrections and obstructions.

    M=1, w=i*m, z=i*omega*r, y=1/r.  The substitution for w is polynomial.
    Leave the separation constant above quadratic order zero in this test.
    """
    L, w, a = Q(L), Q(w), Q(a)
    N = 2*L+1
    def offdiag(d):
        return (d*d+w*w)*(d*d-4)/(d*d*(4*d*d-1))

    lam2 = (1+4*w*w/(L*(L+1))**2
            -(1+8/(L+1))*offdiag(L+1)-(1-8/L)*offdiag(L))
    D = {(0,0): Q(1), (1,0): Q(-2), (2,0): a*a}
    K = {(0,1): Q(1), (2,1): a*a, (1,0): -w*a}
    lam = {(0,0): L*(L+1)-2, (1,1): 2*w*a*(1+4/(L*(L+1))),
           (2,2): -lam2*a*a}
    # E = r*d/dr. Original radial operator multiplied by Delta/r^2.
    # D^2 E(E-1) - 2(1-y)D E - K^2 + 4(1-y)K - 8zD - lambda D.
    # K here denotes i*K_phys/r.
    base = {(0,0): Q(1), (1,0): Q(-1)}
    op = {}

    def term(f, g, scale, index):
        for (p,n), v in f.items():
            for (r,s), u in g.items():
                row = op.setdefault((p+r,n+s), [Q(0)]*3)
                row[index] += scale*u*v

    term(D,D,1,2)
    term(D,D,-1,1)
    term(base,D,-2,1)
    term(K,K,-1,0)
    term(base,K,4,0)
    term({(0,1):Q(1)},D,-8,0)
    term(lam,D,-1,0)

    A = {(0,0): Q(1)}
    nu = {}
    obstructions = {}
    for p in range(pmax+1):
        for n in range(nmax+1):
            if p==n==0:
                continue
            forcing = Q(0)
            for (r,s),(c,b,h) in op.items():
                i, j = p-r, n-s
                if min(i,j) < 0:
                    continue
                E = L+2+j-i
                forcing += (c+b*E+h*E**2)*A.get((i,j),0)
                for k,v in nu.items():
                    if k>min(i,j):
                        continue
                    forcing += v*(b+2*h*E)*A.get((i-k,j-k),0)
                    for l,u in nu.items():
                        if k+l<=min(i,j):
                            forcing += v*u*h*A.get((i-k-l,j-k-l),0)
            d = n-p
            if d==0:
                nu[p] = -forcing/N
                A[p,n] = Q(0)
            elif d==-N:
                obstructions[p,n] = forcing
                # Stop before propagating log terms into any higher row.
                A[p,n] = Q(free)
                if forcing:
                    return A, nu, obstructions
            else:
                A[p,n] = -forcing/(d*(d+N))
    return A, nu, obstructions


def check():
    # The fixed-X limit.  This includes d=2*ell+1 and all higher indices.
    for ell in (2,3,4,5):
        for L in (Q(ell), Q(ell)+Q(1,7)):
            A, nu, _ = scaled_radial(L, 2, Q(3,5), 22, 2)
            assert nu[1]==0
            for n in range(23):
                exact = sum((-1)**(n-i)*2**i*rising(L+3,i)/
                            (factorial(n-i)*factorial(i)*rising(2*L+2,i))
                            for i in range(n+1))
                assert A[0,n] == exact
        # At quadratic frequency order the degree is <=2 separately in a,w.
        for a in (0, Q(3,5), Q(-4,5)):
            for w in (-2,0,1):
                A, nu, _ = scaled_radial(ell, w, a, 2, 2)
                assert nu[1] == 0
                assert nu[2] == scaled_radial(ell,0,0,2,2)[1][2]
                if ell==2:
                    assert nu[2] == Q(214,105)
    print('fixed-X Kummer coefficients through 22 and spin cancellation at order 2 PASS')

    # At d=-5 the free static coefficient has no effect on the frequency-linear
    # log. The Euler derivative of the indicial polynomial at d=-5 is -5.
    # This tests the spin-dependent horizon term without using gamma functions.
    for a in [Q(i,7) for i in (-5,-3,-1,1,3,5)]:
        for w in (-3,-2,-1,0,1,2):
            for free in (0,11):
                _, _, obs = scaled_radial(2, w, a, 1, 6, free)
                h2 = 1-a*a
                assert obs[5,0] == 0
                assert obs[6,1]/5 == Q(8,15)*w*a*(h2-w*w*a*a)*(4*h2-w*w*a*a)
    print('quadrupole static resonance and omega*r^-5*log(r) coefficient PASS')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable Python assertions')
    check()
