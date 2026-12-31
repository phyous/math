"""Bandwise dust ambiguity. Fixed-point interval arithmetic, standard Python."""
from decimal import Decimal, getcontext
from functools import cache
from itertools import permutations

getcontext().prec=62
S=10**28
# Measured spectra in thermodynamic nK. Targets below are proposals only.
A=10000
CASES=[
    ([95, 150, 220, 353], "0", "7.664818733378251",
     "4.89610671333 -5.41913045247 1.57350422318 -0.0504804840422",
     "1.2 15 1;2.2 15 1;1.58189096 25 -1;1.5254208 15 -1"),
    ([95, 150, 220, 353], "0.5", "13.6344296698888",
     "4.89610671333 -5.41913045247 1.57350422318 -0.0504804840422",
     "1.2 15 1;2.2 15 1;1.58189098 25 -1;1.52542075 15 -1"),
    ([95, 150, 220, 353], "5", "34.46460157187062",
     "1.43256118816 0 -0.470444824805 0.0378836366445",
     "1.2 15 1;2.2 25 1;1.73363427 15 -1"),
    ([70, 95, 150, 220, 353], "0", "1.3167939563451387",
     "18.8048120042 -27.2971179388 11.6022559411 -2.15599834859 0.0460483421027",
     "1.2 15 1;2.2 15 -1;1.9553255 25 1;1.83500425 15 1;1.38190049 18.4619284 -1"),
    ([70, 95, 150, 220, 353], "0.5", "9.891114332163571",
     "2.87303938716 0 -2.85300920922 1.01620123458 -0.0362314125192",
     "1.2 15 1;2.2 15 1;1.51425453 15 -1;1.56645822 25 -1"),
    ([70, 95, 150, 220, 353], "5", "27.763423345530363",
     "1.63274268638 0 -0.645210862153 0 0.0124681757721",
     "1.2 15 1;1.67286822 15 -1;2.2 25 1"),
    ([95, 150, 220, 270, 353], "0", "2.721448253234504",
     "15.3414883433 -29.0711478796 23.4099910877 -9.22357355642 0.543242004964",
     "1.2 15 1;2.0293116 25 1;1.85459093 15 1;2.2 15.7064995 -1;1.400983 19.4567885 -1"),
    ([95, 150, 220, 270, 353], "0.5", "12.492302478279353",
     "4.13098685936 -3.6991270339 0 0.660812085838 -0.0926719112973",
     "1.2 15 1;2.2 15 1;1.53327403 15 -1;1.59356026 25 -1"),
    ([95, 150, 220, 270, 353], "5", "34.46460157187062",
     "1.43256118816 0 -0.470444824805 0 0.0378836366445",
     "1.2 15 1;2.2 25 1;1.73363426 15 -1"),
]


