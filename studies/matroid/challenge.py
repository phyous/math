"""Independent finite check of all twelve adaptive rank intervals and the grid.

Python 3.11+, standard library. Constants in DATA are transcribed from Stage01
through Stage12 in field order
delta x rho s t0 p d m L v z a b kl y u remRate toll charge left right vBasis
gA xA lA cA gB xB lB cB.
Use --lean PATH_TO_SUBMISSION to check every field against a local source tree.
"""
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import comb
from pathlib import Path
import re
import sys

getcontext().prec = 80
RHO = F(122,256)
H = F(25,256)
TAU = F(35524,2**18)
K = 18
N = 64
DATA = """6427923/50000000 146303/100000 61/128 807/5000 8467/83860 24607/100000 14021391/10000000 115663/50000 3970867/6250000 5697/100000 135509/62500000 202619/10000000 345519/10000000 67319/250000 33829/25000 17762/100086031 3175481/4000000 4887211/10000000 1124863/10000000 0 8881/786432 7498511/50000000 0 0 0 0 13646297/5000000000 72460209/250000000 2956681/312500000 25953093/5000000000
4396199/20000000 24399/20000 61/128 10181/50000 2841/26546 5777/20000 62092381/50000000 274111/100000 39975727/50000000 1407/25000 923297/500000000 188939/10000000 35999/1000000 1855767/10000000 64853/50000 17762/98949263 37692129/50000000 4499787/10000000 1402581/10000000 8881/786432 8881/393216 9986879/50000000 13646297/5000000000 72460209/250000000 2956681/312500000 25953093/5000000000 23073467/5000000000 4546974739/10000000000 84902509/5000000000 41841627/5000000000
14903697/50000000 51279/50000 61/128 571/2500 2627/25720 30721/100000 118022359/100000000 150149/50000 4665229/5000000 1371/25000 401279/250000000 179443/10000000 370107/10000000 184241/1250000 34393/25000 17762/97812495 73034081/100000000 213743/500000 1345361/10000000 8881/393216 8881/262144 19717627/100000000 23073467/5000000000 4546974739/10000000000 84902509/5000000000 41841627/5000000000 12031509/2000000000 5617440759/10000000000 29277069/1250000000 1308853/125000000
731883/2000000 87347/100000 61/128 12263/50000 7109/75474 6327/20000 23018119/20000000 318341/100000 105266687/100000000 2667/50000 284831/200000000 17231/1000000 18887/500000 1250161/10000000 9157/6250 17762/96675727 71434663/100000000 164921/400000 248521/2000000 8881/262144 8881/196608 57881/312500 12031509/2000000000 5617440759/10000000000 29277069/1250000000 1308853/125000000 8874423/1250000000 6360529243/10000000000 18231967/625000000 29800523/2500000000
10629023/25000000 37657/50000 61/128 25763/100000 6359/74237 16061/50000 11356289/10000000 16579/5000 29097589/25000000 5197/100000 1286423/1000000000 166721/10000000 383713/10000000 551083/5000000 4846/3125 17762/95538959 70261169/100000000 4012317/10000000 142503/1250000 8881/196608 44405/786432 17186561/100000000 8874423/1250000000 6360529243/10000000000 18231967/625000000 29800523/2500000000 79608481/10000000000 3449382853/5000000000 344404557/10000000000 129460727/10000000000
9540557/20000000 65653/100000 61/128 5343/20000 5672/73285 32387/100000 56370647/50000000 170847/50000 126963337/100000000 1269/25000 1179489/1000000000 162239/10000000 194257/5000000 623/6250 81509/50000 17762/94402191 34678971/50000000 392753/1000000 523537/5000000 44405/786432 8881/131072 1989419/12500000 79608481/10000000000 3449382853/5000000000 344404557/10000000000 129460727/10000000000 86590813/10000000000 7300378061/10000000000 98399491/2500000000 13684757/1000000000
26126889/50000000 28899/50000 61/128 2747/10000 5061/72530 32531/100000 112297657/100000000 349643/100000 8567963/6250000 4971/100000 547621/500000000 158601/10000000 392413/10000000 918191/10000000 10649/6250 17762/93265423 8580201/12500000 48257/125000 964937/10000000 8881/131072 62167/786432 2951637/20000000 86590813/10000000000 7300378061/10000000000 98399491/2500000000 13684757/1000000000 92339/10000000 7606813523/10000000000 440120913/10000000000 14222859/1000000000
7031763/12500000 51333/100000 61/128 28081/100000 1508/23973 6521/20000 2801761/2500000 22251/6250 146821891/100000000 2441/50000 1027879/1000000000 77783/5000000 197833/5000000 171527/2000000 88613/50000 17762/92128655 1701547/2500000 761309/2000000 892863/10000000 62167/786432 8881/98304 6860933/50000000 92339/10000000 7606813523/10000000000 440120913/10000000000 14222859/1000000000 97129833/10000000000 7844694803/10000000000 121131647/2500000000 9135937/625000000
14942369/25000000 45967/100000 61/128 5717/20000 4054/71415 32639/100000 13995777/12500000 180609/50000 488189/312500 961/20000 38933/40000000 4783/312500 99591/2500000 809671/10000000 18363/10000 17762/90991887 1689591/2500000 3762113/10000000 829433/10000000 8881/98304 26643/262144 511841/4000000 97129833/10000000000 7844694803/10000000000 121131647/2500000000 9135937/625000000 101163083/10000000000 125497409/156250000 527203513/10000000000 37268681/2500000000
62868107/100000000 41463/100000 61/128 14503/50000 1821/35497 4081/12500 22387729/20000000 365517/100000 165329481/100000000 2369/50000 23213/25000000 150963/10000000 400629/10000000 770943/10000000 189647/100000 17762/89855119 67184071/100000000 3725079/10000000 386703/5000000 26643/262144 44405/393216 1196861/10000000 101163083/10000000000 125497409/156250000 527203513/10000000000 37268681/2500000000 104586927/10000000000 409028649/500000000 568438439/10000000000 75598929/5000000000
65593277/100000000 37667/100000 61/128 29359/100000 3284/70641 32643/100000 111953961/100000000 369101/100000 174090203/100000000 2341/50000 445751/500000000 74573/5000000 25161/625000 184847/2500000 48833/25000 17762/88718351 13369829/20000000 3694101/10000000 723707/10000000 44405/393216 97691/786432 2806833/25000000 104586927/10000000000 409028649/500000000 568438439/10000000000 75598929/5000000000 6719603/625000000 829976991/1000000000 608403567/10000000000 152739807/10000000000
13598647/20000000 8611/25000 61/128 14829/50000 2971/70342 32629/100000 111996859/100000000 372113/100000 91274959/50000000 579/12500 430283/500000000 29529/2000000 80837/2000000 713301/10000000 100361/50000 17762/87581583 16641369/25000000 366791/1000000 1087/16000 97691/786432 8881/65536 10560777/100000000 6719603/625000000 829976991/1000000000 608403567/10000000000 152739807/10000000000 55014999/5000000000 8395854389/10000000000 161809931/2500000000 3846021/250000000"""


