# /// script
# requires-python = ">=3.10"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Single-setting Mellin residue and a cross-check of the non-cancellation factors."""
from flint import arb,acb,acb_series,ctx
import csv
ctx.prec=316
pi=arb.pi()
def band(s,z,j):
    assert s.real==arb(-.5) and z.real==arb(.5)
    c={1:arb(1),2:arb(1),3:16/(3*pi)}[j]
    # C(1)=0 and the expansion for n>=2. Even part uses n divisible by 2.
    even=acb(0);odd=acb(-c)
    if j!=2:
        K=115
        for k in range(1,K+1):
            a=arb(2*k).zeta()/4**k
            a*=(-2 if j==1 else 4*(3**(2*k-1)-3)/pi)
            w=s+2*k
            e=(acb(2)**(-w))*w.zeta()
            even+=a*e
            odd+=a*(w.zeta()-1-e)
        r=arb(9)/16
        err=12*r**(K+1)/(1-r)
        even+=acb(arb(0,err),arb(0,err))
        odd+=acb(arb(0,err),arb(0,err))
    # Independent partial sums for the same two series. Sharper rational
    # pointwise e(n) bounds for n>=2 follow directly from the cotangent
    # expansion with zeta(2k)<=2. For j=3 the linear term vanishes.
    N=2048
    calc=[acb(0),acb(0)]
    for n in range(1,N+1):
        t=arb(1)/(2*n)
        if n==1:C=arb(0)
        elif j==2:C=arb(n)
        elif j==1:C=pi/2*t.cot_pi()
        else:C=3*t.cot_pi()-(3*t).cot_pi()
        calc[n%2]+=(C-c*n)/acb(n)**z
    bound=60/arb(N).sqrt()
    assert abs(calc[0]-even)<bound and abs(calc[1]-odd)<bound
    return c,even,odd
def main():
    z=acb.zeta_zero(1);s=z-1
    deriv=acb_series([z,1]).zeta()[1]
    t=2**(-z)
    with open('residues.csv','w') as f:
        w=csv.writer(f);w.writerow(['power','setting','real','imaginary','absolute','argument'])
        for j in [1,2,3]:
            c,even,odd=band(s,z,j)
            aList=[('3/8',arb(3)/8),('star',(3-arb(5).sqrt())/2),('opposite',arb(0))]
            for label,a in aList:
                C=c*s.zeta()
                # Direct parity separation, then factored form independently.
                full=C+even+odd
                odds=((1-2*t)*C+odd)/(1-t)
                u=(1+a)**(-s)
                v=((2-2*a)**(-s)+(2+2*a)**(-s))/4
                h=((1-a)/(1+a))**(-s)
                v0=u*(full-odds)+v*odds
                W=t/2*((3-2*t)+(1-2*t)*h)
                assert abs(W)>arb(1)/4
                factored=u*(C*W+(1-t)*even+t/2*(h-1)*odd)/(1-t)
                assert (v0-factored).contains(0)
                if label=='opposite':
                    assert (v0-(2*t*C+even)).contains(0)
                R=pi**2*v0/(c*s*(s+1)*(s+2)*deriv)
                assert abs(R)>arb('1e-6') and abs(R).rad()<arb('1e-20')
                print(j,label,abs(R).str(17),flush=True)
                w.writerow([j,label,*[x.str(16,radius=False) for x in [R.real,R.imag,abs(R),R.arg()]]])
if __name__=='__main__':main()
