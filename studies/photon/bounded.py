# /// script
# requires-python = ">=3.10"
# dependencies = ["mpmath==1.3.0","python-flint==0.9.0"]
# ///
"""Certified minimax estimate with a conditional photon ceiling. No numerical optimizer is trusted."""
import mpmath as mp
from flint import arb,ctx,arb_mat
import csv
mp.mp.dps=100
ctx.prec=350
def m(k,y):return y**k/(1-y**k)
def dm(k,y):return k*y**(k-1)/(1-y**k)**2
def d2m(k,y):return k*y**(k-2)*((k-1)+(k+1)*y**k)/(1-y**k)**3
s=[1,-1,1,-1,1]
sg=[1,-1,-1,-1]
def system(x):
    b=x[0];a=x[1:5];r=x[5];l=x[9:14]
    y=[b*0,*x[6:9],b*0+.5]
    def err(u):return b+sum(a[k-1]*m(k,u) for k in range(1,5))-u
    def slope(u):return sum(a[k-1]*dm(k,u) for k in range(1,5))-1
    def curve(u):return sum(a[k-1]*d2m(k,u) for k in range(1,5))
    def point(u):return [m(k,u) for k in range(1,5)]
    f=[err(u)-r*h for u,h in zip(y,s)]
    f+=[slope(u) for u in y[1:-1]]
    f+=[sum(l)-1,sum(h*z for h,z in zip(s,l))]
    f+=[sum(h*z*m(k,u) for h,z,u in zip(s,l,y))+sg[k-1]*((b*0+1)/1000) for k in range(1,5)]
    J=[[0]*14 for _ in range(14)]
    for i,u in enumerate(y):
        J[i][0:6]=[1,*point(u),-s[i]]
        if 0<i<4:
            J[i][5+i]=slope(u)
            J[4+i][1:5]=[dm(k,u) for k in range(1,5)]
            J[4+i][5+i]=curve(u)
        J[8][9+i]=1;J[9][9+i]=s[i]
        for k in range(1,5):
            J[9+k][9+i]=s[i]*m(k,u)
            if 0<i<4:J[9+k][5+i]=s[i]*l[i]*dm(k,u)
    return f,J
def solve():
    x=[.00008551,.998436,-1.01522,-.76997,-.7505,.00008551,.12313,.30275,.4465,.05264,.12785,.2301,.37215,.21726]
    f=lambda *x:system(x)[0]
    cand=list(mp.findroot(f,x,tol=mp.mpf('1e-92'),maxsteps=30))
    J=mp.matrix(system(cand)[1]);ref=mp.jacobian(f,mp.matrix(cand))
    print('jacobian finite difference residual',mp.nstr(mp.norm(J-ref),6));assert mp.norm(J-ref)<mp.mpf('1e-42')
    return cand, J**-1
def enclosure():
    x,M=solve()
    z=[arb(mp.nstr(v,87)) for v in x]
    B=arb_mat([[arb(mp.nstr(M[i,k],86)) for k in range(14)] for i in range(14)])
    radius='1e-48';wide=[u+arb('0',radius) for u in z]
    residual=B*arb_mat([[a] for a in system(z)[0]])
    J=arb_mat(system(wide)[1])
    E=B*J
    rowerr=max(sum(abs(E[i,j]-int(i==j)) for j in range(14)) for i in range(14))
    assert all(sum(abs(E[i,j]-int(i==j)) for j in range(14))<arb('1e-25') for i in range(14))
    assert all(abs(residual[i,0])<arb('1e-70') for i in range(14))
    print('B*F(center) maximum < 1e-70. Infinity norm of I-B*J(box) < 1e-25.')
    return wide
def mul(p,q):
    z=[arb(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):z[i+j]+=x*y
    return z
def div(p,q):
    r=list(p)
    quotient=[]
    for i in range(len(p)-len(q)+1):
        v=r[-1]/q[-1];quotient.append(v)
        for u in range(1,len(q)+1):r[-u]-=q[-u]*v
        r.pop()
    assert all(z.contains(0) for z in r)
    return list(reversed(quotient))
def prove_sign(P,l=arb(0),h=arb(.5),depth=0):
    import math
    # Transform the polynomial on [l,h] to Bernstein coefficients.
    m=len(P)-1
    t=[sum(P[j]*math.comb(j,k)*l**(j-k)*(h-l)**k for j in range(k,m+1)) for k in range(m+1)]
    b=[sum(t[j]*math.comb(i,j)/math.comb(m,j) for j in range(i+1)) for i in range(m+1)]
    if all(z>0 for z in b):return 1
    assert depth<20,(l,h,b)
    mid=(l+h)/2
    return prove_sign(P,l,mid,depth+1)+prove_sign(P,mid,h,depth+1)
def global_bound(x):
    b=x[0];a=x[1:5];r=x[5];u,v,w=x[6:9]
    D=mul([1,0,0,0,-1],[1,1,1])
    raw=mul([b,-1],D)
    for k in range(1,5):
        part=mul([0]*k+[a[k-1]],div(D,[1]+[0]*(k-1)+[-1]))
        for i,z in enumerate(part):raw[i]+=z
    for sign,roots in [(1,[0,v,v,arb(.5)]),(-1,[u,u,w,w])]:
        p=[r*d-sign*e for d,e in zip([*D,0],raw)]
        # These are exact factors at the certified zero of the system.
        # Repeated roots use the derivative equations. Divide with
        # intervals to enclose the remaining polynomial.
        q=[-sign]
        for t in roots:q=mul(q,[-t,1])
        co=div(p,q)
        print('Residual sign',sign,'positive quotient subintervals',prove_sign(co))
def verify(x):
    b=x[0];a=x[1:5];r=x[5];y=[arb(0),*x[6:9],arb(.5)];l=x[9:]
    assert r>0 and all(z>0 for z in l)
    assert all(u<v for u,v in zip(y,y[1:]))
    assert all(w*sign>0 for w,sign in zip(a,sg))
    global_bound(x)
    cost=r+sum(abs(v) for v in a)/1000
    print('weights',*[v.str(16) for v in a])
    print('constant',b.str(16),'guarantee',cost.str(18))
    def delta(fn):return sum(fn(u)*h*z for u,h,z in zip(y,s,l))
    for k in range(5,9):
        val=delta(lambda u:m(k,u))
        print('inactive',k,val.str(13))
        assert abs(val)<arb(1)/1000
    assert arb(1)/511<arb(2)/1000
    assert (-delta(lambda u:u)-cost).contains(0)
    with open('mixtures.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['source','y','weight','click','m1','m2','m3','m4'])
        for h in [1,-1]:
            w=lambda fn:sum(2*z*fn(u) for u,g,z in zip(y,s,l) if g==h)
            t=[w(lambda u:u)]+[w(lambda u:m(k,u)) for k in range(1,5)]
            print('Source',h,*[v.str(15) for v in t])
            for u,g,z in zip(y,s,l):
                if g==h:wr.writerow([h,u.str(25,radius=False),(2*z).str(25,radius=False),*[v.str(25,radius=False) for v in t]])
    with open('bounded.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['name','interval'])
        for name,t in zip(['intercept','coefficient_1','coefficient_2','coefficient_3','coefficient_4','bias','u','v','w','l1','l2','l3','l4','l5','cost'],[*x,cost]):
            wr.writerow([name,t.str(52)])
    return cost
if __name__=='__main__':verify(enclosure())
