# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certify the two-frequency optimum, then exhibit near-attaining finite sources."""
from flint import ctx,arb
from fractions import Fraction as F
import csv
ctx.prec=300
def D(y):return 1+y+y*y+y**3
def A(y):return 1+2*y+3*y*y
def m(y,j):return y**j/(1-y**j)
def I(y):return y*A(y)/D(y)
def Iprime(y):
    return ((1+4*y+9*y**2)*D(y)-A(y)**2*y)/D(y)**2
def zero(f,a,b):
    # All function evaluations use balls including when one variable
    # is already an interval. Only strict directed tests matter.
    lo,hi=arb(a),arb(b)
    p=f(lo);q=f(hi)
    assert p*q<0
    for j in range(218):
        mid=(lo+hi)/2
        if p*f(mid)>0:lo=mid
        elif q*f(mid)>0:hi=mid
        else:break
    assert hi-lo<arb('1e-58')
    return lo.union(hi)
def numbers():
    v=zero(lambda t:1+4*t-2*t*t-4*t**3-3*t**4,'.7','.8')
    a=D(v)/A(v)
    u=zero(lambda t:a*Iprime(t)-1,'.2','.3')
    b=(u-a*I(u))/2
    # The upper residual is nonpositive before adding b. The lower
    # residual bound is a concave quadratic after removing its double zero.
    assert 0<u<v<1 and 0<a<1 and b>0
    assert 2*b-1+a*I(arb(1))>0
    assert I(u)>arb('.02')
    # Small hot component in the extremizing construction is positive.
    assert (I(u)-arb('.02'))/I(v)*m(v,1)-m(u,1)>0
    assert I(u)<I(v)
    assert b+arb('.01')*a<(arb('.1')-arb(4)/99)/2
    return a,b,u,v
def rational(x,k=18):
    return F(x.str(k,radius=False))
def example(U,V,T,err):
    # A = (1-lambda) at U, lambda at T. B = t at V, rest at 0.
    # Solve differences in m_1, I for exact overlap at tolerance err.
    t0=(I(U)-10*err)/I(V);t1=(I(T)-I(U))/I(V)
    hot=(2*err-m(U,1)+t0*m(V,1))/(m(T,1)-m(U,1)-t1*m(V,1))
    t=t0+t1*hot
    assert 0<hot<1 and 0<t<1
    A=lambda j:(1-hot)*m(U,j)+hot*m(T,j)
    B=lambda j:t*m(V,j)
    assert A(1)-B(1)==2*err and A(4)-B(4)==-2*err
    x=(1-hot)*U+hot*T;y=t*V
    return hot,t,x,y,(x-y)/2
if __name__=='__main__':
    a,b,u,v=numbers()
    for name,x in zip(['slope','intercept','first','second','cost at 0.001','cost at 0.002'],[a,b,u,v,b+a/200,b+a/100]):
        print(name,x.str(24))
    U=rational(u);V=rational(v)
    with open('pair.csv','w') as f:
        w=csv.writer(f);w.writerow('noise u v hot_y hot_prob v_prob click_A click_B lower'.split())
        for delta in [F(0),F(1,1000),F(1,500)]:
            for k in [2,3,5,8,11]:
                T=1-F(1,10**k)
                res=example(U,V,T,delta)
                w.writerow([str(delta),str(U),str(V),str(T),*[str(r) for r in res]])
            true=b+5*a*delta.numerator/delta.denominator
            gap=true-arb(res[-1].numerator)/res[-1].denominator
            assert 0<gap<arb('1e-10')
            print('noise',delta,'example gap',gap.str(7))
