"""Exact verification and finite challenges for the rich-circle estimate.

Python 3.10 or later, with assertions. No external dependencies.
"""
if not __debug__:
    raise SystemExit("Run this script with assertions enabled.")
from random import Random
from fractions import Fraction as F
from math import ceil

# Spherical tests, energies and polynomial certificates in Section 7.
D = 12
S = 1000000
M = 1362000
C = 6856430
coeffs = [(1, 0, 336265, 3415598), (1, 1, 332323, 68386), (1, 2, 94411, 131232), (1, 3, -5451, 100999), (1, 4, -27049, 8080), (1, 5, -45313, 53155), (2, 0, 1477918, -708130), (2, 1, -349033, -65840), (2, 2, 291672, -72543), (2, 3, -65540, -26120), (2, 4, 76514, 17646), (2, 5, -22488, 1436), (4, 0, -337062, -118421), (4, 1, 147476, -37418), (4, 2, -120392, 22953), (4, 3, 38340, 31511), (4, 4, -57315, -4126), (5, 0, -87687, 120284), (5, 1, -25313, -67832), (5, 2, 31701, 30955), (5, 3, 27819, -12388), (7, 0, 28679, 44391), (7, 1, 32028, -32980), (7, 2, -6800, 14928), (8, 0, 83002, -2848), (8, 1, -82844, 714), (8, 2, 33093, 18507), (10, 0, -78628, 18835), (10, 1, 26028, 3101), (11, 0, 12022, 32098)]
angular = [(2, 20, 446466), (3, 12, 559855), (4, 3, 264638), (5, 1, 799), (8, 1, 1149), (8, 20, 71106), (9, 20, 66746), (10, 20, 25431)]
radial = [(1, 59482), (2, 338549)]
triple = 6543228

from fractions import Fraction as Q
from math import comb, factorial, prod
from functools import cache
@cache
def jac(m,n):
    # coeff of t^k (t-1)^(n-k) in 4^n times Jacobi at 2t-1
    ans = []
    for k in range(n+1):
        d = 4**n*comb(n+m,n-k)
        a = Q(d * prod(2*n-2*l-1 for l in range(k)), 2**k*factorial(k))
        assert a.denominator == 1
        ans.append(a.numerator)
    return ans

def moments():
    # average of t^k, t = 1-z^2, over spherical area
    var=Q(0)
    lap=Q(0)
    for m,n,o,v in coeffs:
        w=[Q(0)]*(n+1)
        for k,a in enumerate(jac(m,n)):
            for j in range(k,n+1):
                w[j]+=Q(a*(-1)**(n-j)*comb(n-k,j-k),4**n)
        l=m+2*n
        for k,c in enumerate(w):
            assert (m+2*k)*(m+2*k+1)*c-l*(l+1)*c == (
                4*(k+1)*(k+1+m)*w[k+1] if k<n else 0)
        def mom(k):
            return Q(4**k, (2*k+1)*comb(2*k,k))
        norm=sum(x*y*mom(m+i+j) for i,x in enumerate(w) for j,y in enumerate(w))
        var+=Q((o*o+v*v)*2*l*(l+1),3*S*S)*norm
        lap+=Q((abs(o)+abs(v))*l*(l+1),S)*sum(map(abs,w))
    print('averaged energy',float(var),'Laplacian cap',float(lap))
    assert var < Q('18.596') and lap<120000
    p=Q('.96')
    energy=p*(p*Q('1.029')-(1-p)*Q('1.362')-Q(1,10**20))**2/Q('18.596')
    print('lower bound',float(energy))
    assert energy > Q('.04497')

