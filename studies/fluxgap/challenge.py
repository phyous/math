# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy","mpmath"]
# ///
"""Test the crossover by the one-impurity difference equation in seam gauge."""
import os
for k in ["OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS"]:
    os.environ[k]="1"
import numpy as np
from mpmath import mp

mp.dps=90

def test_matrix(n,u,turn):
    # Full real-space matrix of the mobile particle.
    A=np.diag([-float(u)]+[0.]*(n-1)).astype(complex)
    j=np.arange(n-1)
    A[j,j+1]=A[j+1,j]=-1
    A[0,n-1]=1j if turn else -1
    A[n-1,0]=A[0,n-1].conjugate()
    return np.linalg.eigvalsh(A)[0]

def trace(E,n,u):
    # Transfer matrix P=[-E,-1;1,0]. Trace P^n minus
    # u (P^(n-1))_11. Double the length using det P=1.
    a,b,c,d=mp.one,mp.zero,mp.zero,mp.one
    for bit in format(n,"b"):
        t=a+d
        a,b,c,d = t*a-1,t*b,t*c,t*d-1
        if bit=="1":
            a,b,c,d=-E*a+c*-1,-E*b-d,a,b
    return a+d-u*c

def increasing_root(f,a,b,wide=False):
    a,b=mp.mpf(a),mp.mpf(b)
    assert f(a)<0 and f(b)>0, "root bracket"
    for _ in range(245 if wide else 132):
        m=(a+b)/2
        if f(m)>0:
            b=m
        else:
            a=m
    return (a+b)/2

def energy(n,u,turn):
    w=0 if turn else 2
    E0=-2*mp.cos(mp.pi*int(turn)/(2*n))
    return increasing_root(lambda E:w-trace(E,n,u),E0-u,E0,n>=800)

def continuum(a):
    x=increasing_root(lambda r:2*r*mp.tanh(r/2)-a,0,a+2)
    if a>2:
        y=increasing_root(lambda r:2*r/mp.tanh(r)-a,mp.mpf("1e-20"),a+2)
    elif a==2:
        y=0
    else:
        y=mp.j*increasing_root(lambda r:a-2*r/mp.tan(r),mp.mpf("1e-20"),mp.pi/2)
    return mp.re(x*x-y*y)

def scaled(n,a):
    u=a/n
    vals=[energy(n,u,turn) for turn in [False,True]]
    if n<=24:
        for turn,E in enumerate(vals):
            assert abs(E-test_matrix(n,u,turn))<4e-13,"independent seam diagonalization"
    return n**2*(vals[1]-vals[0])

for alpha in [".5","1","1.5","2","2.5","3","4","5","6","8","10","12","15","18","20"]:
    a=mp.mpf(alpha)
    e1,e2=scaled(16,a),scaled(512,a)
    y=continuum(a)
    if a==2:
        assert abs(y-mp.mpf("2.382097877891"))<mp.mpf("1e-12"),"threshold continuum shift"
    assert abs(e2-y)<mp.mpf(".00015"),"crossover approximation"
    print(alpha,*(mp.nstr(z,14) for z in [e1,e2,y]))
u=mp.mpf(".1")
for n in [200,400,800,1200]:
    gap=scaled(n,n*u)/n**2
    k=mp.asinh(u/2)
    ratio=gap*mp.exp(n*k)*mp.cosh(k)/u**2
    print(n,mp.nstr(gap,15),mp.nstr(ratio-1,12))
    assert abs(ratio-1)<10*n*u*mp.exp(-n*k), "binding exponent and scale"

assert abs(gap/mp.mpf("8.96672934013636e-29")-1)<mp.mpf("2e-14"),"long-ring binding shift"
assert abs((1-ratio)/mp.mpf("1.04909611741e-24")-1)<mp.mpf("1e-10"),"asymptotic discrepancy"
