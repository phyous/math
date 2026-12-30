"""Exact minimization over every nonoverlapping separation, both mixed clocks."""
from math import gcd,lcm,sqrt
from fractions import Fraction as F
from heapq import merge
import csv

def weights(X):
    a=list(range(X+1))
    mu=[1]*(X+1)
    for p in range(2,X+1):
        if a[p]!=p:continue
        for j in range(p,X+1,p):a[j]-=a[j]//p;mu[j]*=-1
        for j in range(p*p,X+1,p*p):mu[j]=0
    return [x-y for x,y in zip(a,mu)]
def stream(X,n,h):
    # Variable x = Xr. Event key floor(x X^2) is strictly ordered:
    # any distinct x have denominators < X and distance > 1/X^2.
    for j in range(n//2+3):
        k=j*X+h*n
        if k>0 and 2*k<X*n:
            yield (k*X*X//n,k,n,h)
def direct(X,W,r):
    total=0
    for n in range(2,X):
        a=n*r%1
        total+=F(W[n],n)*(max(0,a-F(n,X))**2+max(0,1-a-F(n,X))**2)
    return total
def optimize(X):
    # P = (A*x^2+2B*x+C/L)/X^2 with integral coefficients.
    W=weights(X)
    L=lcm(*range(1,X))
    den=[0]+[L//n for n in range(1,X)]
    A=sum(W[n]*n for n in range(2,X))
    B=-sum(W[n]*(X-n) for n in range(2,X))
    C=sum(W[n]*(X-n)**2*den[n] for n in range(2,X))
    events=merge(*(stream(X,n,h) for n in range(2,X) if W[n] for h in [-1,0,1]))
    def loop():
        yield from events
        yield (X**3,X,2,9)
    rn=0;rd=1;best=None;tied=set();count=0;second=None
    for key,s,t,h in loop():
        assert rn*t<=s*rd
        if rn*t<s*rd and s>t:
            count+=1
            u,v=(rn,rd) if rn>=rd else (1,1)
            assert A>=0
            flat=A==B==0
            if A*u < -B*v:
                u,v=((-B,A) if -B*t<=A*s else (s,t))
            fn=(A*u+2*B*v)*u*L+C*v*v
            fd=v*v
            assert fn>=0 and fd>0
            if best is None or fn*best[1]<fd*best[0]:
                best=fn,fd
                tied=set()
            if fn*best[1]==fd*best[0]:
                tied.add(F(u,v))
                if flat:tied.add(F(s,t))
        rn,rd=s,t
        if h==9:break
        if h==0:
            # Transition across a wrap, remove old positive square and
            # insert the descending square of the next period.
            B-=2*W[t]*(X-t)
            C+=4*W[t]*(X-t)*s*den[t]
        else:
            A+=h*t*W[t]
            B-=h*s*W[t]
            C+=h*W[t]*s*s*den[t]
    opt=F(best[0],best[1]*L*X*X)
    half=direct(X,W,F(1,2))
    assert F((A*X+4*B)*X*L+4*C,4*L*X*X)==half
    for x in tied:assert opt==direct(X,W,x/X)
    d=F(X,2)-max(tied)
    return [X,count,len(tied),str(d),float(d),str(opt),str(half),float(opt/half),1-float(opt/half)]
if __name__=='__main__':
    with open('global.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['X','pieces','minimizer_endpoints','offset_exact','offset','minimum','opposite','ratio','cut'])
        for X in list(range(4,51))+[60,64,80,96,100,128,160,200,256,320,400,512,640,800,1024]:
            row=optimize(X);wr.writerow(row)
            print(*row[:5],row[-1],flush=True)
