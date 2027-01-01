"""Open-shop stress tests, Python >=3.10, standard library.

The tight constructive families use deterministic correlated cuts and cell
orientations. A separate experiment runs the actual weighted nibble.
Neither experiment locates the onset of the asymptotic theorem.
"""
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import lcm
from random import Random

# Transcribe the leading coefficient of Theorem 1.
COEFFICIENT = F(2)


def poly_mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def brackets():
    # Unit job plus 2m-3 jobs of length 1-1/m. The number of unit
    # intervals packable on the forced start grid is computed independently.
    for m in (3,5,8,31,64,257,1024,100000):
        dp=[0]
        first=0
        for k in range(2*m-1):
            while (k-first)*(m-1)>=m:
                first+=1
            dp.append(max(dp[-1],1+dp[first]))
        assert dp[-2]<m<=dp[-1], "unit operations fit before the obstruction boundary"
        ratio=F(m+(2*m-3)*(m-1),m*m)
        assert ratio==2-F(4,m)+F(3,m*m), "incorrect lower-family load"
        assert ratio<COEFFICIENT, "claimed leading coefficient undercut by a forced grid"
    # Exact polynomial budget for every 0<e<=1. Choose gamma=theta=e/32,
    # rho=(1+e/16)/(2+e), and A>=32/e for beta=(A-1)/(2A).
    # The activity bound in (6) follows by cross multiplication.
    h=[F(1),F(1,32)]
    reserved=[F(1),F(-1,32)]
    numerator=poly_mul(h,[F(1),F(1,16)])
    grid=[a/2 for a in poly_mul(reserved,reserved)]
    limiting_cost=numerator[0]/grid[0]
    assert limiting_cost==COEFFICIENT, "leading coefficient disagrees with limiting color capacity"
    denominator=poly_mul([COEFFICIENT,F(1)],grid)
    margin=[x-y for x,y in zip(denominator,numerator+[F(0)])]
    # e^i <= e for i>=1, and the positive coefficients can be retained.
    assert margin[0]==0 and margin[1]+sum(min(x,0) for x in margin[2:])>0, "no uniform positive color slack"
    for p in (1,2,4,8,16,32,128,1024,2**32):
        e=F(1,p)
        tau=1+e/32
        rho=(1+e/16)/(COEFFICIENT+e)
        A=32*p
        beta=F(len(range(0,A-1,2))+len(range(1,A-1,2)),2*A)
        assert rho>1/(COEFFICIENT+e) and tau*rho<beta*(1-e/32), "invalid block density or slack"
    print("obstruction / capacity limits",COEFFICIENT,"margin coefficients",*margin)


