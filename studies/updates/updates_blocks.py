# /// script
# requires-python = ">=3.12"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Sharp two-duration witnesses for independent block losses, including W&J's examples."""
from fractions import Fraction as F
from itertools import product
from flint import arb, ctx
ctx.prec=180

def certificate(a,b,A,B,d,h,Ga,Gb,s,k):
    c=d/(1-A)
    e=h-(1-B)*c
    base=(Ga+s*c*d)/a
    alt=(Gb+s*h*h/(1-B))/b
    E=Gb-b*base+s*c*(h+e)
    R=A**(k-1)*B
    H=A**(k-1)/(1-R)
    Y=(A-1)*k*A**(k-1)/(1-R)**2
    opt=base+(E+s*e*e*H)/((k-1)*a+b)
    left=k*a*(E+s*e*e*H)-((k-1)*a+b)*s*e*e*Y
    right=k*a*(E+s*e*e*H)-((k-1)*a+b)*s*e*e*Y/A
    assert 0<A<1 and 0<B<1 and left<0<right and opt<base and opt<alt
    print('period',k,'best',opt,'~',float(opt),'constant',float(base),float(alt),'derivative signs',float(left/k),float(right/k))
    return opt

def direct(w,a,b,A,B,d,h,Ga,Gb,s):
    # Solve forward at block boundaries by a full-period fixed point.
    def go(y):
        area=0
        for bit in w:
            area+=(Gb if bit else Ga)+s*(h if bit else d)*y
            y=(h+B*y if bit else d+A*y)
        return y,area
    y=go(0)[0]/(1-A**w.count(0)*B**w.count(1))
    return go(y)[1]/(a*w.count(0)+b*w.count(1))

a,b=59,280
avg=(a,b,F(85,100),F(1,100),F(a),F(b),F(a*a,2),F(b*b,2),F(1))
s=arb(1)/50
ea,eb=(50*s).exp(),(121*s).exp()
d,h=(ea-1)/s,(eb-1)/s
expm=(50,121,ea*35/100,eb*2/100,d,h,d,h,s)
for data,k in [(avg,7),(expm,8)]:
    v=certificate(*data,k)
    num=0
    for n in range(1,12):
        for w in product((0,1),repeat=n):
            x=direct(w,*data)
            if len(w)==k and w.count(1)==1:
                if isinstance(x,arb):assert x.overlaps(v)
                else:assert x==v
            else:assert x>v
            num+=1
    print(num,'words checked')
