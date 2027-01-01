# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Finite checks for the two exit constructions, with exact and numerical parts."""
import os
for key in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt
from random import Random
import numpy as np


def forest(x, edges):
    # Compare squared scores exactly, including equality at the threshold.
    n, count = len(x), len(edges)
    w = [(8*count)**j for j in range(count)]
    d = [abs(x[i]-x[j]) for i,j in edges]
    score = [F(t*t,r) for t,r in zip(w,d)]
    z = max(score)
    keep = [j for j,t in enumerate(score) if (4*count)**2*t >= z]
    best = score.index(z)
    c = list(range(n))
    for j in keep:
        if j==best:
            continue
        a,b = (c[i] for i in edges[j])
        assert a!=b
        c = [a if p==b else p for p in c]
    a,b = (c[i] for i in edges[best])
    assert a!=b
    # Worst possible opposition at all omitted crossing edges.
    cross = [j for j,(i,k) in enumerate(edges) if j!=best and
             ((c[i]==a) != (c[k]==a))]
    assert all(j not in keep for j in cross)
    assert 16*len(cross)*sum(score[j] for j in cross) <= z
    return len(keep)


def graphs():
    rng = Random(3418)
    tests = ties = 0
    for n in range(3,13):
        star = [(0,j) for j in range(1,n)]
        edges = list(combinations(range(1,n),2))+star
        m = len(edges)
        x = [0]+[(8*m)**(2*(m-n+j)) for j in range(1,n)]
        assert forest(x,edges)==n-1
        for _ in range(25):
            rng.shuffle(edges)
            r = rng.choice(range(1,n))
            # Choose close metric clusters spanning many scales.
            p = [0]+[j+(8*m)**(2*rng.randint(0,m+r)) for j in range(1,n)]
            ties += forest(p,edges) > 1
            tests += 1
    print("exact tied stars 10, shuffled metrics",tests,"multi-edge",ties)


def ordinary():
    rng = np.random.default_rng(790)
    least = np.inf
    checks = 0
    for n,d in product((4,5,6,10),(2,3)):
        for level in range(3,12):
            x = rng.normal(size=(n,d))
            m = rng.uniform(.5,2.,size=n)
            # A close cluster with deliberately more than one short pair.
            x[0] = [0.]*d
            x[1:3] *= 10.**(-level)
            x -= np.average(x,axis=0,weights=m)
            pairs = list(combinations(range(n),2))
            dist = np.array([np.linalg.norm(x[i]-x[j]) for i,j in pairs])
            rho = min(dist)
            delta = 10*rho
            grad = np.zeros_like(x)
            for (i,j),u in zip(pairs,dist):
                if u<=delta:
                    g = (x[i]-x[j])/u**1.5
                    grad[i] += g
                    grad[j] -= g
            v = x-x[pairs[np.argmin(dist)][0]]
            v *= (rho/np.maximum(rho,np.linalg.norm(v,axis=1)))[:,None]
            assert np.sum(grad*v) > .999*sqrt(rho)
            q,p = x*np.sqrt(m[:,None]),grad/np.sqrt(m[:,None])
            pt = p-np.sum(p*q)/np.sum(q*q)*q
            least = min(least,np.linalg.norm(pt)*sqrt(rho))
            checks += 1
    # Negative control. At an equal-mass equilateral total contraction,
    # this derivative is purely radial. The distant-shell condition matters.
    q = np.array([[1.,0.],[-.5,sqrt(.75)],[-.5,-sqrt(.75)]])*1.e-8
    g = np.zeros_like(q)
    for i,j in combinations(range(3),2):
        h = (q[i]-q[j])/np.linalg.norm(q[i]-q[j])**1.5
        g[i] += h
        g[j] -= h
    assert np.linalg.norm(g-np.sum(g*q)/np.sum(q*q)*q)<1.e-10
    assert least > .1
    print("ordinary gradients",checks,f"minimum scaled tangent norm {least:.7g}")


def root_matrix(z):
    if len(z)==2:
        a,b = z
        return 2*np.array([[a,-b],[b,a]])
    a,b,c,d = z
    return 2*np.array([[c,d,a,b],[-d,c,b,-a],[a,b,-c,-d]])


