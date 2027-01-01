"""Exact tests for the mask comparison and one-sample matroid bound.
Python 3, standard library, no files or network required.
"""
from fractions import Fraction as F
from math import comb, factorial, prod
from itertools import combinations

def picked(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask -= bit

def subsets(mask):
    x = mask
    while True:
        yield x
        if not x:
            return
        x = (x-1)&mask

def codebooks():
    # Channel 0 -> (5/6,1/6), 1 -> (2/6,4/6).
    # Use integers with the common denominator removed.
    n = 4
    words = range(1 << n)
    prob = [[prod(((5, 1), (2, 4))[(x>>i)&1][(y>>i)&1] for i in range(n))
             for y in words] for x in words]
    assert all(sum(p) == 6**n for p in prob)
    loose = failures = 0
    for j in range(1 << (1<<n)):
        X = list(picked(j))
        direct = sum(max((prob[x][y] for x in X), default=0) for y in words)
        sizes = [len({x & h for x in X}) for h in words]
        projected = 3**n * sum(sizes)
        # Replacing reveal probability 1/2 with 1/3 can fail.
        wrong = sum(m * 2**h.bit_count() * 4**(n-h.bit_count()) for h,m in enumerate(sizes))
        assert direct <= projected <= len(X)*6**n
        loose += direct < projected
        failures += direct > wrong
    print(j+1, "codebooks,", loose, "strict bounds,", failures, "failed reduced reveals")
    assert loose and failures

def components(edges,m):
    def rank(X):
        classes = list(range(m))
        for i in picked(X):
            a,b = edges[i]
            u,v = classes[a],classes[b]
            classes = [u if j==v else j for j in classes]
        return m - len(set(classes))
    return rank

def overload(n,rank,k):
    # Exhaustively optimize over all sets of edges. No incremental flat algorithm.
    masks = range(1<<n)
    cost = [k*rank(x) for x in masks]
    data = []
    for D in masks:
        objective = [(D & x).bit_count()-cost[x] for x in masks]
        m = max(objective)
        pool = 0
        for x in masks:
            if objective[x] == m:
                pool |= x
        assert objective[pool]==m >= 0
        data.append((m,(pool & ~D).bit_count(),pool))
    return data

def weights(q,U):
    for D in subsets(U):
        yield D, q**D.bit_count()*(1-q)**(U^D).bit_count()

def floods():
    cases = pairs = false_lower = false_raw = 0
    h,r,r2 = F(20,256),F(131,256),F(89,125)
    alpha = (r2-r)/(1-r)
    q = (1-h)*r2/(h+(1-h)*r2)
    # Complete graph, multigraph with a loop, uniform matroids and a partition matroid.
    multigraph = [(0,0),(0,1),(0,1),(1,2),(1,2),(2,0)]
    n=6
    all_edges = (1<<n)-1
    ranks = [components(list(combinations(range(4),2)),4),components(multigraph,3)]
    ranks += [lambda X,t=t:min(X.bit_count(),t) for t in (1,2,4,6)]
    ranks.append(lambda X: int(bool(X&7))+int(bool(X&56)))
    def earlier(i,X):
        return X & ((1<<i)-1)
    for rank in ranks:
        def bucket(H):
            return sum(1<<e for e in picked(all_edges ^ H)
                       if rank(earlier(e,H)|(1<<e)) > rank(earlier(e,H)))
        G = sum(1<<e for e in range(n) if rank((2<<e)-1)>rank((1<<e)-1))
        assert G.bit_count()==rank(G)==rank(all_edges)
        for k in (2,3,4,6,25):
            data = overload(n,rank,k)
            z = big = surplus = F(0)
            for H,wH in weights(h,all_edges):
                U = bucket(H)
                assert (G & ~H) & ~U == 0
                S = U.bit_count()-(G&~H).bit_count()
                Z = old = new = lift = F(0)
                for D,wD in weights(r,U):
                    value,extra,Q = data[D]
                    extra=(Q&U&~D).bit_count()
                    Z += wD*extra
                    old += wD*value
                    for add,wA in weights(alpha,U^D):
                        x=data[D|add][0]
                        assert x>=value+(add&Q).bit_count()
                        lift+=wD*wA*x
                        pairs+=1
                new = sum(w*data[D][0] for D,w in weights(r2,U))
                assert lift==new and alpha*Z+old <= new
                false_lower += Z>new
                false_raw += alpha*Z>old
                z+=wH*Z
                big+=wH*new
                surplus+=wH*S
                cases+=1
            assert alpha*z<=big<=r2*q**(k-1)*surplus
    assert false_lower and false_raw
    print(cases, "mask cases,", pairs, "enlargements,", false_lower,
          "failed missing factors,", false_raw,"failed unchanged densities")

def logbounds(x):
    """Enclose log(x) by a positive atanh series with a geometric tail."""
    if x<1:
        lo,hi=logbounds(1/x)
        return -hi,-lo
    a=(x-1)/(x+1)
    terms = 23
    lo = sum(2*a**(2*i+1)/(2*i+1) for i in range(terms))
    return lo,lo+2*a**(2*terms+1)/((2*terms+1)*(1-a*a))

def expbelow(x):
    assert x>=0
    return sum(x**j/factorial(j) for j in range(32))

def arithmetic():
    k=25
    r,h,tau,r2 = F(131,256),F(20,256),F(2491,2**18),F(89,125)
    t,p,v=F('0.15279827'),F('0.397676'),F('0.048984')
    delta,z,d=F('0.35363357'),F('0.0010678515'),F('0.92211767')
    x,m,L=F('1.12729'),F('3.92925'),F('1.037307')
    a,b,kl,toll=F('0.01505689'),F('0.02694148'),F('0.11110652'),F('0.14')
    c=(1-r)*tau
    eta=r/(1-c)
    s=(p-t)/(1-t)
    lam=s/p-s
    assert 0<t<p<1 and F(7,25)<=s<eta<1 and 0<lam<1
    assert d <= logbounds(1/p)[0]
    assert expbelow(L*d)*t >= p and expbelow(m*d)*z*k>=1 and expbelow(x*d)*delta>=1
    assert eta*logbounds(eta/s)[1]+(1-eta)*logbounds((1-eta)/(1-s))[1] <= kl
    cap=(1+delta)*z/v
    assert expbelow(a)>=1+cap*eta and expbelow(a+b)>=1+v*lam+cap*s/p
    assert logbounds((1+v)*(1+cap*s/p))[0]>a+b
    assert (1+v)**5<2 and (1-s)**6<toll
    assert (1-F(7,25))**6<toll
    for n in range(2,6):
        coefficient = eta-L*(1-eta)+L*(1-eta)**n
        for y in range(n+1):
            assert d*(coefficient*y-m*eta*n/k)<=a*n+(b+kl)*y+toll
    K=k+x
    boost=K*tau/L
    gain=r/4-(1-c)*(b+kl)/(4*d)
    loss=m*r/(4*k)+(1-c)*a/(4*d)+K*c/4
    fee=toll/(4*d)
    assert 0<gain-loss<=fee and 0<boost<1
    F0=F('0.05132444')
    assert (1-F(14,5*k))**k<=F0
    price=K*c/4+K*r/k*(F(14,20)+F0/boost)
    step=F(2299,2**34)
    phases,cut=2**25,20787
    B=F('89.142308')
    # Direct binomial expansion at the full exponent rather than two blocks.
    assert sum(comb(phases,i)*step**i for i in range(44))>=B
    alpha=(r2-r)/(1-r)
    flood=r2/alpha*(((1-h)*r2)/(h+(1-h)*r2))**(k-1)
    allowance=F('0.333971')
    assert L*flood/4<=gain*allowance<=gain-loss-price/88
    assert cut-1<8*boost*fee/K*(1+step)/step<=cut
    beta=(B-1)/B
    inv=K*phases*step/(boost*(1-h)*beta*(beta-cut*step/2)*(gain-loss-price/(B-1)))
    assert F('17969.11447')<inv<F('17969.11449')<17970<20669
    gain_pct = 100 * (F(1,17970)/F(1,20669) - 1)
    assert abs(gain_pct - F("15.02")) < F(1,200), "relative gain rounds to two places"
    print("inverse at anchor",float(inv),"gain over prior percent",float(gain_pct))
    print("radius-one code, n | original | projected | exact")
    for n in (1,2,4,8,16,32):
        original=n+1
        projected=1+n*lam
        # Max over words of Hamming weight 0 or 1.
        exact=1+lam/s*(1-(1-s)**n)
        assert exact<=projected<=original
        print(n, original, round(float(projected),4), round(float(exact),4))
# Additional controls contributed by the independent project reviewer.
from fractions import Fraction as Q
from math import comb


def projection():
    # 5 tested labels, two untested; all residuals have exactly two 1s.
    eta=Q(131,256)/(1-Q(125,256)*Q(2491,2**18))
    t,p=Q('.15279827'),Q('.397676')
    s=(p-t)/(1-t)
    lam=s/p-s
    n=7;Y=31; cases = strict = missing = 0
    for J in range(128):
        e=(J&Y).bit_count()
        u=(J&~Y).bit_count()
        revealed=0
        for hh in range(6-e):
            traces=sum(comb(hh,r) for r in range(max(0,2-(5-hh)),min(2,hh)+1))
            revealed+=traces*comb(5-e,hh)*lam**hh*(1-lam)**(5-e-hh)
        bound=revealed*(s/p)**e*eta**u
        actual=0
        for D in range(128):
            if J&~D:continue
            r=(D&Y).bit_count()
            q=(D&~Y).bit_count()
            # best likelihood over weight-2 residuals takes both hits when possible
            z=min(2,r)
            LR=t**(2-z)/p**2
            actual+=s**r*(1-s)**(5-r)*eta**q*(1-eta)**(2-q)*LR
        assert actual<=bound
        strict+=actual<bound
        missing+=actual>bound*p**e
        cases+=1
    print('Distinct generator constraints',cases,'strict',strict,'failed with s instead of s/p',missing)
    assert 0<missing<strict+1

def tail(k,u,p):
    if k>u:return 0
    return sum(comb(u,i)*p**i*(1-p)**(u-i) for i in range(k,u+1))

def losses():
    h,r,r2=Q(20,256),Q(131,256),Q(89,125)
    alpha=(r2-r)/(1-r)
    t=h+(1-h)*r2
    q=(1-h)*r2/t
    k=25
    # A single parallel class with arbitrary runs of equal-priority levels.
    # Surviving candidates stop at the first H hit even if in another run.
    # L_k(D)=max(0,|D|-k), Delta=(u-|D|)*1{|D|>=k}.
    N=192
    table=[]
    rawdefect=0
    for u in range(N+1):
        loss=(1-r)*u*tail(k,u-1,r)
        old=r*u*tail(k,u-1,r)-k*tail(k+1,u,r)
        new=r2*u*tail(k,u-1,r2)-k*tail(k+1,u,r2)
        assert alpha*loss+old<=new
        rawdefect+=new>r2*q**(k-1)*(u-int(u>0))
        table.append((loss,old,new))
    assert rawdefect>0
    ratios = []
    runs=0
    for pattern in [(26,), (32,), (48,), (72,), (128,), (192,), (48,48,48), (3,55,2,40), (1,30,47,40,59)]:
        a=0
        for n in pattern:
            law=[(1-h)**(a+j)*(h if j<n else 1) for j in range(n+1)]
            excess=sum(law[j]*(j-int(a==0 and j>0)) for j in range(n+1))
            loss,old,new=[sum(law[j]*table[j][c] for j in range(n+1)) for c in range(3)]
            assert 0<=alpha*loss+old<=new<=r2*q**(k-1)*excess
            if excess: ratios.append(loss*alpha/(r2*q**(k-1)*excess))
            a+=n;runs+=1
    print('Rank-one classes: 193 conditioned sizes;',rawdefect,'reject conditioning before decay.')
    print('Level-runs checked',runs,'max spill vs certificate',float(max(ratios)))
    assert max(ratios)>Q(1,10)

def alternative():
    # No logarithms, rounding or interval objective: direct decimal power, high precision.
    from decimal import Decimal as D,getcontext
    getcontext().prec=75
    h,tau,r=D(20)/256,D(2491)/(2**18),D(131)/256
    d,k,L=D('.92211767'),D(25),D('1.037307')
    A,b,kl=D('.01505689'),D('.02694148'),D('.11110652')
    x,m,F=D('1.12729'),D('3.92925'),D('.05132444')
    P=2**25; E=D(20787)/2;step=D(2299)/(2**34)
    B=(1+step)**P; beta=1-1/B
    c=(1-r)*tau;K=k+x; b0=K*tau/L
    margin=(r-(1-c)*(b+kl+A)/d-m*r/k-K*c)/4
    penalty=K*c/4+K*r/k*(D('.7')+F/b0)
    net=margin-penalty/(B-1)
    ratio=b0*(1-h)*beta*(beta/step-E)*net/(K*P)
    print('B',B,'inverse at actual B',1/ratio)
    assert 17969<1/ratio<17970

if __name__=='__main__':
    codebooks()
    floods()
    arithmetic()
    projection()
    losses()
    alternative()
