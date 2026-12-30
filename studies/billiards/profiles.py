"""Test the boundary layer by two independent rational calculations."""
import csv
from fractions import Fraction as F
from math import gcd,floor
from functools import cache
@cache
def wt(b):
    c=[sum(gcd(i,j,b)==1 for j in range(b)) for i in range(b)]
    return [F(i,sum(c)) for i in c]
def integral(b,a):
    total=F()
    def part(t):return max(F(),t)
    for j,p in enumerate(wt(b)):
        if not p:continue
        x=F(j,b)
        cuts={F(0),F(1)}
        for n in range(-1,floor(a)+4):
            for v in (a,a-1,a+1):
                if v and 0<(n-x)/v<1:cuts.add((n-x)/v)
        cuts=sorted(cuts)
        for v,w in zip(cuts,cuts[1:]):
            h=floor(x+a*(v+w)/2)
            def val(t):
                r=x+a*t-h
                return part(r-t)**2+part(1-r-t)**2
            total+=p*(w-v)*(val(v)+4*val((v+w)/2)+val(w))/2
    return total
def formula(b,a):
    if a==0:return F(1) if b==1 else F(1,2)
    if a==1:return F(1,2)
    def b4(t):
        y=t%1
        return y*y*(1-y)**2
    return F(1,2)+sum(p*(b4(F(j,b)+a)-b4(F(j,b))) for j,p in enumerate(wt(b)))/(2*a*a*(1-a*a))
def local(a):return (F(1,2)-a/3)/(1-a*a)
if __name__=='__main__':
    n=0
    for b in [*range(1,26),30,32,36,42,49,64,105]:
        for a in [F(j,20) for j in range(0,31)]+[F(205,83),F(115,301),F(11,4),F(116,23),F(22,7)]:
            z=formula(b,a)
            assert z==integral(b,a)
            if b==2 and a<=F(1,2):assert z==local(a)
            if b!=2:assert z>=F(7,16)
            n+=1
    print(n,'direct integrals equal Fourier expression')
    assert F(1,576)+F(1,32)+F(1,27)<F(1,8)
    with open('profiles.csv','w') as f:
        wr=csv.writer(f)
        wr.writerow(['offset','near_coincidence','near_half','near_third','near_quarter','near_fifth','near_sixth'])
        for j in range(401):
            a=F(j,200)
            wr.writerow([float(a),*[float(formula(b,a)) for b in range(1,7)]])