class I:
    """Closed intervals with integer endpoints in units of 1/S."""
    __slots__=("l","h")
    def __init__(self, a, b=None):
        if b is None:
            v=Decimal(a)*S
            assert v==int(v)
            self.l=self.h=int(v)
        else:
            assert a<=b
            self.l,self.h=a,b

    def __neg__(self):
        return I(-self.h,-self.l)

    def __add__(self,v):
        return I(self.l+v.l,self.h+v.h)

    def __sub__(self,v):
        return self+-v

    def __mul__(self,v):
        a,b,c,d=self.l*v.l,self.l*v.h,self.h*v.l,self.h*v.h
        return I(min(a,b,c,d)//S,-(-max(a,b,c,d)//S))

    def __truediv__(self,v):
        assert v.l*v.h>0
        return self*I(S*S//v.h,-(-S*S//v.l))

    def mag(self):
        return max(-self.l,self.h)

    def mono(self,op):
        # Decimal.exp and Decimal.ln are correctly rounded at the
        # requested precision. Even one scale unit is ample here.
        a,b=Decimal(self.l)/S,Decimal(self.h)/S
        assert max(abs(a),abs(b))<20
        return I(int(op(a)*S)-2,int(op(b)*S)+2)

    def exp(self):
        return self.mono(Decimal.exp)

    def log(self):
        return self.mono(Decimal.ln)


one=I(1)
def total(xs):
    return sum(xs,I(0))


def determinant(matrix):
    n=len(matrix)
    val=I(0)
    for p in permutations(range(n)):
        odd=sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2
        t=I(-1 if odd else 1)
        for i,j in enumerate(p):
            t=t*matrix[i][j]
        val=val+t
    return val


H=I("6.62607015")/I("138.0649")  # GHz -> kelvin
A353=I(353)*H
@cache
def conv(nu):
    z=(I(nu)*H/I("2.7255")).exp()
    return I(nu**4)*z/((z-one)*(z-one))


@cache
def constants(nu):
    return (I(nu)/I(353)).log(),conv(353)/conv(nu)


def shape(nu,b,u):
    if nu==353:
        return one
    logratio,scale=constants(nu)
    return ((b+I(3))*logratio).exp()*((u*A353).exp()-one)/((u*I(nu)*H).exp()-one)*scale


def lower(nus,e,lams,pts):
    # Solve for a common CMB-like response and signed cloud amplitudes.
    # At zero-weight channels, check the required nuisance afterwards.
    atoms=[(I(b),one/I(t),int(s)) for b,t,s in (p.split() for p in pts.split(";"))]
    spec=[[shape(n,b,u)*I(s) for b,u,s in atoms] for n in nus]
    mat,rhs=[],[]
    for row,l in zip(spec,lams):
        if l.l!=0:
            mat.append(row+[I(-1)])
            rhs.append(-e if l.l>0 else e)
    mat.append([one]*len(atoms)+[I(0)])
    rhs.append(I(A))
    assert len(mat)==len(atoms)+1
    det=determinant(mat)
    xs=[]
    for j in range(len(mat)):
        num=determinant([r[:j]+[h]+r[j+1:] for r,h in zip(mat,rhs)])
        xs.append(num/det)
    assert all(x.l>0 for x in xs)
    for row,l in zip(spec,lams):
        if l.l==0:
            t=total(w*x for w,x in zip(row,xs))
            assert (t-xs[-1]).mag()<e.l
    if nus==[95,150,220,353] and e.l==0:
        print("signed nK",*[round(s*v.l/S,4) for v,(_,_,s) in zip(xs,atoms)])
        for n in (70,270):
            y=total(shape(n,b,u)*I(s)*x for (b,u,s),x in zip(atoms,xs))
            off=y-xs[-1]
            assert off.h<0 or off.l>0
            print("off-channel difference",n,round(off.l/S,5),"nK")
    return xs[-1].l


# Parameter box is affine in beta and reciprocal temperature.
M=2**24
@cache
def beta_part(n,i):
    r=constants(n)[0]
    return ((I("4.2")+I(i)/I(M))*r).exp()*constants(n)[1]


@cache
def temp_part(n,j):
    u=(one/I(25))+(one/I(15)-one/I(25))*(I(j)/I(M))
    return ((u*A353).exp()-one)/((u*I(n)*H).exp()-one)


def upper(nus,e,lams,goal):
    terms=[(n,l) for n,l in zip(nus,lams) if l.l]
    h=total(lams)
    assert h.l>0
    @cache
    def corner(i,j):
        return total(l*beta_part(n,i)*temp_part(n,j) if n!=353 else l for n,l in terms).mag()
    db,dt=0,0
    for n,l in terms:
        if n==353:
            continue
        amp=I(0,l.mag())*beta_part(n,0)*temp_part(n,M)
        r=constants(n)[0]
        db+=(amp*r*r).h
        # Normalized reciprocal-temperature second derivative bound.
        dt+=(amp*I("0.26")).h
    # Weighted sum of absolute channel errors, all in scaled integers.
    noise=e.h*sum(l.mag() for l in lams)
    boxes=[(0,M,0,M)]
    done=0
    while boxes:
        a,b,c,d=boxes.pop()
        db2,dt2=db*(b-a)**2,dt*(d-c)**2
        rem=-(-(db2+dt2)//(8*M*M))
        top=max(corner(i,j) for i in (a,b) for j in (c,d))+rem
        if A*top*S+noise<=goal*h.l:
            done+=1
        elif db2>dt2:
            m=(a+b)//2
            assert a<m<b
            boxes.extend([(a,m,c,d),(m,b,c,d)])
        else:
            m=(c+d)//2
            assert c<m<d
            boxes.extend([(a,b,c,m),(a,b,m,d)])
    return done


def run():
    for nus,err,target,weights,pts in CASES:
        e=I(err)
        lams=[I(x) for x in weights.split()]
        assert len(lams)==len(nus)
        low=lower(nus,e,lams,pts)
        high=I(target).h+I("0.0004").h
        count=upper(nus,e,lams,high)
        assert 0<high-low<I("0.0005").l
        print(nus,err,"enclosure x 1e-5 nK",low//(S//100000),-(-high//(S//100000)),count,"boxes",flush=True)


if __name__=="__main__":
    run()