def rows():
    R = [list(map(F,line.split())) for line in DATA.splitlines()]
    assert len(R)==12 and all(len(r)==30 for r in R), "stage count"
    if len(sys.argv)==3 and sys.argv[1]=="--lean":
        keys='δ0 x0 e0 s0 t0 p0 d0 m0 L0 v0 z0 a1 b1 l1 y0 u0 rate toll charge left right vBasis gA xA lA cA gB xB lB cB'.split()
        for i,row in enumerate(R,1):
            path = Path(sys.argv[2])/"Sampled"/f"Stage{i:02}.lean"
            fields = dict(re.findall(r"def (\w+) : ℚ := ([-0-9/]+)\n", path.read_text()))
            assert row == [F(fields[k]) for k in keys], "mismatched Lean source"
        print("matched all 360 stage fields")
    return R


def directed(x, fn, upper=False):
    # Decimal.exp and Decimal.ln are correctly rounded and monotone. Enclose
    # the rational argument before evaluating either transcendental.
    z = Decimal(x.numerator)/x.denominator
    if upper:
        return F(fn(z.next_plus()).next_plus())
    return F(fn(z.next_minus()).next_minus())


def exp(x, upper=False):
    return directed(x,Decimal.exp,upper)


def log(x, upper=False):
    return directed(x,Decimal.ln,upper)


