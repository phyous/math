"""Independent arithmetic and finite controls for the 1/2445 matroid prophet bound.
The Lean package proves the theorem. These checks replay the exact scalar certificate
and exercise the local inequality on all matroids on five elements.
"""
from fractions import Fraction as Q
from math import comb, factorial

# Columns p s m x y d L delta z v a b ell rem zeta eta omega G X Y O.
# The integer denominators are powers of ten in the same order.
SCALE = (5,5,5,5,5, 8,8,8,9,5, 7,7,7,8,8,7,7, 10,10,10,10)
DATA = """
24607 16140 231326 146303 135316 140213910 63533872 12855846 2168144 5697 202619 345519 2692760 79387025 14997022 1124863 4887211 27292594 2898408360 94613792 51906186
28885 20362 274111 121995 129706 124184762 79951454 21980995 1846594 5628 188939 359990 1855767 75384258 19973758 1402581 4499787 46146934 4546974739 169805018 83683254
30721 22840 300298 102558 137572 118022359 93304580 29807394 1605116 5484 179443 370107 1473928 73034081 19717627 1345361 4274860 60157545 5617440759 234216552 104708240
31635 24526 318341 87347 146512 115090595 105266687 36594150 1424155 5334 172310 377740 1250161 71434663 18521920 1242605 4123025 70995384 6360529243 291711472 119202092
32122 25763 331580 75314 155072 113562890 116390356 42516092 1286423 5197 166721 383713 1102166 70261169 17186561 1140024 4012317 79608481 6898765706 344404557 129460727
32387 26715 341694 65653 163018 112741294 126963337 47702785 1179489 5076 162239 388514 996800 69357942 15915352 1047074 3927530 86590813 7300378061 393597964 136847570
32531 27470 349643 57798 170384 112297657 137087408 52253778 1095242 4971 158601 392413 918191 68641608 14758185 964937 3860560 92339000 7606813523 440120913 142228590
32605 28081 356016 51333 177226 112070440 146821891 56254104 1027879 4882 155566 395666 857635 68061880 13721866 892863 3806545 97129833 7844694803 484526588 146174992
32639 28585 361218 45967 183630 111966216 156220480 59769476 973325 4805 153056 398364 809671 67583640 12796025 829433 3762113 101163083 8031834176 527203513 149074724
32648 29006 365517 41463 189647 111938645 165329481 62868107 928520 4738 150963 400629 770943 67184071 11968610 773406 3725079 104586927 8180572980 568438439 151197858
32643 29359 369101 37667 195332 111953961 174090203 65593277 891502 4682 149146 402576 739388 66849145 11227332 723707 3694101 107513648 8299769910 608403567 152739807
32629 29658 372113 34444 200722 111996859 182549918 67993235 860566 4632 147645 404185 713301 66565476 10560777 679375 3667910 110029998 8395854389 647239724 153840840
"""

K, SUB, RATE = 18, 64, Q(35524, 2**18)
DENS, SAMPLE, RISE = Q(122,256), Q(25,256), Q(681,1000)
NUM, LARGE, SMALL = 2445, Q(244463024,100000), Q(244463025,100000)
PHASES = 2**25
BRANCH = 212245
HAS = Q(4885937721668393039213,14358196187997520527360000)


def exp_lo(x):
    assert x >= 0
    return sum(x**j / factorial(j) for j in range(36))


def logs(x):
    assert x >= 1
    u = (x-1)/(x+1)
    lo = sum(2*u**j/j for j in range(1,96,2))
    return lo, lo + 2*u**97/(97*(1-u*u))


def phase_bound(theta_step, base, sample, slots, available):
    partial = sum(comb(PHASES,j)*theta_step**j for j in range(46))
    assert partial > base, 'base lower endpoint'
    beta = 1-Q(1,base)
    return (1-sample)*available*beta*(beta/theta_step-slots)/PHASES