def values(i,j):
    # Bernstein projective substitution p=i/(1+i), y=j/(1+j)
    H=(1+i)**2+i*i
    K=2*i+1
    g=2*i*(1+i)
    L=2*(2*H*(j+1)-K*(j-1))
    X=3*K*K*(j+1)-L
    Z=(K*K+2)*(j+1)-L
    t=X*X+3*Z*Z
    powers=[(1,0)]
    for m in range(D):
        u,v=powers[-1]
        powers.append((u*X-3*v*Z,u*Z+v*X))
    F=R=0
    for m,n,o,v in coeffs:
        A=sum(c*t**k*(t-L*L)**(n-k) for k,c in enumerate(jac(m,n)))
        A*=4**(D//2-n)*L**(D-m-2*n)
        Re,Im=powers[m]
        r=1 if m%3==2 else -1
        F+=o*A*(3*Im-r*Re)
        R+=v*A*3*(Re+r*Im)
    scale=2*4**(D//2)*L**D
    cos=[1,j-1]
    for k in range(2,11):
        cos.append(2*(j-1)*cos[-1]-(j+1)**2*cos[-2])
    H20=H**20
    Y10=(j+1)**10
    ang=sum(c*K**r*H**(20-r)*cos[l]*(j+1)**(10-l) for l,r,c in angular)
    out=[]
    for q in (0,1,2,4):
        b=sum(c*(48*(min(q,k)-k)+12*k*k-k**3) for k,c in radial)
        right=192*(1029000*H20*Y10+ang)
        right+=Y10*(b*g*(2*H-g)*H**18+16*triple*g*((3*q-6)*H*H+2*g*g)*H**17)
        out.append(48*(4*F+q*R)*Y10*H20-scale*right)
    for s in (1,-1):
        out.append((F+s*R)*H+scale*(M*H-s*C*g))
    return out

@cache
def inverse(m):
    # maps values at consecutive integers to m! times a polynomial's
    # Bernstein ordinates after the projective transform
    a=[]
    for j in range(m+1):
        poly=[1]
        for i in range(m+1):
            if i==j:continue
            poly=[s-i*t for s,t in zip([0]+poly,poly+[0])]
        a.append([c*(-1)**(m-j)*comb(m,j) for c in poly])
    return list(zip(*a))

def convert(row):
    m=len(row)-1
    ans=[]
    for k,r in enumerate(inverse(m)):
        a=sum(x*y for x,y in zip(row,r))
        b=comb(m,k)
        assert a%b==0
        ans.append(a//b)
    return ans
def split(row):
    # scaled by 2**(len(row)-1)
    x=list(row)
    l=[]
    r=[]
    while x:
        l.append(x[0]<<(len(x)-1))
        r.append(x[-1]<<(len(x)-1))
        x=[a+b for a,b in zip(x,x[1:])]
    r.reverse()
    return l,r

def positive(A,d=0):
    if all(all(x>=0 for x in row) for row in A):
        return 1,d
    if d>36:
        raise ValueError((d,min(map(min,A))))
    l,r=zip(*(split(row) for row in A))
    i,u=positive(list(zip(*l)),d+1)
    j,v=positive(list(zip(*r)),d+1)
    return i+j,max(u,v)

def check():
    assert (D,S,M,C)==(12,10**6,1362000,6856430)
    assert all(0<m<=D and 0<=n and m+2*n<=D and m%3 for m,n,_,_ in coeffs)
    assert len({(m,n) for m,n,_,_ in coeffs})==len(coeffs)
    assert all(1<=l<=10 and 0<=r<=20 and a>=0 for l,r,a in angular)
    assert all(h in [1,2] and b>=0 for h,b in radial) and triple>=0
    moments()
    W=[[values(i,j) for j in range(D+11)] for i in range(2*(D+20)+1)]
    for h in range(6):
        n,m=(D+10,2*(D+20)) if h<4 else (D+1,2*(D+1))
        A=[convert([v[h] for v in row[:n+1]]) for row in W[:m+1]]
        A=[convert(row) for row in zip(*A)]
        result=positive(list(zip(*A)))
        print('test',h,result)
        assert result==[(15,7),(14,7),(24,8),(19,11),(7,5),(8,6)][h]


# Independent check of the projective lift by literal evaluation of both
# cyclic arguments. Rational pairs represent x+y*i*sqrt(3).
def harmonics(a,b,d):
    X,Z=3*a-1,b-d
    t=X**2+3*Z**2
    ore=vrea=Q(0)
    for m,n,o,v in coeffs:
        u,w=Q(1),Q(0)
        for _ in range(m):
            u,w=X*u-3*Z*w,Z*u+X*w
        temp=Q(1)
        jacobi=Q(0)
        for k in range(n+1):
            jacobi+=temp*comb(n+m,n-k)*t**k*(t-1)**(n-k)
            temp*=(Q(n)-Q(1,2)-k)/(k+1)
        ore+=o*w*jacobi
        vrea+=v*u*jacobi
    return ore,vrea


def literal(i,j):
    a=Q(i,1+i)
    b=Q(j,1+j)
    H=1+a*a
    x=2*a/H
    h=(1-a*a)/H
    c=2*b-1
    d=2*(2-h*c)
    A,B=(1+x)/d,(1-x)/d
    D0=1-A-B
    O,V=harmonics(A,B,D0)
    O1,V1=harmonics(B,D0,A)
    assert harmonics(A,D0,B)==(-O,V)
    assert harmonics(B,A,D0)==(-O1,V1)
    f=O-O1
    r=V-V1
    cosine=[1,c]
    while len(cosine)<11:
        cosine.append(2*c*cosine[-1]-cosine[-2])
    ang=sum(a*h**k*cosine[m] for m,k,a in angular)
    L=d*H*(1+i)**2*(1+j)
    scale=2*4**6*L**12
    out=[]
    for q in (0,1,2,4):
        delta=Q(q,4)
        rd=Q(0)
        for k,weight in radial:
            t=Q(k,4)
            rd+=weight*(min(t,delta)-t+t*t-t**3/3)*(2*x-x*x)
        margin=(f+delta*r-1029000-ang-rd
                  -triple*((delta-Q(1,2))*x+x**3/6))
        out.append(192*scale*margin*(H*(1+i)**2)**20*(1+j)**10)
    for sign in (1,-1):
        out.append(scale*H*(1+i)**2*(f+sign*r+1362000-sign*6856430*x))
    return out


def angular_challenge():
    rng=Random(41318)
    for i,j in [(0,0),(0,1),(64,22),(1,0)]+[
            (rng.randrange(71),rng.randrange(28)) for _ in range(96)]:
        assert literal(i,j)==values(i,j)
    # Directly compare the ordered three-draw term on a heterogeneous grid.
    grid=[Q(i,11) for i in range(12)]+[Q(317,321)]
    def f(x): return x/2-x**3/6
    for a in grid:
        for b in grid:
            c=(a+b)/(1+a*b)
            assert c>=f(a)+f(b)+f(c)
            assert c-f(a)-f(b)-f(c)==((a+b)*(2+a*b)*(
                 (a-b)**2*(1+a*b+a*a*b*b)+a*b*(1-a*b)**2)/(6*(1+a*b)**3))
    print("100 literal six-way comparisons and 169 ordered triple tests passed")


def flip_checks():
    """Section 6. All slope changes in the periodic majorant and (ordered)
    minimum gap certificate, counting triples directly."""
    weights=[Q(x,1000) for x in [7,33,15,194,474,116]]
    step=[Q(x,100) for x in [3,14,23,51,78,83]]
    p=Q(".694")
    cuts={Q(0),p,Q(8)}
    for s in step:
        cuts.update(s*k for k in range(int(8/s)+1))
    for g in sorted(cuts):
        top=Q(".0005")+sum(w*min(g/s%2,2-g/s%2) for w,s in zip(weights,step))
        if g<=p:
            assert g<=top
        if g>=p:
            z=1/sum(g**k/factorial(k) for k in range(21))
            log_hi=sum(z**k/k for k in range(1,21))+z**21/(21*(1-z))
            assert log_hi<=top
            if g==8:
                assert log_hi<Q(".0005")
    assert Q(".0005")+sum(weights)/2==Q(".42")
    # Each selected lower bound adds one across all intervening gaps.
    n=64
    delta=[0]*(n+1)
    for i in range(n):
        for j in range(i+1,n):
            a,b=2*i+1,2*j+1
            e=2*n+a-b
            cut=min(j-1,max(i,(4*n*a+(a+b)*e)//(8*e)))
            for k in range(i+1,j):
                u,v=(k,j) if k<=cut else (i,k)
                delta[u]+=1
                delta[v]-=1
    margins=[100*sum(delta[:h])-35*h*(n-h)*(n-2) for h in range(1,n)]
    assert min(margins)==2090
    print(len(cuts),"periodic breakpoints, all 63 triple bounds passed")


def pow_up(x,exponent=133):
    """Upper bound x^(exponent/100) on [0,1], absolute error at most 1e-20."""
    lo,hi=0,10**20
    target=Q(x)**exponent
    while hi-lo>1:
        m=(lo+hi)//2
        if Q(m,10**20)**100>=target:
            hi=m
        else:
            lo=m
    return Q(hi,10**20)


def cuts():
    eps=Q(1,10**9)
    def lower(a):
        return (1-eps)*(1-pow_up(a)-pow_up(1-a))
    for beta,u,c in [(".04",".043","1.9"),(".144",".235","3.7"),
                     (".00056",".00049","1.3"),(".011",".010","3.2")]:
        beta,u,c=map(Q,(beta,u,c))
        assert lower(u)>=beta
        assert 1+2*pow_up(u)/lower(u)<=c*(1-2*eps)
    assert 2*lower(Q(".5"))>Q(".408")
    assert pow_up(Q(".2")/Q(".408"),33)<Q(".796")
    assert Q(".2")<Q(".408")/2
    assert 1+2*Q(".796")/Q(".408")<5*(1-2*eps)
    tau=Q(".00028")
    # Section 3, two substitutions in the small tail.
    def mul(x):return (1-eps)*(Q("1.33")*(1-x)-pow_up(x,33))
    assert Q("1.07")*mul(Q("10.01")*tau)>Q("1.25")
    assert Q(".794")*mul(Q("1.07")*tau)>1
    assert pow_up(Q(".794"))<Q(".74")
    assert Q(".75")*pow_up(Q(4,10**43),33)*101+80*Q(4,10**43)<Q(1,10**12)
    assert Q(".94")**33<Q(".14")
    # Polynomial for 9g(s)^2 via change to Bernstein basis.
    coeff=list(map(Q,[".14","-1","0","12.1824","-20.304","8.46"]))
    for l,h,floors in [(".14",".22",[26,18,12,8,6,6]),(".22",".8",[6,6,109,283,249,33])]:
        l,h=Q(l),Q(h)
        c=[sum(comb(j,i)*w*l**(j-i) for j,w in enumerate(coeff) if j>=i)*(h-l)**i
           for i in range(6)]
        a=[sum(Q(comb(i,j),comb(5,j))*c[j] for j in range(i+1)) for i in range(6)]
        assert [int(1000*x) for x in a]==floors and min(a)>0
    for y,a,B in [(".3",".235",".153"),(".5",".406",".1978")]:
        y,a,B=map(Q,(y,a,B))
        assert min(lower(a),(1-eps)*y-pow_up(a))>=B
    def sqrt_dn(t):
        from math import isqrt
        return Q(isqrt(int(t*10**24)),10**12)
    def small(q,e,r):
        return sqrt_dn((Q(".859")-q-r)/9)-e-Q(".415")*r
    assert small(Q(".3"),0,Q(".06"))>Q(".153")
    for y in map(Q,(".3",".5")):
        for e,r in [(0,0),(y/5,0),(y/5,y/5)]:
            px=min(Q(".153")+Q(".224")*(y-Q(".3"))-e,small(y,e,r))
            py=min(Q(".1978")-e,small(1-y,e,e-r))
            assert px+py>=Q(".112")+Q(".565")*(y-5*e)
            assert px+py>=(Q(".1129") if e else Q(".2859") if y==Q(".3") else Q(".3956"))
    assert Q(".51")**2*Q("3.96")>1 and 2*Q(".51")*Q("3.96")<5
    assert Q(".112")*Q(".565")*4*Q("3.96")>1
    print("Four central-window caps and six paired-cut vertices passed")


def budgets():
    """Check the affine bootstrap, including ceilings and final margins."""
    B=Q('3.02')
    L=22*10**26
    assert (B-3)*10**30>(9*L-6*B)
    assert (B-3)/(3*B)==Q(1,453)
    def exp_lo(x,n=160):
        return sum(Q(x)**j/factorial(j) for j in range(n+1))
    assert Q("1.08")/exp_lo(100)<Q(".32")*Q(4,10**43)
    assert exp_lo(7)>2*202
    for case in (1,2):
        if case==1:
            vals=(".02","1400","7.2e-6","2.94e-7","3.5e-5",
                  "4.39e-6","3.5e-5","2.86e-6",".0449","9",".21",
                  "101","5.5","3.6","1.15",".041",".173")
            bounds=(".019062",".036624",".036634")
            offset=9
            shifts=7
        else:
            vals=(".00028","2400","1.05e-5","1.21e-8","4.49e-4",
                  "5e-6","4.49e-4","4.92e-7",".265","3.7",".04",
                  "67.65","5.1","3.8","1.03",".002",".017")
            bounds=(".030335",".210887",".214686")
            offset=12
            shifts=40
        tau,P0,l1,l2,l3,b1,b2,b3,z,d,ell,cap,a,b,alpha,error,lb=map(Q,vals)
        assert b2==l3
        h1=ceil(Q(".90")/l1**2/b1**3)
        h2=ceil(Q(".90")/l2**2/b2**3)
        for lam,coefficient,n in [(l1,b1,h1),(l2,b2,h2)]:
            w=1/lam+12
            assert lam<=Q(".00002") and Q("1e-9")<coefficient
            assert Q(24,27)*w*w/n<(Q(".997")*coefficient)**3
            assert w<10**10 and n<10**29
        t=ceil(Q("1.55")/l3/b3)
        n3=ceil(Q("18.4")/b3)
        assert t<10**12 and n3<10**9
        assert (1+12*l3)*(Q("1.01")+t*Q(1,10**990))<Q("1.03")
        assert Q("1.03")/Q("1.55")+Q("6.12")/Q("18.4")<1
        exponent=1+Q("1.03")*(h1+h2+t*t*n3)
        assert exponent<Q("2.06e27")<L-5
        assert Q(1,shifts)+1<=alpha
        assert 280*alpha<exp_lo(offset)*error
        for (f,t0),top in zip([(0,0),(cap,0),(cap,cap/tau)],map(Q,bounds)):
            X=a*(f+Q("1.84"))-b*tau*t0
            V0=f+Q("2.5")*d+Q("5.52")+ell
            R=101-f+4*tau
            T=P0+t0
            cost=(Q(".055")*tau+Q("1e-9")+l1*(2*(f+Q("1.84"))+4*R)
                  +b1*(2*X+20*R)+l2*(T+V0)+l3*(V0+X+Q("8.4"))+b3*T)
            assert cost<top<5*z/6
            assert Q("8.055")*tau+Q("1e-9")+(4*l1+20*b1)*R<lb<ell
        R=Q(".35")*d
        delta=alpha*z+6*offset*tau+error
        assert R>Q(".42") and (R-Q(".42"))**2>2*R*delta
        assert alpha**2*R>2*delta
        print("Case",case,"code exponent",float(exponent))


    assert 4*(2*d+ell+4*Q(".92"))+Q("5.01")*(d+Q(".92"))<cap
    q=Q("8.25")*tau/600+2*tau+d/2+Q(".92")
    assert q<Q("2.771")
    central=Q(".5")-Q("6.04")*Q(".75")*pow_up(tau,33)
    assert central>Q(".19544")
    margin=(central*(101-cap)-Q("6.04")*80*tau-Q("3.52")*4*tau
            -Q("1.5")*Q("2.771")-Q(".51")*d-Q(".00004")*101-Q("1e-95"))
    assert margin>Q(".33")
    assert pow_up(Q("4.01e-16"),33)+Q("1e-990")<Q("1e-5")
    assert Q(".33")-Q("2e-22")*Q("1.01e18")>Q(".2")+Q("1e-20")*Q("1.01e18")
    assert Q(".2")<=Q("1.1")*Q(".19")
    assert Q("1e-20")/Q("2e26")>Q("1e-50")
    r=10**11
    h=101
    assert 2**100<10**31 and r%100==0 and 31*(r//100)+14<4*10**10
    assert 202*r<10**14 and L>9+10*r+1
    assert (h*r+1)**3<10**40<exp_lo(100)
    theta=Q(".00005")
    assert 100/(r*theta)+theta/2<Q(".0001")
    denom=Q("99.99")-Q(".0001")*202*Q("2.2")
    assert Q(".7")+Q(".0001")*7<Q(".01")*denom
    assert 101*Q(".50005")+Q(".0001")*202<Q(".51")*denom
    print("Retained tail margin",float(margin),"before true-bin selection")


checks = 0


def verify(x):
    global checks
    if not x:
        raise ArithmeticError("Certificate failed at check %d" % (checks + 1))
    checks += 1



def boundaries():
    # Integer ticks of length 1/4. The centered asymmetric displacement
    # sample has support -5/4,-1/4,3/4,3/4. Test exactly both outer orders,
    # both signs and locations including both nonsmooth points.
    shifts=(-5,-1,3,3)
    trials=0
    for a in range(-11,14,2):
        for b in range(-11,14,2):
            for j in range(-3,4):
                # u=a+j, d=b-j in ticks. Retain only contractions satisfying
                # a rational lower approximation to 6 exp(-|a-b|/4).
                u,d=a+j,b-j
                loss=max(a,b)-max(u,d)
                if loss>0 and loss*3**((abs(a-b)+3)//4)>6:
                    continue
                for sign in (1,-1):
                    for z in range(-13,14,3):
                        def psi(x):
                            return max(0,sign*(x-z))
                        def pair(x,y):
                            return sum(psi(x+s)+psi(y-s) for s in shifts)
                        def cost(x):
                            return (sum(max(0,abs(s)-abs(x-z)) for s in shifts)
                                    + F(48*int(sign*(x-z)>0),3**((abs(x-z)+3)//4)))
                        verify(pair(a,a)+pair(b,b)-2*pair(u,d)<=cost(a)+cost(b))
                        trials+=1
    # Dropping the displacement centering can defeat Jensen outright.
    verify(max(0,1-1) < max(0,1))
    print(trials,"exact path clipping tests")


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def apply(a, v):
    return [dot(row,v) for row in a]


def mul(a,b):
    cols = list(zip(*b))
    return [apply(cols,row) for row in a]


def solve(a,b):
    n=len(a)
    rows=[list(row)+[b[i]] for i,row in enumerate(a)]
    for j in range(n):
        pos=next(i for i in range(j,n) if rows[i][j])
        rows[j],rows[pos]=rows[pos],rows[j]
        scale=rows[j][j]
        rows[j]=[v/scale for v in rows[j]]
        for i in range(n):
            if i!=j:
                rows[i]=[u-rows[i][j]*v for u,v in zip(rows[i],rows[j])]
    return [row[-1] for row in rows]


def filter_trials():
    rng=Random(317230)
    ntests=0
    # Tiny irregular graphs with repeats deliberately much higher than in
    # the theorem. Exact finite computations check the unabsorbed η terms.
    for n in range(3,9):
        for _ in range(5):
            m=n+2
            e=[[int((i-j)%n in (0,1) or rng.randrange(3)==0)
                for j in range(n)] for i in range(m)]
            eq=list(zip(*e))
            mass=sum(map(sum,e))
            def normalize(matrix):
                return [[F(x,sum(row)) for x in row] for row in matrix]
            mu=[F(sum(row),mass) for row in eq]
            nu=[F(sum(row),mass) for row in e]
            A=normalize(e)
            K=mul(normalize(eq), A)
            K2=mul(K,K)
            K3=mul(K,K2)
            eta=max(K[i][i] for i in range(n))
            sub=mul(A,[[x if i!=j else 0 for j,x in enumerate(row)]
                       for i,row in enumerate(K)])
            for t in (2,5,9):
                M=t**3
                v=[F(rng.randrange(-11,12)) for _ in range(n)]
                m0=apply(A,v)
                B=[[x+F(int(i==j),M) for j,x in enumerate(row)]
                   for i,row in enumerate(K3)]
                f=solve(B,apply(K2,v))
                def sq(x): return [a*a for a in x]
                def bias(P):
                    return dot(nu,sq([u-w for u,w in zip(m0,apply(P,f))]))
                baseline=bias(mul(A,K))
                variance=dot(mu,sq(f))/M
                V=dot(mu,sq(v))
                verify((baseline+variance)**3*27*t**3<=4*V**3)
                verify(dot(mu,sq(f))<=t*t*V)
                verify(bias(sub)<=baseline+(2*eta*t+eta**2*t**2)*V)
                # Enumerate the accepted distribution instead of sampling.
                risk=0
                for weight,row,goal in zip(nu,sub,m0):
                    values=f+[F(0)]
                    probs=list(row)+[1-sum(row)]
                    avg=dot(values,probs)
                    verify(sum(probs)==1 and min(probs)>=0)
                    risk+=weight*((avg-goal)**2+
                                  (dot(sq(values),probs)-avg**2)/M)
                verify(risk<=bias(sub)+variance)
                ntests+=1
    print(ntests,"exact graph and sampling-risk checks")



def local_matrix(x,t):
    h=t+1
    def S(b):return sum(x**k for k in range(1-b,b,2))
    a,b,c,d=x**t,x**h,S(t),S(h)
    assert a*d-b*c==1 and d/a-c/b==1
    R=((-d/a-b*c,-d/b-b*d),(c/a+a*c,c/b+a*d))
    u,v=R[0]
    w,z=R[1]
    assert u*z-v*w==-1
    return R


def determinant(rows):
    a=[list(row) for row in rows]
    total=Q(1)
    for i in range(len(a)):
        k=next((k for k in range(i,len(a)) if a[k][i]),None)
        if k is None:return 0
        if k!=i:
            a[k],a[i]=a[i],a[k]
            total=-total
        pivot=a[i][i]
        total*=pivot
        a[i]=[x/pivot for x in a[i]]
        for k in range(i+1,len(a)):
            c=a[k][i]
            if c:
                a[k]=[x-c*y for x,y in zip(a[k],a[i])]
    return total


def four(xs,depth):
    # Test h=t+1 identity even at x=+1 or -1, then take a complete
    # independent sign orbit at four rational arguments. All numerical
    # relations lift to sign changes on this orbit by direct evaluation.
    from itertools import combinations,product
    for a in (Q(1),Q(-1),Q(-3,2),Q(17,3)):
        local_matrix(a,100)
    r=4
    letters=(1,2,-1,-2)
    patterns=[e for e in product(letters,repeat=r) if sum(e)==0]
    deck=list(product(*[(Q(x),Q(1,x)) for x in xs]))
    assert len(patterns)==36
    def candidate(k,I,nu,modified):
        x=deck[k]
        terms=[]
        for j in range(r):
            if j not in I:
                terms.append({b:x[j]**b for b in letters})
            elif not modified or (k+5*j+len(I))%3==0:
                terms.append({nu[I.index(j)]:Q(1)})
            else:
                # Mixed group signs. Orthogonalize the two negative rows
                # explicitly and test determinant equality across layers.
                f,g=local_matrix(x[j],1)
                ratio=dot(f,g)/dot(f,f)
                g=[v-u*ratio for u,v in zip(f,g)]
                assert dot(f,g)==0 and dot(f,f)*dot(g,g)==1
                terms.append(dict(zip([-1,-2],(f,g)[nu[I.index(j)]-1])))
        return [prod(m.get(b,Q(0)) for m,b in zip(terms,a)) for a in patterns]
    basis={}
    retained=[]
    skips=0
    for m in range(r+1):
        for I in combinations(range(r),m):
            for k in range(len(deck)):
                for nu in product([1,2],repeat=m):
                    row=candidate(k,I,nu,False)
                    for j in sorted(basis):
                        factor=row[j]
                        if factor:
                            row=[x-factor*y for x,y in zip(row,basis[j])]
                    pivot=next((j for j,x in enumerate(row) if x),None)
                    if pivot is None:
                        skips+=1
                        continue
                    basis[pivot]=[x/row[pivot] for x in row]
                    retained.append((k,I,nu))
                    if len(retained)==len(patterns):break
                if len(retained)==len(patterns):break
            if len(retained)==len(patterns):break
        if len(retained)==len(patterns):break
    assert len(retained)==36 and skips>0 and max(len(I) for _,I,_ in retained)==depth
    before=determinant([candidate(*args,False) for args in retained])
    after=determinant([candidate(*args,True) for args in retained])
    assert before and before==after
    print("36-row exact determinant with",skips,"earlier discarded rows passed")


if __name__=="__main__":
    check()
    angular_challenge()
    flip_checks()
    cuts()
    budgets()
    boundaries()
    filter_trials()
    four([2,3,5,7],1)
    four([2,2,2,2],2)
    print("All finite checks passed")
