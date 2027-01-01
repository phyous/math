"""Exact arithmetic replay for the two edge charges and root balance.

The six anchor shapes, primary masks, interval endpoints and interpolation
data are inherited from Joseph Bebel's shared-row proof (PR 444, M39, M72,
M204). The primary shape and all seven price witnesses use the new proof.
"""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from functools import lru_cache


# (l,w,r,m,d,price) numerators and common denominator.
SHAPES = {
    'P': (47053966110242990861, 30468428252380774861, 46896536870157456000, 17662074265495888000, 10686731508615240000, 87919402702242990861, 40000000000000000000),
    'F1a': (115790918399133, 75930580227300, 115268985101918, 43909079827300, 25926849832495, 218162014494313, 99472000000000),
    'F1b': (108918643439134, 72291017410373, 107948268425231, 40576417010372, 23871504228957, 208145121674168, 96367000000000),
    'F2a': (112468429128933, 73640938786124, 111499038601016, 42088138386124, 25546061229252, 211533005086888, 96367000000000),
    'F2b': (110627072196990, 73039551325751, 109335705375410, 41466750925751, 25199593012906, 208477857079543, 95017000000000),
    'F3a': (112082168261999, 72040178823580, 110698421559772, 39114176009431, 25373660927631, 209299712549451, 95017000000000),
    'F4b': (79336571664118, 57155880255944, 77444685643079, 27358879855943, 19619253645838, 160707054742262, 78927400000000),
}

# sg, pv, pw, va, wc, bc, ab, head, body, disk, i, j, k, rate.
CERTS = {
    'P': (
        '3611293/10000000', '6514427234855727/10000000000000000', '3593466864065331/5000000000000000',
        '1683521572457/5000000000000', '1798824453643/5000000000000', '579641930863507/5000000000000000',
        '255463/10000000', '2378466384506507/5000000000000000', '1811253072457/5000000000000',
        '96055073251/200000000000', '4214267666', '4556403235',
        '7228943944', '26840489854373/1000000000000000000000000000000000',
    ),
    'F1a': (
        '4456407/12500000', '1295428687045713/2000000000000000', '7085050629149493/10000000000000000',
        '3374710484721/10000000000000', '3544447014543/10000000000000', '7258987637479207/62170000000000000',
        '2324903/100000000', '14647407363446519/31085000000000000', '3607200784721/10000000000000',
        '476366091709/1000000000000', '4211319295', '4587338889',
        '7161673404', '13442289705673/500000000000000000000000000000000',
    ),
    'F1b': (
        '8794221/25000000', '6259436037405639/10000000000000000', '3413898665861013/5000000000000000',
        '1594275098091/5000000000000', '3334112481753/10000000000000', '52194465851805397/481835000000000000',
        '249621/12500000', '85137469846540429/192734000000000000', '1694123498091/5000000000000',
        '4468005598697/10000000000000', '4147279563', '4633710850',
        '7116200741', '26407654383/976562500000000000000000000000',
    ),
    'F2a': (
        '8963801/25000000', '6429830035701699/10000000000000000', '887360291126397/1250000000000000',
        '3298831836151/10000000000000', '884235705627/2500000000000', '107457835623743417/963670000000000000',
        '1283953/50000000', '448302404600371853/963670000000000000', '3555622436151/10000000000000',
        '4701095535789/10000000000000', '4236771925', '4621205934',
        '7237454930', '5313024953013/200000000000000000000000000000000',
    ),
    'F2b': (
        '35724861/100000000', '1279707887202921/2000000000000000', '1766758082332419/2500000000000000',
        '40947155281/125000000000', '3519768477983/10000000000000', '2598007840950679/23754250000000000',
        '523203/20000000', '438358155110537871/950170000000000000', '44217174031/125000000000',
        '4665922503491/10000000000000', '4265875817', '4669862802',
        '7246002847', '13160263626537/500000000000000000000000000000000',
    ),
    'F3a': (
        '7494693/20000000', '397756696022433/625000000000000', '3575680864243191/5000000000000000',
        '759321296463/2500000000000', '136919109563/400000000000', '23255711614236121/237542500000000000',
        '3017283/100000000', '418263922290633759/950170000000000000', '834753371463/2500000000000',
        '4440240600269/10000000000000', '4377425613', '4710596443',
        '7562249835', '25323699547791/1000000000000000000000000000000000',
    ),
    'F4b': (
        '35425681/100000000', '5272254847277451/10000000000000000', '6138958638610413/10000000000000000',
        '1038745481757/5000000000000', '2619898916839/10000000000000', '67941402484849709/1973185000000000000',
        '2189849/100000000', '1169791853814291861/3946370000000000000', '1148237931757/5000000000000',
        '3006419629469/10000000000000', '3938225681', '5107296816',
        '7189106426', '5259527016351/200000000000000000000000000000000',
    ),
}