def roots():
    rng = np.random.default_rng(972)
    cases = 0
    for dim in (2,3):
        for level in range(1,9):
            for _ in range(12):
                z = rng.normal(size=2*(dim-1))
                z *= 10.**(-level/2)/np.linalg.norm(z)
                J = root_matrix(z)
                a = z@z
                assert np.max(abs(J@J.T-4*a*np.eye(dim))) < 2.e-14*a
                mu = rng.uniform(.5,3.)
                x = sqrt(mu)*(J@z)/2
                h = np.sqrt(1.-x@x)
                eta = rng.normal(size=dim)
                eta /= np.linalg.norm(eta)
                theta = np.r_[x,h*eta]
                p = rng.normal(size=2*dim)
                p -= (p@theta)*theta
                px = p[:dim]-x*(eta@p[dim:])/h
                c = h*(p[dim:]-eta*(eta@p[dim:]))
                b = np.sqrt(mu)*(J.T@px)
                formula = b@b/(4*mu*a)-(z@b)**2/4+c@c/(h*h)
                assert abs(formula-p@p) < 5.e-13*(1+p@p)
                # Dilation coordinate at exactly zero. Nonzero covector is
                # fixed in size by the binary coefficient, not by U(theta).
                rr = rng.uniform(1.,15.)
                kap = rng.uniform(.1,4.)  # potential weight in mass coordinates
                moment = rng.normal(size=len(z))
                moment *= sqrt(8*kap)/np.linalg.norm(moment)
                b0 = mu**.25*sqrt(rr)*moment
                pair_weight = kap/sqrt(mu)
                assert abs(b0@b0-8*mu*pair_weight*rr) < 3.e-12
                cases += 1
    # A triangle shows why using equal linear coefficients can be dangerous.
    # Three equal lengths and oriented edge derivatives give complete
    # cancellation of the tangential and ambient first variations.
    tri = [0j,1+0j,.5+.5j*sqrt(3.)]
    grad = np.zeros((3,2))
    for i,j in ((0,1),(1,2),(2,0)):
        z = (tri[i]-tri[j])**.5
        J = root_matrix((z.real,z.imag))
        b = J.T@np.array([.5,0.])
        assert abs(b@b-1) < 1e-13
        g = np.linalg.solve(J.T,b)
        grad[i] += g
        grad[j] -= g
    assert np.max(abs(grad)) < 1e-14
    print("lifted metrics and zero-root formulas",cases,"equal-weight obstruction yes")


def transfer(Y, a0, s0, L):
    # Two masses 2,2 in the plane. The mass-orthogonal pair coordinate is
    # the physical difference and the orthogonal complement is the free
    # center coordinate. Use bilinear dot products for complex derivatives.
    x,y,p,b = np.split(Y,4)
    d = np.sqrt(x@x)
    z0 = np.zeros(2,dtype=Y.dtype)
    z0[0] = np.sqrt((d+x[0])/2)
    z0[1] = x[1]/(2*z0[0])
    zeta0 = root_matrix(z0).T@p
    E = (p@p+b@b)/2-4/d
    w = np.sqrt((b@b/2-E)/2)
    z1 = zeta0/(4*w)
    s = s0
    for j in range(7):
        cs,sn = np.cos(w*s),np.sin(w*s)
        z = cs*z0+sn*z1
        zeta = 4*w*(-sn*z0+cs*z1)
        t = s*(z0@z0+z1@z1)/2
        t += cs*sn*(z0@z0-z1@z1)/(2*w)+sn**2*(z0@z1)/w
        X = (root_matrix(z)@z)/2
        Yc = y+b*t
        r = np.sqrt(X@X+Yc@Yc)
        D = (z@zeta)/2+Yc@b
        g = 1-a0/r
        val = g*D-L
        der = g*(4+2*E*(z@z))+a0*D**2*(z@z)/r**3
        if j<6:
            s -= val/der
    assert abs(val) < 2e-11
    # Cotangent coordinates on the root of the unit sphere, with the
    # angle of the complementary coordinate serving as the third variable.
    u = z/np.sqrt(r)
    h = np.sqrt(1-(u@u)**2)
    eta = Yc/(r*h)
    v = np.sqrt(r)*zeta-2*r*(u@u)*u*(eta@b)/h
    phi = np.arctan(Yc[1]/Yc[0])
    c = Yc[0]*b[1]-Yc[1]*b[0]
    return np.r_[u,phi,t,v,c,-E]


def binary():
    # An exact binary at the last section, with 0,1,4 or 10 earlier
    # encounters. Test the complete product, time and energy included.
    z = np.zeros((4,4))
    Om = np.block([[z,np.eye(4)],[-np.eye(4),z]])
    start = np.array([1.,0.,1.,0.,0.,0.,2.,2.])
    max_error = 0.
    count = 0
    for before in (0,1,4,10):
        s0 = (before+.5)*np.pi/sqrt(2.)
        r = np.linalg.norm(np.array([1.,0.])+s0)
        for a0 in (0.,.4*r):
            L = (1-a0/r)*(2+4*s0)
            def f(y):
                return transfer(y,a0,s0,L)
            hit = f(start)
            assert np.linalg.norm(hit[:2]) < 2e-12
            assert abs(hit[4:6]@hit[4:6]-32*r) < 3e-10
            for miss in (0.,.002,-.003):
                launch = start.copy()
                launch[5] = miss
                eps = 1.e-23
                J = np.column_stack([f(launch+1j*eps*a).imag/eps for a in np.eye(8)])
                err = np.max(abs(J.T@Om@J-Om))
                assert err < 2e-8
                assert abs(np.linalg.det(J)-1.) < 2e-8
                max_error = max(err,max_error)
                count += 1
    print("binary section Jacobians",count,f"worst symplectic error {max_error:.3g}")


if __name__ == "__main__":
    graphs()
    ordinary()
    roots()
    binary()
