"""Implement the 12 December two-duration rule and independently match both prices."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd
from runpy import run_path

path = Path(__file__).resolve().with_name('check.py')
# The reference is loaded from the companion file. It uses blocks per long gap
# in neither the variable nor the slope evaluation below.
ours = run_path(str(path))['optimum']

def old(a,b,p,lam,u):
    m=u.numerator
    l=u.denominator-m
    r=F(l,m)
    A=p+(1-p)*lam**a
    B=p+(1-p)*lam**b
    assert A!=B and 0<A<1 and 0<B<1
    z=F(a)/(1-A)
    J=F(a,2)+p*z
    g=b-(1-B)*z
    R=F(b*b,2)+p*(2*b*z-(1-B)*z*z)-b*J
    Q=A**l*B**m
    S=left=right=F(0)
    for k in range(1,m+1):
        h,f=divmod(k*l,m)
        mass=B**(k-1)*A**h
        S += mass*(1+(A-1)*F(f,m))/(1-Q)
        slope=mass*(A-1)*(k/(1-Q)+m*Q/(1-Q)**2)
        right += slope
        left += slope if f else slope/A
    mean=J+(R+p*g*g*S)/(b+a*r)-F(1,2)
    def price(der):
        return (a*(R+p*g*g*S)-(b+a*r)*p*g*g*der)/(b-a)
    return mean,price(right),price(left)

if __name__=='__main__':
    count=flat=neg=0
    for p,l in [(F(1,2),F(1,2)),(F(1,2),F(-1,2)),(F(1,3),F(-1,5)),
                (F(1,5),F(3,5)),(F(4,5),F(9,10))]:
        assert 0<p*(1-l)<1 and 0<p+(1-p)*l<1
        for a,b in [(1,2),(1,4),(2,3),(2,5),(3,4),(3,8)]:
            for n in range(2,16):
                for s in range(1,n):
                    if gcd(s,n)!=1:continue
                    args=(a,b,p,l,F(s,n))
                    t=old(*args)
                    assert t==ours(*args),(args,t,ours(*args))
                    assert t[1]<=t[2]
                    count+=1
                    flat+=int(t[1]==t[2])
                    neg+=int(l<0)
    print('Exact mean and both endpoints',count,'including flat',flat,'negative correlation',neg)
    assert flat and neg and count==2130