# Original numerical plan before rebalancing.
BASE = ('432668837/2500000000', '20647941/2500000000', '2994981/1000000000', '4582833848477009139/40000000000000000000', '493137955047803/10000000000000000', '58882172111723/10000000000000000', '149749/50000000', '290466440515159/2500000000000000', '799647887/2500000000', '340689183881/500000000000', '4569599801/10000000000')
F = {2973: '1091124180119/10000000000000000',
 12271: '37038143996823/10000000000000000',
 14079: '8022525283219/2000000000000000',
 24063: '1573714112873/250000000000000',
 24543: '10531526825889/2000000000000000',
 28671: '1193998336951/400000000000000'}
O = {339: '379777009666697/10000000000000000',
 295: '14327365341513/625000000000000',
 355: '19657284252867/2500000000000000',
 1175: '8401696012601/1250000000000000',
 1239: '3142438556819/10000000000000000'}
F_MAIN = [10000000, 16217771, 16217772, 18405284, 18405267, 20956353]
O_MAIN = [10000000, 10000003, 10000022, 13819897, 19154330]
O_PURE = [10000000, 9999982, 9999884, 12440086, 15495655]
# charged stop, anchor interval, anchor orders and savings
FAMILIES = [
    ('621/20000', '0', '621/20000', '64043/200000', '158573/500000', '1456120170241/10000000000000', '99875378953/625000000000'),
    ('891/20000', '621/20000', '891/20000', '39441/125000', '19733/62500', '799005588551/5000000000000', '207462591359/1250000000000'),
    ('3783/40000', '891/20000', '3783/40000', '1547/5000', '633/2000', '1659722760627/10000000000000', '1888944859551/10000000000000'),
    ('204899697/1000000000', '3783/40000', '102723/500000', '2447/8000', '29797/100000', '1888324928119/10000000000000', '598731455273/2500000000000'),
    ('285937/1000000', '102439/500000', '285937/1000000', '16041/50000', '16041/50000', '2392281765401/10000000000000', '117784010261/400000000000'),
    ('79/250', '285937/1000000', '79/250', '16041/50000', '16041/50000', '92018821987/312500000000', '3164177172389/10000000000000'),
]


def axes(name):
    *num, den = SHAPES[name]
    return tuple(Q(n, den) for n in num)


def certificate(name):
    return tuple(map(Q, CERTS[name]))


def price(shape, cert):
    l,w,r,m,d,budget = shape
    assert 0<d<min(m,r) and r<=l and m<=w<=min(l,1)
    assert max(l+w,l+1,w+1) <= budget
    s,p,q,A,C,bc,ab,h,b,disk,i,j,k,rate = cert
    u=m/2
    v=(r+m-d)/2
    t=(r+d)/2
    assert min(u,s)>0 and min(p,q)>=s+Q(1,8)
    cross=(v*v+t*t-u*u)/2-p*q
    gram=(v*v-p*p)*(t*t-q*q)-cross**2
    assert v>p and t>=q and gram>=0
    assert A>=0 and C>=0
    assert A*A>=v*v-2*p*s+s*s and C*C>=t*t-2*q*s+s*s
    assert bc>=0 and ab>=0
    assert A+ab==u+ab+bc==b and C+bc==h
    assert 0<b<=h and h*h<2*b*b and disk>0
    assert 4*b**4<=disk**2*(4*b*b-h*h)
    assert min(i,j,k)>0 and i.denominator==j.denominator==k.denominator==1
    assert rate>0 and w-u-ab<=rate*i*j
    assert l-t+s<=rate*i*k and 1-bc<=rate*j*k
    bill=rate*(i+j+k)**2/4+disk
    assert bill<=budget
    return bill, gram