def old():
    # skudo492 publication, equations (10)–(14), with B lowered to 96.
    rho = Q(115,256)
    h = Q(27,256)
    t = Q(9,64)
    slope = (1-t)/4 * Q(43,1000)
    cap = Q(371,20)
    price = slope*cap*((1-rho)*t+Q(14,5)*rho/K)+Q(52023,10**6)*rho/K
    available = slope*Q(226,1000)-price/95
    ans = phase_bound(Q(2337,2**34),96,h,142000,available)
    assert ans == HAS, 'predecessor exact rational'
    def actual(B):
        beta=1-1/B
        a=slope*Q(226,1000)-price/(B-1)
        return (1-h)*a*beta*(beta*2**34/2337-142000)/PHASES
    step=Q(2337,2**34)
    lower=sum(comb(PHASES,j)*step**j for j in range(80))
    next_term=comb(PHASES,80)*step**80
    upper=lower+next_term/(1-PHASES*step/81)
    assert Q(29386231506625,10**10)<1/actual(upper)<1/actual(lower)<Q(29386231506626,10**10), 'predecessor grid'
    assert Q(1,NUM)>Q(6,5)*actual(upper), 'gain over predecessor grid'
    return ans


def parse():
    data = []
    for line in DATA.strip().splitlines():
        z = list(map(int,line.split()))
        assert len(z)==len(SCALE)
        data.append([Q(x,10**e) for x,e in zip(z,SCALE)])
    assert len(data) == 12
    return data


def stages():
    data = parse()
    prev = (Q(0),)*4
    for i, row in enumerate(data):
        p,s,m,x,y,d,L,delta,z,v,a,b,ell,rem,zeta,eta,omega,*coeff = row
        assert 0 < s < p < 1 and 0 < delta <= 1 and 0 < v <= 1
        assert all(u > 0 for u in row)
        assert d <= logs(1/p)[0], 'positive likelihood'
        assert exp_lo(x*d)*delta >= 1, 'skip weight'
        assert exp_lo(m*d)*K*z >= 1, 'multiplicity weight'
        assert exp_lo(L*d)*(p-s) >= (1-s)*p, 'negative likelihood'
        assert exp_lo(y*d)*zeta >= 1, 'adaptive basis tilt'
        assert exp_lo(a) >= 1+(1+delta)*z*DENS/v
        w = 1 + (s/p-s)*v + (1+delta)*z*s/(v*p)
        assert exp_lo(a+b) >= w, 'projected trace cost'
        assert rem*exp_lo(a+b) >= 1-s, 'forced absent probability'
        assert exp_lo(eta) >= 1+zeta*rem, 'sum over possible bases'
        assert exp_lo(omega) >= 1+rem**2, 'empty outcome'
        kl = DENS*logs(DENS/s)[1]-(1-DENS)*logs((1-s)/(1-DENS))[0]
        assert ell >= kl, 'entropy'
        left, right = RATE*i/len(data), RATE*(i+1)/len(data)
        c = SUB*(2-left-right)
        width = right-left
        u = 2*width/(c-width)
        mesh = [left+2*width*(1-left)*j/(c+width*j) for j in range(SUB+1)]
        assert mesh[0] == left and mesh[-1] == right, 'interval endpoints'
        for j in range(SUB):
            assert mesh[j+1]-mesh[j] >= u*(1-mesh[j+1]), 'growth coefficient'
        gain = DENS*(1-m/K)-(a+b+ell+eta*right)/d
        cap = K+x+y
        disc = (L/(L+u*cap))**SUB
        updated = [disc*A+(1-disc)*B/cap
                   for A,B in zip(prev,[gain,K+x,L,omega/d])]
        G,X,Y,O=coeff
        assert G <= updated[0] and all(j >= l for j,l in zip(coeff[1:],updated[1:])), 'stage rounding'
        prev = coeff
    assert O >= G, 'zero or one candidate'
    return prev


def prices():
    worst = (Q(0), 0)
    for n in range(18,180):
        m = n//10
        if n-m >= K:
            worst=max(worst, (Q(comb(n-m,K),comb(n,K)),n))
    assert worst[1]==119 and worst[0] <= Q(151,1000), 'integer insertion'
    assert Q(9003,10000)**K <= Q(151,1000)
    assert Q(1,10)-Q(1,10*343)>=Q(997,10000)
    return worst


