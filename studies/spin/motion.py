# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy","scipy"]
# ///
"""Simulate the physical, real-time probability independently of reductions."""
import numpy as np
from scipy.integrate import solve_ivp
import csv
X=np.array([[0,1],[1,0]],complex)
Z=np.diag([1.,-1.])
v0=np.array([1,1j])/np.sqrt(2)
def field(t,parallel):
    b=16/(7*(t*t+16))
    c=2/(7*(t*t+1))
    return (b+c,0.) if parallel else (b,c)
t=np.linspace(0,8,161)
curves=[]
for parallel in [False,True]:
    def rhs(s,y):
        b,c=field(s,parallel)
        return 1j*((b*X+c*Z)@y)
    sol=solve_ivp(rhs,(0.,8.),v0,t_eval=t,method="DOP853",rtol=5e-14,atol=2e-15)
    assert sol.success
    pr=np.abs(sol.y[0])**2
    err=np.max(np.abs(np.sum(np.abs(sol.y)**2,axis=0)-1.0))
    assert err<1e-12
    if parallel:
        ref=(1-np.sin(2*(2*np.arctan(t)+4*np.arctan(t/4))/7))/2
        assert np.max(abs(pr-ref))<1e-12
    # Midpoint product of exact constant-field unitaries.
    errors=[]
    for steps in [20,40,80]:
        v=v0.copy();dt=.05/steps
        prod=[.5]
        for j in range(steps*160):
            b,c=field((j+.5)*dt,parallel)
            d=np.hypot(b,c)
            v=np.cos(dt*d)*v+1j*np.sin(dt*d)/d*((b*X+c*Z)@v)
            if (j+1)%steps==0:prod.append(abs(v[0])**2)
        errors.append(np.max(abs(pr-prod)))
    assert errors[-1]<1e-8 and max(errors[1:]/np.array(errors[:-1]))<.26
    curves.append(pr)
    print('parallel',parallel,'norm error',float(err),'midpoint errors',*[float(z) for z in errors])
    for i in [0,1,5,20,40,80,160]:print(round(t[i],5),float(pr[i]))
with open('motion.csv','w') as f:
    w=csv.writer(f)
    w.writerow(['time','crossed','parallel'])
    w.writerows(zip(t,*curves))