class Grid:
    """A packet lasts B cells. Its k cohorts have n jobs apiece.
    Each cut is at a true nominal slot boundary in every packet.
    """
    def __init__(self,r,extra,kmax,stagger):
        self.r=r
        self.B=2*r+extra
        self.n=self.B+1
        self.kmax=kmax
        self.tau=4*self.n*lcm(*range(1,kmax+1))*10**6
        self.ell=self.B*self.tau
        self.p=self.ell//self.n
        self.shift=[(z*self.n//r)*self.p if stagger else 0 for z in range(r)]
        self.reserve=set(range(extra//2))
        # Never give two adjacent cells to a job. Move two reserved
        # cells to straddle a main cell at an early index, leaving a
        # three-edge exchange even at very low surplus.
        self.reserve.remove(2)
        self.reserve.add(extra//2)
        self.main=sorted(set(range(self.B//2))-self.reserve)
        self.phase=[j*self.p-self.tau//(4*self.n) for j in range(self.n)]

    def index(self,j,x):
        return (x-self.phase[j])//self.tau

    def color(self,j,x):
        b=self.index(j,x)
        return b//2%(self.B//2) if b%2==0 else None

    def options(self,k,i,z,b):
        # Slot within a cohort whose midpoint falls in relative cell 2b.
        low=2*b*self.tau+self.phase[0]+self.shift[z]-(2*i+1)*(self.p//k)//2
        d=-((-low)//self.p)
        assert low<=d*self.p<low+self.tau, "no lattice representative in active cell"
        return d%self.n


def holes(grid,k,i,z,a):
    # Positions are indexed within one cohort. Choose two untouched
    # helpers. Three new displacements must be in reserve.
    offsets = {grid.options(k,i,z,b) for b in grid.reserve}
    out=[]
    for d in offsets:
        for e in offsets:
            if (3*a-d-e)%grid.n in offsets:
                out.append((d,e))
    return sorted(out)


def build(r,extra,classes,stagger):
    rng=Random(456777+r+extra)
    g=Grid(r,extra,max(classes),stagger)
    R=len(classes)
    m=R*r
    n=g.n
    jobs=n*sum(classes)
    groups=list(range(sum(classes)))
    M=R*g.ell
    K=g.p+1
    # Each z gives R machines. Shuffle the cohort bundles differently
    # for each z so durations of the same job vary across machines.
    bundles=[]
    for z in range(r):
        order=rng.sample(groups,len(groups))
        bundles.append([])
        for k in classes:
            bundles[-1].append(order[:k])
            del order[:k]
    intervals=[[] for _ in range(jobs)]
    consumed=set()
    exchanges=0
    lost=Counter()
    largest=0
    actualK=0
    # Each duration row is fixed independently of the assigned slots.
    # Alternating +/-1 within a cohort and a final zero give total zero.
    def duration(machine,h,j,p):
        return p+(0 if j==n-1 else (1 if (machine+h+j)%2 else -1))
    for z in range(r):
        for u in range(R):
            machine=z*R+u
            placements=[]
            for t in range(R):
                bundle=bundles[z][(t+u)%R]
                k=len(bundle)
                p=g.p//k
                for i,h in enumerate(bundle):
                    a=g.options(k,i,z,g.main[z])
                    owner=[(s-a)%n for s in range(n)]
                    possible=holes(g,k,i,z,a)
                    def record(j,s):
                        x=(t*g.ell+(k*s+i)*p+p//2-g.shift[z])%M
                        return x,g.index(j,x)
                    # Punch a hole and actually replace its two helpers.
                    # Track colors across every packet, including cut pieces.
                    if possible:
                        start=rng.randrange(n)
                        changed=False
                        for shift in range(n):
                            j=(start+shift)%n
                            for d,e in possible:
                                v=(j+d-a)%n
                                y=(v+e-a)%n
                                if len({j,v,y})<3:
                                    continue
                                J=(j,v,y)
                                S=tuple((b+a)%n for b in (v,y,j))
                                C=[(h*n+b,record(b,s)[1]) for b,s in zip(J,S)]
                                if any(c in consumed for c in C):
                                    continue
                                assert all(c%2==0 and c//2%(g.B//2) in g.reserve
                                           for _,c in C), "exchange used a nonreserve color"
                                owner[S[-1]]=None
                                assert (owner[S[0]],owner[S[1]])==(v,y), "exchange helpers not untouched"
                                for b,s in zip(J,S):
                                    owner[s]=b
                                consumed.update(C)
                                changeslot=(j+a)%n
                                lost[t,h,changeslot]+=1
                                exchanges+=1
                                changed=True
                                break
                            if changed:
                                break
                        assert changed, "no available exchange despite offered helpers"
                    for s,j in enumerate(owner):
                        x,b=record(j,s)
                        col=g.color(j,x)
                        assert col==g.main[z] or (h*n+j,b) in consumed, "unassigned color"
                        placements.append((x,h*n+j,duration(machine,h,j,p)))
            # Independent execution ignores all nominal times apart from
            # sorting the operations and checking the resulting errors.
            placements.sort()
            assert sorted(job for _,job,_ in placements)==list(range(jobs)), "machine assignment not a permutation"
            start=0
            for center,job,dur in placements:
                assert 0<dur<=K, "duration outside cap"
                actualK=max(actualK,dur)
                intervals[job].append((start,start+dur,center))
                largest=max(largest,abs(2*start+dur-2*center))
                start+=dur
            assert start==M, "machine fails exact target makespan"
    assert actualK==K and largest<g.tau-K, "timing margin exhausted"
    tightest=M
    for job,row in enumerate(intervals):
        row.sort()
        assert len(row)==m, "missing job operation"
        previous=None
        for a,b,x in row:
            i=g.index(job%n,x)
            assert i%2==0, "inactive job color"
            if previous:
                end,mid,c=previous
                assert a>=end, "actual job overlap"
                assert i-c>=2 and x-mid>=g.tau, "neighboring or duplicate cells"
                tightest=min(tightest,a-end)
            previous=b,x,i
    assert exchanges and len(consumed)==3*exchanges, "no genuine three-color repairs"
    ratio=F(M,m*K)
    assert COEFFICIENT<ratio<COEFFICIENT+F(extra+1,r), "wrong side of near-critical load bracket"
    # (5) is tested on the staggered family. All jobs see the same circle
    # of packet endpoints, one per z per stratum, with distinct packets.
    if stagger:
        endpoints=sorted((g.ell-x)%g.ell for x in g.shift)
        circ=endpoints+[a+g.ell for a in endpoints]
        worst=max(sum(a<=b<=a+12*K for b in circ) for a in endpoints)
        peak=F((r+worst)*K,g.ell)
        assert 2*peak<1, "window density exceeds half"
        print("largest window density",float(peak))
    print("m",m,"jobs",jobs,"operations",m*jobs,"M/(mK)",round(float(ratio),9),
          "repairs",exchanges,"minimum actual gap / K",round(tightest/K,8))
    return ratio


def boundary(m):
    """Add a single short job to a failed shop, then schedule at load M."""
    n=2*m-1
    unit=m*m
    short=unit-1
    horizon=unit+(n-1)*short
    rows=[[] for _ in range(n)]
    pos=0
    for machine in range(m):
        now=0
        seen=set()
        for slot in range(n):
            j=(slot-pos)%n
            dur=unit if not j else short
            rows[j].append((now,now+dur))
            seen.add(j)
            now+=dur
        assert len(seen)==n and now==horizon, "boundary load mismatch"
        pos+=2
    for row in rows:
        row.sort()
        assert all(y<=z for (_,y),(z,_) in zip(row,row[1:])), "boundary job overlap"
    print("one extra short job",m,"attained M/(mK)",round(horizon/(m*unit),9))


def concentrated(r):
    """Adversarial deletion of one slot per machine at a common time.
    The issuing jobs are all different, yet the third test is large.
    """
    g=Grid(r,6,1,False)
    empty=[]
    for z,b in enumerate(g.main):
        d=g.options(1,0,z,b)
        order=[(s-d)%g.n for s in range(g.n)]
        empty.append((set(order),order[0],g.p//2))
    jcounts=Counter(j for _,j,_ in empty)
    center=empty[0][2]
    P=empty[0][0]
    total=sum(F(len(P & Q),len(Q)) for Q,j,x in empty if abs(x-center)<=4*g.p)
    assert max(jcounts.values())==1, "deletion failed to spread across jobs"
    assert total>F(49,100)*len(P), "lost the third weighted loss test"
    print("simultaneous holes",r,"maximum loss per job",max(jcounts.values()),
          "third loss / packet size",round(float(total/len(P)),6))


def fractional():
    # Actual weighted incidence with unequal packets and staggered cuts.
    rng=Random(12833)
    r=16
    g=Grid(r,16,2,True)
    D=6*r
    edges=[]
    ids={}
    kind={}
    def vertex(k,v):
        a=ids.setdefault((k,v),len(ids))
        kind[a]=k
        return a
    packets={}
    positions=[]
    for z in range(r):
        h0,h1,h2=rng.sample(range(3),3)
        for u in range(2):
            for t in range(2):
                group=(h0,) if (u+t)%2==0 else (h1,h2)
                jobs={h*g.n+j for h in group for j in range(g.n)}
                a=(z,u,t)
                packets[a]=jobs
                p=g.p//len(group)
                for s in range(len(jobs)):
                    x=(t*g.ell+s*p+p//2-g.shift[z])%(2*g.ell)
                    b=vertex("slot",(a,s))
                    positions.append((a,b,x))
                    for j in jobs:
                        q=j%g.n
                        if g.color(q,x) not in g.main:
                            continue
                        i=g.index(q,x)
                        c=vertex("color",(j,i))
                        y=x-g.phase[q]-i*g.tau
                        multiplicity=1+y//p+(g.tau-y-1)//p
                        assert 6%multiplicity==0
                        weight=6//multiplicity
                        op=vertex("operation",(a,j))
                        edges.append((op,b,c,weight))
    weighted=[0]*len(ids)
    co=defaultdict(int)
    heavy=0
    for a,b,c,w in edges:
        for x in (a,b,c):
            weighted[x]+=w
        co[a,c]+=w
        heavy+=w<6
    assert heavy and max(co.values())<=6, "lattice-weight color overload"
    for (key,v),i in ids.items():
        if key=="operation":
            assert weighted[i]==D, "bad operation marginal"
        if key=="color":
            j,a=v
            left=g.phase[j%g.n]+a*g.tau
            whole=0<=left and left+g.tau<=2*g.ell
            assert weighted[i]<=D and (not whole or weighted[i]==D), "bad color marginal"
    assert max(abs(w-D) for i,w in enumerate(weighted) if kind[i]=="slot")==2, "slot distortion too large"
    print("main triples",len(edges),"downweighted",heavy,"degree range",min(weighted),max(weighted),"unit",D)


    live=set(range(len(ids)))
    kept=set()
    discarded=0
    # A short finite nibble. Exact integer draws for both kinds of coins.
    scale=F(3,4)
    proposal=F(1,64)
    for step in range(6):
        den=(proposal*scale/D).denominator
        num=(proposal*scale/D).numerator
        raw=[0]*len(ids)
        incident=defaultdict(Counter)
        selected=[]
        collisions=Counter()
        for a,b,c,w in edges:
            for x in (a,b,c):
                raw[x]+=w
                incident[x][w]+=1
            if rng.randrange(den)<w*num:
                selected.append((a,b,c))
                collisions.update((a,b,c))
        assert max(raw)*scale<=D, "nibble maximum degree exceeded one"
        for edge in selected:
            if all(collisions[x]==1 for x in edge):
                assert kept.isdisjoint(edge), "nibble conflict"
                kept.update(edge)
            else:
                discarded+=1
        remain=set()
        for x in sorted(live):
            no_hit=F(1)
            for w,count in incident[x].items():
                no_hit*=F(den-w*num,den)**count
            survive=(1-proposal)/no_hit
            assert 0<=survive<=1 and no_hit*survive==1-proposal, "vertex survival mismatch"
            if not collisions[x] and rng.randrange(survive.denominator)<survive.numerator:
                remain.add(x)
        edges=[e for e in edges if all(x in remain for x in e[:3])]
        scale/=(1-proposal)**2
        live=remain
    assert len(kept)>0 and discarded, "no collision challenge"
    # Six rounds are deliberately far from a completed matching.
    losses=Counter()
    for (k,v),x in ids.items():
        if k=="operation" and x not in kept:
            losses[v[0]]+=1
    assert sum(losses.values())+len(kept)//3==sum(map(len,packets.values())), "lost a matching target"
    weights={(P,Q):F(len(packets[P]&packets[Q]),len(packets[Q])) for P in packets for Q in packets}
    assert any(0<x<1 for x in weights.values()), "no partial-overlap packets"
    z=g.ell//2
    tests=[sum(weights[P,Q] for Q,s,x in positions if s not in kept and abs(x-z)<=4*g.p) for P in packets]
    assert max(tests)>min(tests)>0, "empty or insensitive pair test"
    print("nibble matches",len(kept)//3,"discarded proposals",discarded,"maximum packet loss",max(losses.values()),
          "pair test range",min(tests),max(tests))

if __name__=="__main__":
    brackets()
    for m in (3,31,512):
        boundary(m)
    concentrated(512)
    fractional()
    build(32,24,(1,2,3),True)
    build(96,24,(1,2,3),True)
    ratio=build(256,6,(1,2),False)
    assert ratio<COEFFICIENT+F(1,32), "schedules never approached the claimed constant"
