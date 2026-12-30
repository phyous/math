# /// script
# requires-python = ">=3.10"
# dependencies = ["scipy","numpy"]
# ///
"""With a missing channel, give rational examples that fool every other channel."""
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction as F
import csv
def m(t,j):return t**j/(1-t**j)
def find(j):
    y=np.linspace(0,.5,1001)
    v=np.stack([m(y,i) for i in range(1,9) if i!=j])
    D=np.hstack([v,-v])
    R=np.ones_like(y);L=np.zeros_like(y)
    eq=np.stack([np.r_[R,L],np.r_[L,R]])
    r=linprog(np.r_[-y,y],np.vstack([D,-D]),np.full(14,.001999995),eq,[1,1],bounds=(0,None),method='highs-ds',options={'dual_feasibility_tolerance':1e-10,'primal_feasibility_tolerance':1e-10})
    assert r.success
    def grid(p):
        n=10**14
        w={F(i,2000):F(int(a*n),n) for i,a in enumerate(p) if a>0}
        w[F(0)]=1-sum(a for t,a in w.items() if t)
        return w
    return grid(r.x[:len(y)]),grid(r.x[len(y):])
def check(a,b,j):
    for w in (a,b):
        assert sum(w.values())==1
        assert all(0<=t<=F(1,2) and s>=0 for t,s in w.items())
    def delta(fn):
        return sum(p*fn(t) for t,p in a.items())-sum(p*fn(t) for t,p in b.items())
    for i in range(1,9):
        if i!=j: assert abs(delta(lambda t:m(t,i)))<=F(1,500)
    assert F(1,511)<F(1,500)
    v=delta(lambda t:t)/2
    assert v>F(3620,10**6)
    return v
if __name__=='__main__':
    with open('essential.csv','w') as f:
        w=csv.writer(f);w.writerow(['dropped','distribution','y','probability'])
        for j in range(1,5):
            a,b=find(j)
            print('omitting',j,'forces at least',float(check(a,b,j)))
            for tag,p in enumerate([a,b]):
                for u,t in p.items():w.writerow([j,tag,str(u),str(t)])

