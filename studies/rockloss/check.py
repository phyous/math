"""Independent rational enclosures for the whole power-law interval.
No special functions or numerical optimizer used in the certificate.
"""
from fractions import Fraction as F
from math import prod, sqrt, pi


# C and interlacing c_1,...,c_(2n-1) as exact decimal rationals.
ROWS = """21.4745252878097971643 0.0161323207109781220039 0.120485128076362991305 1.12911072333662826238 7.04222654715929631153 85.9909797489219839478
29.4332329291560939802 0.00774472321326082266076 0.0420984449689714249743 0.239085207734829005265 0.937932212318481760765 4.99291276752079573435 20.684302572793661034 172.18405227980549314
37.5930999365208448083 0.00459998018316583548869 0.0213251777750598596707 0.0924820977649148409509 0.281675572015558211554 1.07029145841879293461 3.19002100610695548322 12.4727557700338674243 41.447644036775002392 284.607993969094367752
45.9225660116748537066 0.00306631860111532253193 0.0129891181447335188773 0.0479737553864785720377 0.124906486974166077099 0.385001989922438335824 0.95572714264146074997 2.90467868085653671646 7.29626548982255652078 23.5644975511131179474 68.670958990437096536 422.695586805942622644
54.394997284440453824 0.00219760458661607880137 0.00880421151142761447474 0.0293457145356964253797 0.0688880791797800018686 0.18434259576053317549 0.404455163029820848348 1.0481327149100307186 2.28427407310875401894 5.9707984530315203972 13.3604352127770711583 38.0322188462166958684 101.911168866314610646 586.22262131016686859
62.9912038752023996422 0.00165557975605494624851 0.00639317071320518657645 0.0198839140084254492033 0.0434496843842638198556 0.10520714373446479203 0.21126532576188080885 0.48853483482101274174 0.965677201404000162735 2.22118507707064450378 4.41018278556161687863 10.3462549109730397315 21.3330393403542300445 55.6482076443915222851 140.90695619002730036 775.088157315147223057""".splitlines()

# Lower endpoints in units of 10^-14. Width one such unit in each case.
FLOORS = [2822991637736, 543639941306, 104678879045,
          20156671675, 3881393292, 747416054]


def certify(row, floor):
    C,*c=map(F,row.split())
    n=(len(c)+1)//2
    assert C>0 and all(v>w for v,w in zip(c,[F(0)]+c))
    def slope(x,vals=c):
        # 20 times the log slope in x. Denominator strictly positive.
        return 9+sum((20 if j%2 else -20)*x/(x+r) for j,r in enumerate(vals))
    cf=list(map(float,c))
    grid=[F(1,100)*(1+F(99*i,1000))**2 for i in range(1001)]
    sign=[slope(float(x),cf)>0 for x in grid]
    # Floating-point guesses only. Exhaust the derivative degree bound
    # with exact rational brackets, including endpoint checks.
    assert grid[0]==F(1,100) and grid[-1]==100
    boxes=[(grid[0],grid[0])]
    for i in range(1000):
        if sign[i]==sign[i+1]:
            continue
        a,b=grid[i:i+2]
        right=slope(b)
        assert slope(a)*right<0
        for _ in range(65):
            x=(a+b)/2
            if slope(x)*right<0:
                a=x
            else:
                b=x
        boxes.append((a,b))
    boxes.append((grid[-1],grid[-1]))
    assert len(boxes)==2*n+1
    assert all(b<c for (_,b),(c,_) in zip(boxes,boxes[1:]))
    def pow20(a,b):
        rational=C*prod(a+r for r in c[1::2])/prod(b+r for r in c[::2])
        return a**9*rational**20
    lo,hi=F(floor,10**14),F(floor+1,10**14)
    for j,(a,b) in enumerate(boxes):
        left,right=(1+lo,1+hi) if j%2 else (1-hi,1-lo)
        assert left**20 < pow20(a,b) <= pow20(b,a) < right**20
    print(f"n={n}  {2*n+1} alternating extrema  minimax between {floor} and {floor+1} x 1e-14")
    return lo,hi


def implement(row,q0):
    C,*c=map(float,row.split())
    d=c[::2]
    r=[(C/q0)*prod(z-y for z in c[1::2])/prod(z-y for z in d if z!=y) for y in d]
    assert min(r)>0
    def g(x):
        return x*sum(v/(z-x*x) for z,v in zip(d,r))
    def root(a,b,t):
        for _ in range(65):
            x=(a+b)/2
            if g(x)<t:
                a=x
            else:
                b=x
        return (a+b)/2
    poles=list(map(sqrt,d))
    up=2*poles[-1]
    while g(up)<-1:
        up*=2
    a=[root(l,h,1) for l,h in zip([0.]+poles,poles)]
    b=[root(l,h,-1) for l,h in zip(poles,poles[1:]+[up])]
    m0=prod(a)/prod(b)
    w=[-prod(z-t for z in a)/(t*prod(z-t for z in b if z!=t)) for t in b]
    assert min(w)>0 and m0>0 and abs(m0+sum(w)-1)<1e-12
    def M(x):
        return m0+sum(weight*1j*x/(1j*x+rate) for rate,weight in zip(b,w))
    return M,m0,[(1/(2*pi*1.5*t),weight/m0) for t,weight in zip(b,w)]


def main():
    bounds=[certify(row,edge) for row,edge in zip(ROWS,FLOORS,strict=True)]
    for n,threshold in [(4,100),(6,1000),(7,10000),(8,100000)]:
        assert bounds[n-4][0]>F(1,threshold)>bounds[n-3][1]
    # A separate floating-point partial-fraction expansion and direct
    # evaluation of the mechanical model, including different Q0.
    for q0 in (5,20,100):
        for row,bound in zip(ROWS,bounds):
            M,m0,links=implement(row,q0)
            err=0.
            for i in range(2001):
                f=1.5*10**(i/1000-1)
                direct=1+sum(w*2j*pi*f*t/(1+2j*pi*f*t) for t,w in links)
                assert abs(direct-M(f/1.5)/m0)<1e-12
                err=max(err,abs(direct.imag/direct.real*q0/(f/1.5)**.1-1))
            assert abs(err-float(bound[1]))<1e-10
            if len(links)==6 and q0==20:
                print("six branch design, seconds and branch/equilibrium ratios")
                for t,w in links:
                    print(f" {t:.13g}  {w:.13g}")
        print("Q0",q0,"all synthesized positive models agree")


if __name__=="__main__":
    main()
