# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Direct fixed-bounce survival for two near-opposite arcs, via ordered endpoints.
Frequencies in a window to the right of b/n. Reflection supplies the other side.
In units of one turn the width is 1/N and the separation is 1/2 + d.
All multiplicities and interval cuts are exact. Trigonometry uses Arb.
"""
import csv,math
from functools import cache
from fractions import Fraction as Q
from flint import arb,ctx
from collections import Counter,defaultdict
ctx.prec=176
pi=arb.pi()
def A(x):return arb(x.numerator)/x.denominator
def slopes(n,b,T):
    # Integrate a positive-frequency displacement (the phase pattern is
    # unchanged by reversing the list). j is the index of the next grid slot.
    inv=pow(b,-1,n)
    if n%2:
        h=(n+1)//2*inv%n
        k=(T-1+h)%n
        # The labels (0,+1),(0,-1) give the two sorts of gaps.
        for s in [-1,1]:
            yield (0,s,T-1-k),k+1
            if k+1<n:yield (0,s,T-1-k-n),n-1-k
        return
    # At an even denominator two translated copies are grouped together.
    m=n//2
    cuts=sorted({0,n,T%n,(T-m)%n,(-inv)%n,(m-inv)%n})
    last=lambda i:T-1-((T-1-i)%n)
    for i,z in zip(cuts,cuts[1:]):
        j=(i+inv)%n
        p=last(i);q=last((i+m)%n)
        # For x <= 2*d/n the right endpoint uses the shifted copy and
        # the next left endpoint uses the unshifted copy. For larger x
        # the larger index wins on the right and the smaller on the left.
        yield (1,-1,q-j),z-i
        yield (2,int(j>=m)-int(q>p),max(p,q)-j%m),z-i
def brute(n,b,T):
    inv=pow(b,-1,n);last=lambda i:T-1-((T-1-i)%n)
    v=Counter()
    for i in range(n):
        if n%2:
            for h,s in [(-n//2+1,1),((n+1)//2,-1)]:
                v[(0,s,last(i)-(i+h*inv)%n)]+=1
        else:
            m=n//2;j=(i+inv)%n
            p=last(i);q=last((i+m)%n)
            v[1,-1,q-j]+=1
            v[2,int(j>=m)-int(q>p),max(p,q)-j%m]+=1
    return v
def bundle(n,T,verify=False):
    rows=defaultdict(lambda:[arb(0),arb(0)])
    for b in range(n):
        if math.gcd(b,n)!=1:continue
        y=arb(b)/n
        u,v=y.sin_pi(),y.cos_pi()
        if verify:c=Counter()
        for desc,count in slopes(n,b,T):
            if verify:c[desc]+=count
            S=rows[desc]
            S[0]+=count*u
            S[1]+=count*v
        if verify:assert c==brute(n,b,T)
    return rows
def moments(L,D,l,h):
    # Difference of antiderivatives times pi. Density pi/2 times the
    # reflection factor of two. h and l are displacement limits.
    def val(x):
        c=A(x).cos_pi();s=A(x).sin_pi();r=A(L-D*x)
        return r*s-D*c/pi,-r*c-D*s/pi
    x,y=val(h);u,v=val(l)
    return x-u,y-v
def direct(N,T,offsets,verify=False):
    assert T>10*N and N>=3
    assert all(0<=d<=Q(3,8*N) for d in offsets)
    out=[arb(0) for d in offsets]
    for n in range(1,N):
        G=Q(1,n if n%2==0 else 2*n)-Q(1,N)
        rows=bundle(n,T,verify)
        for k,d in enumerate(offsets):
            stop=2*d/n
            for (phase,s,D),(u,v) in rows.items():
                L=G+s*d
                assert T-2*n<D<=T
                start=stop if phase==2 else Q(0)
                end=min(stop,L/D) if phase==1 else L/D
                if end<=start:continue
                assert end<=Q(1,n*(T-2*N))
                c,h=moments(L,D,start,end)
                out[k]+=u*c+v*h
    assert all(t>0 and t<1 and t.rad()<arb('1e-32') for t in out)
    return out
def limit(N,offsets):
    # Long-time normalized scores. Construct the weights C by a sine sum
    # and remove lower periods explicitly.
    out=[arb(0) for t in offsets]
    W=[arb(0)]*N
    for n in range(2,N):
        W[n]+=pi/2*(arb(1)/(2*n)).cot_pi()
        for m in range(2*n,N,n):W[m]-=W[n]
        for i,d in enumerate(offsets):
            gap=(n*(Q(1,2)+d))%1
            s=sum(max(0,x-Q(n,N))**2 for x in (gap,1-gap))
            out[i]+=W[n]*A(s)/n
    return [t*pi**2/(2*N) for t in out]
def speed(d):
    if d<=Q(1,2):return d*d-Q(4,3)*d**3+Q(2,3)*d**4
    return d/3-Q(1,24)
def run():
    f=lambda x:x.str(20,radius=False)
    with open('finite_rate.csv','w') as g,open('alignment.csv','w') as h:
        tab=csv.writer(g)
        tab.writerow(['N','T','survival','Q_T','Q_infinite','N_times_difference','corrected_N1.5','residual_N2'])
        ali=csv.writer(h)
        ali.writerow(['N','T','lambda','N_times_Q_difference','expected','difference'])
        for N in [12,16,24,32,64,100,128,180,256,512,1024]:
            T=N*N
            lam=[Q(x,8) for x in [0,1,2,3,4,5,6,8,16]]
            d=[Q(3,8*N)]+[x/T for x in lam]
            res=direct(N,T,d,verify=N<=64)
            S=[t*pi**2*N/2 for t in res]
            q=limit(N,d[:1])[0]
            drift=N*(S[0]-q)
            E=arb(692)/9075
            err=(S[0]-arb(24)/55-E/N)*N*arb(N).sqrt()
            tab.writerow([N,T,*map(f,[res[0],S[0],q,drift,err,(drift-E)*N])])
            worst=arb(0)
            for k,x in enumerate(lam):
                v=N*(S[1]-S[k+1]);expected=A(speed(x));diff=v-expected
                ali.writerow([N,T,x,f(v),f(expected),f(diff)])
                if k:worst=worst.max(abs(diff))
            print(N,'N * finite bias',float(drift),'N^1.5 centered',float(err),'max profile error',float(worst),flush=True)
            if N>=512:
                assert abs(drift-E)<arb('.001') and worst<arb('.01')
if __name__=='__main__':run()
