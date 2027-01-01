# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Spin-one chiral crossing checks in absolute shift sectors M=+1.
Finite numerical comparisons. No lower bound on the perturbation radius.
"""
import os
for var in ["VECLIB_MAXIMUM_THREADS","OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"]:
    os.environ[var] = "1"

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

CHI = 1
ANGLE = 2

def operators(n,full=False):
    # Full symmetry and local ladder tests, including bond n-1 to 0.
    powers = 3**np.arange(n)
    allwords = np.arange(3**n)
    m = allwords[:,None]//powers%3-1
    ok = allwords>=0 if full else m.sum(1) == 1
    w = allwords[ok]
    m = m[ok]
    index = np.zeros(3**n,dtype=int)-1
    k = index[w] = np.arange(w.size)
    def transform(words):
        t = index[(words+1)@powers]
        assert np.all(t>=0), "charge sector"
        return t
    step = transform(np.roll(m,1,axis=1))
    rev = transform(m[:,(-np.arange(n))%n])
    def matrix(rows, cols, data):
        return coo_matrix((data,(rows,cols)),shape=(k.size,k.size)).tocsr()
    u = matrix(step,k,np.ones(k.size))
    neighbors = np.roll(m,-1,axis=1)
    columns,site = np.nonzero((m<1)&(neighbors>-1))
    targets = index[w[columns]+powers[site]-powers[(site+1)%n]]
    raised = matrix(targets,columns,np.ones(len(columns)))
    h = raised + raised.T + matrix(k,k,(m*neighbors).sum(1))
    chiral = CHI*1j*(raised-raised.T)
    return h,chiral,u,m,k,step,rev,matrix

def residual(mat):
    return 0 if mat.nnz == 0 else np.max(np.abs(mat.data))

def sector_blocks(n,k,step):
    orbit = [k]
    for _ in range(n-1):
        orbit.append(step[orbit[-1]])
    reps = np.flatnonzero(np.min(orbit,axis=0)==k)
    assert n*reps.size==len(k), "charge-one orbit lengths"
    orbit = np.array(orbit)[:,reps]
    for j in range(n):
        phase = np.exp(-2j*np.pi*j*np.arange(n)/n)
        a = np.broadcast_to(phase[:,None]/np.sqrt(n),orbit.shape).copy()
        b = np.broadcast_to(np.arange(reps.size),orbit.shape)
        x = coo_matrix((a.ravel(),(orbit.ravel(),b.ravel())),
                       shape=(k.size,reps.size)).tocsr()
        yield j, x

def trial(n):
    h,v,u,m,k,step,rev,matrix = operators(n)
    left = n//2
    theta = ((2*left+1)-n)*np.pi/n
    d = np.tan(theta)
    # S intertwines reflection plus a periodic double twist.
    s = matrix(rev,k,np.exp(1j*ANGLE*theta*(m@np.arange(n))))
    md = h + d*v
    assert residual(md@s-s@md)<5e-12, "chiral bond intertwiner"
    assert residual(s@u-np.exp(2j*theta)*(u.T@s))<5e-12, "shift intertwiner"
    rng = np.random.default_rng(300+n)
    def minimum(x,j,c):
        y = x.conj().T@(h+c*v)@x
        if x.shape[1] < 35:
            a,b = np.linalg.eigh(y.toarray())
        else:
            a,b = eigsh(y,k=2,which="SA",tol=1e-12,v0=rng.normal(size=x.shape[1]))
        ix = np.argmin(a)
        e = a[ix]
        vec = x@b[:,ix]
        assert abs(np.vdot(vec,vec)-1)<1e-10, "momentum normalization"
        assert np.linalg.norm((h+c*v)@vec-e*vec)<2e-9, "physical energy residual"
        z = np.exp(2j*np.pi*j/n)
        assert np.linalg.norm(u@vec-z*vec)<1e-10, "right shift phase"
        return e,np.real(np.vdot(vec,v@vec))
    levels = []
    pair = []
    for j,x in sector_blocks(n,k,step):
        levels.append(minimum(x,j,d))
        if j in (left,left+1):
            pair.append(x)
    energies, slopes = np.asarray(levels).T
    assert abs(energies[left]-energies[left+1])<1e-9, "paired levels"
    assert set(np.argsort(energies)[:2]) == {left,left+1}, "lowest pair"
    jump = slopes[left]-slopes[left+1]
    assert jump > 0, "slope orientation"
    step_d = 1/4096
    diffs = []
    for sign in [-1,1]:
        diffs.append(minimum(pair[0],left,d+sign*step_d)[0]-
                     minimum(pair[1],left+1,d+sign*step_d)[0])
    assert diffs[0]<0<diffs[1], "direction of switch"
    assert abs((diffs[1]-diffs[0])/(2*step_d)-jump)<2e-5, "slope comparison"
    ha,va,ua,ma,ka,*_ = operators(n,True)
    whole = ha + d*va
    a,b = eigsh(whole,k=2,which="SA",tol=1e-11,v0=rng.normal(size=len(ka)))
    vacuum = b[:,np.argmin(a)]
    assert np.linalg.norm(whole@vacuum-min(a)*vacuum)<1e-8, "ground residual"
    assert np.linalg.norm(ma.sum(1)*vacuum)<1e-8, "neutral vacuum"
    assert np.linalg.norm(ua@vacuum-vacuum)<1e-8, "vacuum momentum"
    if n == 8:
        assert abs(d-0.4142135624)<1e-9, "reported crossing"
        assert abs(jump-4.8202757639)<1e-8, "reported jump"
    print(n,k.size,"crossing",f"{d:.10f}","left-right",f"{jump:.10f}",flush=True)
    return d,jump

for n in [6,7,8,9,10]:
    trial(n)
