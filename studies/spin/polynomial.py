# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Coefficient by coefficient check of higherMatrix over the whole affine line."""
import csv
from flint import nmod_poly
from collections import Counter

def read(filename):
    return {int(r['p']):r for r in csv.DictReader(open(filename)) if
            int(r['parallel'])==0 and int(r.get('launch',0))==0}

def run(p,center,r):
    def F(*coeffs): return nmod_poly(list(coeffs),p)
    f,g = ((F(1,0,1),F(16,0,1)) if center else (F(2,2,1),F(8,-4,1)))
    q = 7*f*g
    dq=q.derivative()
    x=(16 if center else 8)*f
    z=2*g
    a,b,c,d=F(1),F(),F(),F()
    for j in range(p):
        # right product N_j P, unlike the left product in series.cpp
        v=j*dq
        e,h,k,m=(q*y.derivative()-v*y for y in (a,b,c,d))
        a,b,c,d=e-b*x-c*z,h+a*x-d*z,k+a*z+d*x,m+b*z-c*x
    assert a==0
    assert max(y.degree() for y in (b,c,d))<=2*p
    assert q*b.derivative()==2*z*d
    assert q*c.derivative()==-2*x*d
    assert q*d.derivative()==2*(x*c-z*b)
    red=pow(int(q(0)),-1,p)
    B,C,D=[int(y(0))*red%p for y in (b,c,d)]
    if center:
        assert D==0
        assert [2*C%p,-2*B%p,0]==[int(r[t]) for t in ('Tx','Tz','Ty')]
    else:
        assert [B,C,D]==[int(r[t]) for t in ('b','c','d')]
    det=b*b+c*c+d*d
    stat='full' if det else ('nil' if b or c or d else 'zero')
    assert stat==r['status']
    if det:
        assert det==(f*g)**p*(int(det(0))*pow(int((f*g)(0)),-1,p)%p)
    common=b.gcd(c).gcd(d)
    if stat!='zero':
        assert common%(f*g)==0
        # All roots of the common factor are among the four poles.
        assert pow(f*g,2*p,common)==0
        assert (B*B+C*C+D*D)%p==int(r['det'])
    return ['center' if center else 'offset',p,stat,max(y.degree() for y in (b,c,d)),common.degree(),det.degree()]

if __name__=="__main__":
    out=[]
    for center in [False,True]:
        data=read('center.csv' if center else 'scan.csv')
        for p,r in data.items():
            if p<=1009 or p==5351 and center:
                out.append(run(p,center,r))
        print(Counter((k[0],k[2]) for k in out),flush=True)
    with open('poly.csv','w') as f:
        w=csv.writer(f)
        w.writerow(['geometry','p','status','degree_N','degree_common','degree_det'])
        w.writerows(out)
    for line in out:
        if line[2]!='full':print(line)