def incidence():
    # Compare the resource labels with a direct test of every basis coefficient.
    outcomes=set()
    for bc,ab,ac,acu,abu,cu in product(range(2),repeat=6):
        outcomes.add(((ab,ac,acu,abu),(bc,ab,abu),(bc,ac,acu,cu),(acu,abu,cu)))
    n=0
    for a,b,c,u in product(*(list(product(range(2),repeat=k)) for k in (4,3,4,3))):
        packed=(a,b,c,u) in outcomes
        direct=(a[0]==b[1] and a[1]==c[1] and b[0]==c[0] and
                a[2]==c[2]==u[0] and a[3]==b[2]==u[1] and c[3]==u[2])
        assert direct==packed
        n+=1
    assert len(outcomes)==64 and n==16384
    print(n,'basis coefficients and',len(outcomes),'nonzeros')


# A rational audit of the exact logarithmic expressions. Each operation
# involving a transcendental function is replaced with a proved one-sided
# bound. This path uses explicit sets instead of packed cyclic shifts.
digits=10**31


def up(x):
    return Q(-((-x*digits)//1),digits)


def natlog_unit(x):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    n=37
    lower=2*sum(z**k/k for k in range(1,2*n,2))
    upper=lower+2*z**(2*n+1)/((2*n+1)*(1-z*z))
    return lower,upper


ln2low,ln2high=natlog_unit(Q(2))


def log2lower(x):
    assert x>0 and isinstance(x,Q)
    e=x.numerator.bit_length()-x.denominator.bit_length()
    if x<Q(2)**e:
        e-=1
    lower,_=natlog_unit(x/(Q(2)**e))
    return e+Q((digits*lower/ln2high)//1,digits)


@lru_cache(None)
def weights(t):
    # exp(t ln 2) is at least its positive Taylor prefix at t*ln2low.
    assert 0<t<1
    a=t*ln2low
    b=up(1/sum(a**j/factorial(j) for j in range(32)))
    return [up(b**k) for k in range(18)]


def theta(x,y,t,joint):
    num=0
    den=0
    factors=weights(t)
    for a in ([1] if joint else range(1,17)):
        for b in range(17):
            moved={(a*j+b)%17 for j in y}
            num+=factors[len(moved-x)]
            den+=1
    assert den==(17 if joint else 272)
    return up(num/den)


def estimates(sites, scale, power):
    sites=[({j for j in range(17) if mask&(1<<j)},Q(v))
           for mask,v in sites.items()]
    assert len(sites)==len(scale) and min(scale)>0
    mass=sum(v for _,v in sites)
    src=sum(v*len(x) for x,v in sites)
    free=mass*log2lower(Q(17*2**16,2**16+16))
    common=sep=0
    for (x,v),z in zip(sites,scale):
        common+=v*log2lower(1/theta(x,x,power,True))
        row=sum(m*n*theta(x,y,power,False) for (y,m),n in zip(sites,scale))
        sep+=v*log2lower(z*mass/row)
    return src,17*mass-src,free,common,sep


def schedule():
    k,y,t,z,x,vy,vt,rho,p,M,V=map(Q,BASE)
    change=Q('0.00232')
    stop=Q(0)
    cut=Q('0.002995')
    c=1-cut
    target=Q('2.8532298')
    slack=Q('0.000000001')
    end=Q('2.8508883801')
    Fs,Ft,Ffree,Fj,Fd=estimates(F,F_MAIN,M)
    Os,Ot,Ofree,Oj,Od=estimates(O,O_MAIN,M)
    _,_,_,Pj,Pd=estimates(O,O_PURE,V)
    main0=min(Od+min(Fd,Fj+y), vt+min(Oj,rho+x)+min(Fd+vy,Fj+y))
    pure0=min(Pd,vt+min(Pj,rho))
    # Interpolate at the two CHARGED ends in every family.
    endpoints=[]
    for row in FAMILIES:
        right,a,b,l,r,L,R=map(Q,row)
        assert a<=stop<right<=b and c*max(l,r)<p
        for q in (stop,right):
            assert 0<=q<=Q(79,250)
            endpoints.append((q,L+(R-L)*(q-a)/(b-a)))
        stop=right
    assert stop==Q(79,250)
    def budget(step):
        K,Z=k-step,z-step
        bill=3-p+K
        B=1-p-K+Z+t+Ft-Os
        l=1-t+Os-Ft-Z
        w=p+Os+K-Z-t
        r=Ot+Os-rho
        m=Os+x+vy
        d=Os-rho-vt
        f=K-y-t-Z
        price=axes('P')[-1]+change-step
        assert B+p+l+1==3-K
        assert B+p+price==bill
        assert r<=l and price>=l+1
        d0=3-target
        guards=[K,Z,f,p-d0-K,K-d0,
                cut-t,c*Q('0.00528')+cut-y,1-t-Ft-Ot,1-p-y-Fs-Os,
                Ffree-f,Fs-f,Ofree-rho,rho-Z,Os-rho-vt,y-vy,t-vt,y+f-vy-x,
                B,w,l-w,1-w,r-d,m-d,d,w-m,l+1+K-d0-price]
        assert min(guards)>=slack, min(guards)
        main=main0-K
        pure=pure0-Z-t
        corrections=[]
        for power,gain in ((M,main),(V,pure)):
            costs=[3-gain-c*(b-power*a) for a,b in endpoints]
            costs.append(3-gain-c*stop*(1-power))
            assert max(costs)<=bill, float(bill-max(costs))
            corrections.extend(costs)
            if step:
                print('gain',format(float(gain),'.16g'),'tightest margin',
                      format(float(bill-max(costs)),'.8g'))
        return (l,w,r,m,d,price), (B,f), [bill,B+p+price]+corrections
    old,parts0,before=budget(0)
    new,parts1,after=budget(change)
    assert parts0==parts1 and new==axes('P')
    assert old[1:5]==new[1:5] and new[0]-old[0]==old[-1]-new[-1]==change
    assert len(before)==len(after)==28
    assert all(a-b==change for a,b in zip(before,after))
    assert main0-k+change>=Q('0.0492')
    assert p-c*Q('0.32082')==Q('0.0000000107')
    assert max(3-p,Q(9,4)+3*p/2)<after[0]
    assert after[0]==Q(142544419,50000000)
    assert after[0]+Q(253,10**94)<end<before[0]
    print('all',len(after),'root charges drop by',change,'new bill',after[0],'endpoint',end)


def main():
    incidence()
    for name in SHAPES:
        s=axes(name)
        cost,gram=price(s,certificate(name))
        print(f'{name:>3} price {float(cost):.12f}  slack {float(s[-1]-cost):.11g}  gram {float(gram):.4g}')
    s=axes('P')
    y=certificate('P')
    for a,b in [(s[:-1]+(s[-1]-Q(2,10**6),),y),
                (s,y[:1]+(y[1]+Q(1,10**6),)+y[2:]),
                (s,y[:-1]+(y[-1]*Q(999999,1000000),))]:
        try:
            price(a,b)
        except AssertionError:
            continue
        raise AssertionError('perturbed price passed')
    print('three perturbed certificates rejected')
    schedule()


if __name__=='__main__':
    main()
