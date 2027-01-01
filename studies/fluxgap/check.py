# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy"]
# ///
"""Build the complete two-color charge blocks for (1) without Fourier modes."""
import os
for k in ["OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS"]:
    os.environ[k]="1"
import numpy as np

pi = np.pi
TOL = 2e-11

def block(n, q, phi, seam, background=0.):
    basis = [(a,b) for a in range(1<<n) for b in range(1<<n)
             if a.bit_count() - b.bit_count() == q]
    ix = {s:j for j,s in enumerate(basis)}
    H = np.zeros((len(basis),len(basis)),complex)
    W = np.ones(len(basis),complex)
    for col,(a,b) in enumerate(basis):
        H[col,col] = 8*(a.bit_count()+b.bit_count())
        for sigma,word in [(1,a),(-1,b)]:
            for x in range(n):
                if not (word >> x)&1:
                    continue
                W[col] *= np.exp(1j*sigma*phi*x/n)
                y = (x+1) % n
                if (word >> y)&1:
                    continue
                z = word ^ (1<<x) ^ (1<<y)
                key = (z,b) if sigma==1 else (a,z)
                row = ix[key]
                angle = background+ (phi*(y==0) if seam else phi/n)
                t = -np.exp(-1j*sigma*angle)
                H[row,col] += t
                H[col,row] += t.conjugate()
    return H, W, ix

def test(n, phi, background=0.):
    levels = {}
    for q in [0,1,-1]:
        H, W, ix = block(n,q,phi,False,background)
        A, _, _ = block(n,q,phi,True,background)
        delta = W[:,None]*H*W[None,:].conj()-A
        assert np.max(np.abs(delta))<TOL, "charge seam rotation"
        E,V = np.linalg.eigh(A)
        if q == 0:
            assert abs(E[0])<TOL and E[1]>11.99, "vacuum and neutral lower bound"
            E = E[1:]
            if E[1] > E[0]+1e-6:
                pair = ix[(1,1)]
                assert abs(abs(V[pair,1])**2 - 1/n**2)<TOL, "local pair overlap"
        levels[q] = E
    angle = phi + n*background
    d = abs((angle+pi)%(2*pi)-pi)
    g = levels[0][0]
    assert abs(g - (16-4*np.cos(d/n)))<TOL, "neutral twist formula"
    assert abs(g-levels[1][0]-levels[-1][0])<TOL, "opposite-charge threshold"
    assert g>levels[1][0]+5, "charge qualification"
    return g,levels[1]

for n in [3,4,5]:
    results = {p:test(n,p) for p in [0,pi/2,pi,4.13]}
    zero, e0 = results[0]
    turn, et = results[pi/2]
    _, ep = results[pi]
    diff = turn-zero
    assert abs(diff-8*np.sin(pi/(4*n))**2)<TOL, "gap shift"
    print(f"n={n} shift {diff:.12g} w={1/n**2:.7g}")
    for k in range(1,n+1):
        order = 4*np.sin((2*k-1)*pi/(2*n))*np.sin(pi/(2*n))
        assert abs(abs(e0[k-1]-ep[k-1])-order)<TOL, "ordered shifts"
        for p,(_,energies) in results.items():
            d = abs((p+pi*(k%2))%(2*pi)-pi)
            s = 8*k-2*np.sin(k*pi/n)/np.sin(pi/n)*np.cos(d/n)
            assert abs(energies[:k].sum()-s)<TOL, "Ky Fan shift"
    if n==5:
        high,_ = test(n,0,pi/2)
        low,_ = test(n,-pi/2,pi/2)
        assert abs(high-low-diff)<TOL, "fixed background lowers gap"
        assert abs(diff-0.19577393482)<2e-11, "reported five-site shift"
        assert abs(turn-12.19577393482)<2e-11, "absolute five-site energy"
print("ok")
