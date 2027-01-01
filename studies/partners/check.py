# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Finite stress tests. Use dimensionless canonical pairs and vacuum variance 1/2."""
import os
for key in ("VECLIB_MAXIMUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

from fractions import Fraction as F
from itertools import permutations
import numpy as np


def exact():
    # At the right triangle remove inverse-cube factors. Use the inverse of
    # I-3ee' directly, which is I-3ee'/2. No floating-point eigensolver here.
    eye = np.array([[F(i == j) for j in range(3)] for i in range(3)])
    def tidal(a, b, invert=False):
        d = np.array(a, dtype=object)-np.array(b, dtype=object)
        return eye - np.outer(d, d)*F(3, (1+invert)*int(d@d))
    q = [(0,0,0), (1,0,0), (0,1,0)]
    a, b, c = q
    mat = tidal(a,c,True) @ tidal(a,b) @ tidal(c,b,True)
    w = mat-mat.T
    u = mat-np.outer(w[:,1], -w[:,0]/w[0,1])
    assert (u == u.T).all()
    assert w[0,1] == F(-9,8)
    det = sum(((-1)**sum(p[i]>p[j] for j in range(3) for i in range(j))) *
              u[0,p[0]]*u[1,p[1]]*u[2,p[2]] for p in permutations(range(3)))
    assert det == F(-5,64)
    assert (tidal(a,c)@u@tidal(c,b) == tidal(a,b)
            - np.outer(tidal(a,c)@w[:,1], (-w[:,0]/w[0,1])@tidal(c,b))).all()
    assert F(1,8)**2-F(1,27) == F(-37,1728)
    print("exact triangle skew", w[0,1], "symmetric determinant", det)


def symplectic(n):
    z = np.zeros((n,n))
    return np.block([[z, np.eye(n)], [-np.eye(n), z]])


def orbit(q, velocity, m, s, steps):
    # Independent discrete canonical map. Accumulate derivatives for all
    # initial variations. The acceleration gradient is evaluated afresh.
    q, v = np.array(q, float), np.array(velocity, float)
    n, dim = q.shape
    size = n*dim
    h = s/steps
    jac = np.eye(2*size)
    p = m[:,None]*v
    mass = np.repeat(m, dim)
    def kick(dt):
        delta = q[None,:,:]-q[:,None,:]
        r2 = np.sum(delta**2, axis=-1)+np.eye(n)
        coef = np.outer(m,m)*r2**(-1.5)
        np.fill_diagonal(coef, 0.)
        a = coef[:,:,None,None]*(np.eye(dim)-
             3*delta[:,:,:,None]*delta[:,:,None,:]/r2[:,:,None,None])
        a[np.arange(n),np.arange(n)] = -a.sum(axis=1)
        dp = a.transpose(0,2,1,3).reshape(size,size)
        p[:] += dt*np.sum(coef[:,:,None]*delta, axis=1)
        jac[size:] += dt*dp@jac[:size]
    kick(h*.5)
    for i in range(steps):
        q += h*p/m[:,None]
        jac[:size] += h*jac[size:]/mass[:,None]
        kick(h*(.5 if i==steps-1 else 1.))
    j = symplectic(size)
    assert np.max(np.abs(jac.T@j@jac-j)) < 4e-12
    return jac


def negativity(tangent, r):
    # Gaussian log-negativity by direct symplectic eigenvalues of the
    # partial transpose. Work with twice the covariance.
    n = tangent.shape[1]//2
    cols = np.r_[0:6,n:n+6]
    v = tangent[cols]
    two_cov = r*v[:,:n]@v[:,:n].T + v[:,n:]@v[:,n:].T/r
    flip = np.ones(12)
    flip[9:] = -1
    c = np.linalg.cholesky(two_cov*np.outer(flip, flip))
    eig = np.linalg.eigvalsh(1j*(c.T@symplectic(6)@c))[6:]
    return -np.minimum(0., np.log2(eig)).sum(), np.linalg.eigvalsh(two_cov)[0]


def schur(s):
    c, b = s[:9,:9], s[:9,9:]
    d, e = s[9:,:9], s[9:,9:]
    k = d@np.linalg.inv(c)
    assert np.linalg.norm(k-k.T) < 1e-12
    m = np.linalg.solve(k[:3,6:], k[:3,3:6])@np.linalg.inv(k[6:,3:6])
    w = m-m.T
    u = m-np.outer(w[:,1], -w[:,0]/w[0,1])
    assert np.linalg.norm(u-u.T) < 1e-12
    a = k[:6,:6]-k[:6,6:]@u@k[6:,:6]
    sig = np.linalg.svd(a[:3,3:], compute_uv=False)
    assert sig[0] > .02 and sig[1] < 1e-12
    t = np.vstack((np.eye(6), -u@k[6:,:6]))
    slope = np.linalg.solve(c,t)
    bound = slope.T@slope
    assert np.linalg.eigvalsh(bound)[0] > 0
    errors = []
    for r in (256., 512., 1024., 2048.):
        z = (d+1j*e/r)@np.linalg.inv(c+1j*b/r)
        cond = z[:6,:6] - z[:6,6:]@np.linalg.solve(
            z[6:,6:]+np.linalg.inv(u)-k[6:,6:], z[6:,:6])
        errors.append(np.linalg.norm(cond-a-1j*bound/r))
        assert np.linalg.eigvalsh(cond.imag)[0] > 0
    assert np.all(np.array(errors[1:]) < .28*np.array(errors[:-1]))


def horizontal():
    rng = np.random.default_rng(771057)
    for n in (2,3,4):
        if n == 4:
            q = np.array([[j,0.,0.] for j in range(n)])
        else:
            q = np.array([[0.,0.,0.],[1.,0.,0.],[0.,1.,0.]])[:n]
        v = rng.normal(size=(n,3))*.07
        m = np.array([1.1,.8,1.,1.2])[:n]
        for t in (-.21,.21):
            tangent = orbit(q,v,m,t,512)
            rates, vals = zip(*(negativity(tangent, 2.**j)
                               for j in (10,12,14,16,18,20)))
            slope = (rates[-1]-rates[-3])/4
            print("particles",n,"time",t, "log-negativity",
                  " ".join(f"{x:.6f}" for x in rates), f"slope {slope:.6f}")
            assert abs(slope-{2:3,3:1,4:0}[n]) < .002
            if n==3:
                schur(tangent)
            if n==4:
                assert vals[-1] > 1. and rates[-1] == 0.


def transverse(a, v, m, s, steps):
    # Specialized map on a line. Use only transverse perturbations, taking
    # the longitudinal positions from an independent kick-drift scheme.
    n = len(a)
    x, p = a.copy(), v*m
    S = np.eye(2*n)
    h = s/steps
    for j in range(steps+1):
        dx = x[None,:]-x[:,None]
        g = np.outer(m,m)/(abs(dx)+np.eye(n))**3
        np.fill_diagonal(g, 0.)
        np.fill_diagonal(g, -g.sum(axis=1))
        dt = h*(.5 if j in (0,steps) else 1.)
        p += dt*(g@x)
        S[n:] += dt*g@S[:n]
        if j<steps:
            x += h*p/m
            S[:n] += h*S[n:]/m[:,None]
    return S


def collinear(n, s):
    # Solve the original unexpanded bracket equations. Newton steps have
    # no access to the predicted analytic Jacobian or its diagonal form.
    a = np.array([((-1)**(j+1))*(1+(j//2)*2)*.63 for j in range(n)])
    m = .9+((7*np.arange(n)+1) % 11)*.04
    t = abs(a[2:,None]-a[None,:2])**(-3)
    factor = 12/(m[2:]*s**4*t.prod(axis=1)*m[0]*m[1])
    def residual(y,steps=48):
        v = np.r_[0.,0.,y[1:]]
        S = transverse(a,v,m,s,steps)
        w = S[:,0]+S[:,1]
        z = S[:,1]+s*y[0]*(S[:,n]-S[:,n+1])
        b = w[:n]*z[n:]-w[n:]*z[:n]
        assert abs(b.sum()) < 3e-13
        return np.r_[b[0]/s,b[2:]*factor]
    y = np.r_[-m[0]*m[1]/abs(a[1]-a[0])**3, np.zeros(n-2)]
    untuned = np.max(np.abs(residual(y)))
    for _ in range(4):
        eps = 2.**-18
        J = np.column_stack([(residual(y+u)-residual(y-u))/(2*eps)
                            for u in eps*np.eye(n-1)])
        y -= np.linalg.solve(J,residual(y))
    err = np.max(np.abs(residual(y)))
    assert err < 1e-9 and untuned > .001 and abs(s*y[0]) > .01
    # Cross-check the tuned settings with the full three-dimensional map.
    q,v = np.zeros((n,3)),np.zeros((n,3))
    q[:,0],v[2:,0] = a,y[1:]
    S = orbit(q,v,m,s,48)
    T = transverse(a,v[:,0],m,s,48)
    for axis in (1,2):
        idx = np.arange(axis,6*n,3)
        assert np.max(np.abs(S[np.ix_(idx,idx)]-T)) < 2e-12
    assert np.max(np.abs(S[1::3,2::3])) < 1e-14
    finer = np.max(np.abs(residual(y,512)))
    print(f"collinear N {n} t {s} residual {untuned:.5g} -> {err:.3g}"
          f", at finer resolution {finer:.4g}, target bracket {s*y[0]:.7f}")
    assert finer < .002 and finer < untuned/20


def registers():
    # Finite lattice version of (3), with a genuinely discarded system.
    # State support is smaller than the array and zero extension defines
    # unit translations. Measure fidelity by explicitly tracing the tiles.
    count = 0
    for radius in (96,128,160):
        X = np.arange(-radius,radius)
        u,v = X[:,None]+X[None,:], X[:,None]-X[None,:]
        psi = np.exp(-(u/(.83*radius))**2-(v/2.8)**2)
        phi = np.stack((psi, psi*np.sin(u/radius+v*.3)), axis=0)
        phi /= np.linalg.norm(phi)
        err_q = np.sum(phi**2*abs(v))
        grad = np.pad(phi, ((0,0),(0,1),(0,1))) - np.pad(phi, ((0,0),(1,0),(1,0)))
        err_p = np.linalg.norm(grad)
        for width in (3,5,7):
            for d in (2,3,4,7):
                fids = []
                for off in range(width):
                    side = width*d
                    tail = (-(2*radius+off)) % side
                    block = np.pad(phi, ((0,0),(off,tail),(off,tail)))
                    tiles = block.shape[1]//side
                    amp = block.reshape(2,tiles,d,width,tiles,d,width)
                    diag = np.trace(amp, axis1=2,axis2=5)
                    fids.append(np.sum(diag**2)/d)
                bound = 1-err_q/width - ((d-1)*(2*d-1)/6)*width**2*err_p**2
                assert np.mean(fids)+1e-13 >= bound
                count += bound>0
    assert count >= 28
    print("register bounds checked 36, nontrivial",count)


if __name__ == "__main__":
    exact()
    horizontal()
    for n, t in ((3,.2),(6,-.16),(12,.19)):
        collinear(n,t)
    registers()
