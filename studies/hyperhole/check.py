"""Validated zero-energy integration. Entire certificate uses integer arithmetic."""
from fractions import Fraction as F

S=10**64
N=156
ZERO=(0,0)
ONE=(S,S)
# h interval in units of 10^-11
cases=[(F(1,4),"Neumann",51586390908),
       (F(1,4),"Dirichlet",33632298858),
       (F(975,4096),"Neumann",53743314332),
       (F(975,4096),"Dirichlet",33716487579)]


def mag(x):
    return max(abs(x[0]),abs(x[1]))


def scale(x,y,d=1):
    if y<0:
        return scale((-x[1],-x[0]),-y,d)
    return (x[0]*y//d,-(-x[1]*y//d))


def add(*args):
    return (sum(q[0] for q in args),sum(q[1] for q in args))


def coef(f):
    return f.numerator,f.denominator


def combine(a,b,c,x,y,z):
    return add(scale(x,*coef(a)),scale(y,*coef(b)),scale(z,*coef(c)))


def solve(h,lam):
    # z=0 is the horizon, z=1 conformal infinity.
    a,b,c=3*h-1,2-3*h,h-1
    v=1-h
    z=F(0)
    value,slope=ONE,ZERO
    count=0
    positive=True
    while z<1:
        d0=z*(a+z*(b+c*z))
        d1,d2=a+2*b*z+3*c*z*z,b+3*c*z
        v0=lam-v+v*z
        step=F(1)
        while True:
            if not z:
                check=2*step*(abs(v0)+abs(b))+4*step**2*(v+abs(c))<=a
            else:
                check=(2*step*abs(d1)+4*step**2*(abs(v0)+abs(d2))
                       +8*step**3*(v+abs(c))<=d0)
            if check and z+step<=1:
                break
            step/=2
        coeff=[value]
        if not z:
            for j in range(N):
                A=step*(v0-b*j*(j+1))/(a*(j+1)**2)
                B=step**2*(v-c*(j-1)*(j+1))/(a*(j+1)**2)
                coeff.append(combine(A,B,F(0),coeff[j],coeff[j-1] if j else ZERO,ZERO))
        else:
            coeff.append(scale(slope,*coef(step)))
            for j in range(N-1):
                den=d0*(j+2)*(j+1)
                A=-step*d1*(j+1)**2/den
                B=step**2*(v0-d2*j*(j+1))/den
                C=step**3*(v-c*(j-1)*(j+1))/den
                coeff.append(combine(A,B,C,coeff[j+1],coeff[j],coeff[j-1] if j else ZERO))
        # |coeff_j| <= M*2^(-j) by the step-size test.
        M=max(mag(coeff[0]),2*mag(coeff[1]))
        tail=(M+2**N-1)//(2**N)
        dtail=tail*(N+2)
        end=add(*coeff,(-tail,tail))
        deriv=[scale(x,i) for i,x in enumerate(coeff) if i]
        next_slope=scale(add(*deriv,(-dtail,dtail)),*coef(1/step))
        # Global polynomial lower enclosure, or decreasing with positive end.
        lower=value[0]+sum(min(t[0],0) for t in coeff[1:])-tail
        dec=deriv[0][1]+sum(max(t[1],0) for t in deriv[1:])+dtail<0
        positive &= lower>0 or (dec and end[0]>0)
        value,slope=end,next_slope
        z+=step
        count+=1
        assert count<200
    return value,slope,positive,count


def main():
    bounds=[(38120563373,38120563376),(773275219,773275222),
            (41761071825,41761071828),(989791542,989791545)]
    for (lam,bc,r),(left,right) in zip(cases,bounds,strict=True):
        for i in (0,1):
            h=F(r+i,10**11)
            assert F(left,10**11)**2 < (3*h-1)**2/(4*h) < F(right,10**11)**2
            val,der,pos,count=solve(h,lam)
            test=val if bc=="Dirichlet" else der
            if i:
                assert pos and test[0]>0
            else:
                assert test[1]<0
                if bc=="Neumann":
                    assert pos
            assert (test[1]-test[0])*10**22<S
            print(lam,bc,f"h={float(h):.11f}  sign probe {test[0]/S:+.6g}",count,"steps")
    assert F(4929,100)<F(bounds[0][0],bounds[1][1])<F(bounds[0][1],bounds[1][0])<F(4931,100)
    # Independent simple exclusion: the constant radial trial has
    # Q=lambda+(h-1)/2 after logarithmic horizon cutoffs.
    assert F(1,4)+(F(49,100)-1)/2==-F(1,200)
    assert F(1,4)+F(3,4)-1==0


if __name__=="__main__":
    main()