def arithmetic():
    G,X,Y,O = stages()
    f=(1-RATE)/4
    # Rescaling used by the unchanged final accounting in the Lean proof.
    V0=Q(37,2)
    boost=Q(725810441,10**9)
    gamma=Q(30305953,500000000)
    l0=Q(1426172291,10**9)
    toll=Q(433217,625000)/(4*Q(1022390969,500000000))
    assert boost*gamma/V0 <= f*G
    assert boost/4 >= f*X and boost*l0/(4*V0) >= f*Y and boost*toll/V0 >= f*O
    gain=boost*gamma/V0
    cost=boost/4*((1-DENS)*RATE+Q(9,5)*DENS/K)+Q(151,1000)*DENS/K
    avail=gain-cost/66
    q=SAMPLE/(SAMPLE+(1-SAMPLE)*RISE)
    hold=(1-RISE)/(1-DENS)
    spill=RISE*(1-q)**(K-1)/(1-hold)
    assert l0*spill/(4*gamma)<=Q(835779,10**6)<=avail/gain, 'spill budget'
    step=Q(2153,2**34)
    pay=boost*toll/V0*(1+step)/step
    assert Q(BRANCH-1,8) < pay <= Q(BRANCH,8), 'minimal phase cutoff'
    result=phase_bound(step,67,SAMPLE,Q(BRANCH,2),avail)
    assert LARGE < 1/result < SMALL, 'reported anchor reciprocal'
    assert Q(1,NUM)<=result<Q(1,NUM-1), 'best unit fraction certified at 67'
    ratio=1/(old()*NUM)
    assert Q(12019131,10**7)<ratio<Q(12019132,10**7), 'improvement over skudo492'
    print('anchor reciprocal',float(1/result),'relative gain percent',float(100*(ratio-1)))
    print('price maximum',prices(),'branch slack',float(Q(BRANCH,8)-pay))
    print('final coefficients',*[float(x) for x in (G,X,Y,O)])
    return result



def ideals(n):
    if n == 0:
        return [0,1]
    smaller=ideals(n-1)
    shift=1<<(n-1)
    return [A+(B<<shift) for A in smaller for B in smaller if B & ~A == 0]


def matroids(n):
    # Enumerate downward-closed families including the empty set, then exchange.
    allsets=range(1<<n)
    bits=[1<<i for i in range(n)]
    pop=[bin(i).count('1') for i in allsets]
    for fam in ideals(n):
        if not fam:
            continue
        independent=[i for i in allsets if (fam>>i)&1]
        if any(not any(A&u==0 and B&u and (fam>>(A|u))&1 for u in bits)
               for A in independent for B in independent if pop[A]<pop[B]):
            continue
        yield [max(pop[j] for j in independent if j & ~i==0) for i in allsets]


def expected(rank, n, rate):
    base=extra=0
    for X,r in enumerate(rank):
        j=bin(X).count('1')
        prob=rate**j*(1-rate)**(n-j)
        base+=r*prob
        extra+=sum(rank[X|(1<<e)]-r for e in range(n))*prob
    return base,extra


def local_growth():
    n=5
    grid=[Q(0),Q(1,20),RATE,Q(1,3),Q(5,8),Q(19,20)]
    count=ties=reject=0
    for rank in matroids(n):
        values=[expected(rank,n,r) for r in grid]
        for i,b in enumerate(grid):
            for j,a in enumerate(grid[:i]):
                count+=1
                inc=values[i][0]-values[j][0]
                marginal=values[i][1]
                lhs=inc*(1-b)
                rhs=(b-a)*marginal
                assert lhs>=rhs, 'finite probe growth'
                ties+=lhs==rhs
                reject+=lhs<rhs*Q(1001,1000)
    assert count==406*15 and reject>0, 'matroid enumeration'
    print('five-label checks',count,'ties',ties,'failures at +0.1%',reject)


if __name__=='__main__':
    arithmetic()
    local_growth()