def advance(row, left, prev):
    dt,x,r,s,t,p,d,m,L,v,z,a,b,kl,y,u,rem,om,ch,l,rgt,vb = row[:22]
    assert r==RHO and l==left and l<rgt<=TAU, "law or interval mismatch"
    assert row[22:26]==prev, "stage state reset"
    assert all(z>0 for z in row[:19]) and 0<p<1 and 0<s<1 and max(dt,v)<=1, "domain"
    assert s+(1-s)*t==p and exp(d,True)*p<=1, "tilted law"
    assert exp(-L*d,True)*p<=t and exp(-m*d,True)<=K*z, "score multipliers"
    assert exp(-x*d,True)<=dt<=1 and exp(-y*d,True)<=vb, "basis discount"
    kl_hi = r*log(r/s,True)+(1-r)*log((1-r)/(1-s),True)
    assert kl_hi<=kl, "likelihood change"
    C = (1+dt)*z/v
    assert 1+C*r<=exp(a), "untested site cost"
    assert 1+C*s/p+v*(s/p-s)<=exp(a+b), "projected trace cost"
    assert 1-s<=rem*exp(a+b), "forced omission probability"
    assert 1+rem*rem<=exp(om), "empty outcome"
    assert 1+rem*vb<=exp(ch), "adaptive basis cost"

    # Perform the 64 individual growth steps, checking mesh admissibility
    # at each step. No closed-form attenuation identity is used.
    cap=K+x
    g=r*(1-m/K)-(a+b+kl+ch*rgt)/d
    rhs=[g,cap,L,om/d]
    current=prev.copy()
    c=N*(2-l-rgt)
    diff=rgt-l
    t=l
    for j in range(1,N+1):
        new=l+2*diff*(1-l)*j/(c+diff*j)
        assert new>t and new-t>=u*(1-new), "fractional mesh decrement"
        current=[(L*q+u*gain)/(L+u*(cap+y)) for q,gain in zip(current,rhs)]
        t=new
    assert t==rgt, "mesh endpoint"
    nxt=row[26:]
    costs=[actual-declared for actual,declared in zip(current,nxt)]
    assert costs[0]>=0 and max(costs[1:])<=0, "staged rank recurrence"
    return nxt, min(map(abs,costs))


def box(R):
    prev = [F(0)]*4
    t=F(0)
    slacks=[]
    for row in R:
        prev, slack = advance(row,t,prev)
        t=row[20]
        slacks.append(slack)
    assert t==TAU and prev[0]<=prev[-1], "singleton fallback"
    print("verified 768 steps and 48 directed endpoint roundings; minimum endpoint slack",float(min(slacks)))
    return prev



def power_interval(theta):
    scale=10**60
    u=scale*theta
    a=u.numerator//u.denominator
    b=a+1
    for _ in range(25):
        a,b=a*a//scale,(b*b+scale-1)//scale
    return F(a,scale),F(b,scale)


def grid(prev, target=2445):
    G,X,Y,O=prev
    f=(1-TAU)/4
    boost=F(725810441,10**9)
    cap=F(37,2)
    gamma=F(30305953,500000000)
    toll=F(433217,625000)/(4*F(1022390969,500000000))
    scale=F(1426172291,10**9)
    f0=boost/cap
    assert f*G>=f0*gamma and f*X<=boost/4, "payoff coefficients"
    assert f*Y<=f0*scale/4 and f*O<=f0*toll, "spill and toll coefficients"
    r1=F(681,1000)
    q1=(1-H)*r1/(H+(1-H)*r1)
    b=(1-RHO)/(r1-RHO)*r1*q1**(K-1)
    assert b*scale<=4*gamma*F(835779,10**6), "raised density loss"
    assert max(F(comb(n-n//10,K),comb(n,K)) for n in range(K,180))<F(151,1000), "rounded selector"
    assert (1-F(1,10)+F(1,10*(2*180-17)))**18<F(151,1000), "large pool"
    peer=(1-RHO)*TAU*boost/4+RHO/K*(F(9,5)*boost/4+F(151,1000))
    theta=F(17179871337,17179869184)
    phases=2**25
    P=F(212245,2)
    assert 4*f0*toll*theta<=P*(theta-1), "maximum branch"
    low,high=power_interval(theta)
    assert low>F(6701,100), "dyadic phase anchor"

    def rate(B):
        beta=1-1/B
        A=f0*gamma-peer/(B-1)
        assert A>=f0*scale*b/4>0, "candidate surplus"
        return (1-H)*A*beta*(beta/(theta-1)-P)/phases

    assert rate(F(67))>F(1,target), "competitive denominator"
    print("B =",float(low), "reciprocal at 67 =",float(1/rate(F(67))))
    print("actual reciprocal in",int(10**25/rate(high)),int(10**25/rate(low))+1, "times 10^-25")
    assert rate(high)<F(1,target-1), "adjacent denominator control"



def controls(R, state):
    for i,j,shift,reason in [
            (11,26,F(1,10**7),"staged rank recurrence"),
            (7,15,F(1,10**9),"fractional mesh decrement"),
            (1,11,-F(1,10**5),"site cost"),
            (5,17,-F(1,100),"empty outcome"),
            (9,18,-F(1,1000),"adaptive basis cost")]:
        row=R[i].copy()
        row[j]+=shift
        try:
            advance(row,row[19],row[22:26])
        except AssertionError as exc:
            assert reason in str(exc), "wrong rejection"
        else:
            raise AssertionError("missed "+reason)
    try:
        grid(state,2444)
    except AssertionError as exc:
        assert "competitive denominator" in str(exc)
    else:
        raise AssertionError("missed stronger guarantee")
    print("six false variants rejected at intended guards")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    data=rows()
    result=box(data)
    grid(result)
    controls(data,result)
