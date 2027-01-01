"""Increasing paths, proof constants, and exact online decisions.

Python >=3.10. Run beside check.py with assertions enabled. No libraries
outside the standard library. The scalar adversary is a point in the proof
relaxation. It need not be realizable by any graph or schedule.
"""
from collections import namedtuple
from fractions import Fraction as F
from importlib.util import module_from_spec,spec_from_file_location
from itertools import product,permutations
from pathlib import Path
from random import Random
from math import ceil
import ast
import inspect

spec=spec_from_file_location("published",Path(__file__).with_name("check.py"))
check=module_from_spec(spec)
spec.loader.exec_module(check)

# Read the arithmetic inequalities of the finite replay so that the proof
# budget and the finite tests use the same coefficients. Only integer
# arithmetic, the single cardinality, and max(a,b) occur in these clauses.
def clause(fun,key):
    candidates=[]
    for node in ast.walk(ast.parse(inspect.getsource(fun))):
        if key=="den" and isinstance(node,ast.Assign):
            if isinstance(node.targets[0],ast.Name) and node.targets[0].id==key:
                candidates.append(node.value)
        if key!="den" and isinstance(node,ast.Assert):
            names={z.id for z in ast.walk(node.test) if isinstance(z,ast.Name)}
            if key in names:
                candidates.append(node.test)
    assert len(candidates)==1, "check the scope of the arithmetic test"
    return candidates[0]

def value(expr,**data):
    def calc(z):
        if isinstance(z,ast.Constant) and type(z.value) is int:
            return F(z.value)
        if isinstance(z,ast.Name):
            return data[z.id]
        if isinstance(z,ast.Call) and not z.keywords:
            if z.func.id=="len" and len(z.args)==1:
                return len(calc(z.args[0]))
            if z.func.id=="max":
                return max(map(calc,z.args))
        if isinstance(z,ast.BinOp):
            a,b=calc(z.left),calc(z.right)
            if isinstance(z.op,ast.Add): return a+b
            if isinstance(z.op,ast.Sub): return a-b
            if isinstance(z.op,ast.Mult): return a*b
            if isinstance(z.op,ast.Pow) and b==2: return a*a
        if isinstance(z,ast.Compare) and len(z.ops)==1:
            a,b=calc(z.left),calc(z.comparators[0])
            if isinstance(z.ops[0],ast.LtE): return a<=b
            if isinstance(z.ops[0],ast.GtE): return a>=b
        raise ValueError(ast.dump(z))
    return calc(expr)

DEN=clause(check.test,"den")
W2=clause(check.visit_pass,"W2")
ENERGY=clause(check.visit_pass,"E")
LOSS=clause(check.test,"max")
GOAL=clause(check.test,"moves")

def scalar():
    # U=u/p, Z=z/p, Y=y. A and B are the normalized slacks in (6),(7).
    def slacks(U,Z,Y):
        return 2*U-1+2*Y*Z-U*U-Z*Z, 2*U-1+2*Y*Z-7*Y*Y
    # Total degree at most 2. Three points per coordinate certify the
    # polynomial identity everywhere by univariate interpolation.
    for U,Z,Y in product((-2,0,3),repeat=3):
        A,B=slacks(U,Z,Y)
        assert 9*A+6*B+(3*U-5)**2+(3*Z-5*Y)**2==10-17*Y*Y, "coupled energy identity failed"
    # For C>=1, (1/2-p)/(p*C)=den/(2C)-1/C is smallest at C=1.
    assert isinstance(DEN,ast.BinOp) and isinstance(DEN.op,ast.Mult)
    assert isinstance(DEN.left,ast.Constant) and isinstance(DEN.right,ast.Name) and DEN.right.id=="C"
    p=1/value(DEN,C=1)
    assert 1/(2*p)-1>=7, "walk probability misses the radial energy condition"
    assert F(10,17)<=F(4,5)**2
    # A>=0 gives Z<=2Y. These are upper bounds for Y, C*z and C*loss/D.
    ymax=F(4,5)
    zmax=2*p*ymax
    lossmax=zmax*zmax+ymax*zmax/2
    # A near-extreme point uses identical budgets in the two directions,
    # D=C=1. Assign the Cauchy upper bound in (8) to each directional loss.
    # The exact maximum under the published Q4 schedule also bounds
    # every attainable walk score there, independently of the proof.
    _,optimal=local(4)
    assert value(GOAL,C=1,edges=blocks(4),scale=1,moves=16*(len(optimal)-1),marks=0), "universal path rate contradicted by Q4 order"
    U,Z,Y=F(131,100),F(33,25),F(7,10)
    A,B=slacks(U,Z,Y)
    assert A>=0 and B>=0 and U>=1 and Y>0 and Z>0
    z=p*Z
    loss=z*z+Y*z/2
    assert value(W2,C=1,D=1,scale=1,W2=z*z), "far-peak claim fails on the coupled proof relaxation"
    assert value(ENERGY,C=1,D=1,scale=1,E=Y*Y), "energy claim fails on the coupled proof relaxation"
    assert value(LOSS,C=1,D=1,scale=1,a=loss,b=loss), "directional loss exceeds the proposed allowance"
    # Per unit of total degree, E[M]=p and E[K]<=2p*loss. The test
    # uses one edge, hence two units of degree on the right.
    assert value(GOAL,C=1,edges=[0],scale=1,moves=2*p,marks=4*p*loss), "proposed path rate exceeds the coupled proof certificate"
    assert value(ENERGY,C=1,D=1,scale=1,E=F(10,17)), "energy budget weaker than the elimination step"
    assert value(W2,C=1,D=1,scale=1,W2=zmax*zmax), "rounded peak exceeds the budget"
    assert value(LOSS,C=1,D=1,scale=1,a=lossmax,b=lossmax), "rounded directional loss exceeds the budget"
    # For arbitrary C the factor (1-4*lossmax/C) only increases.
    rate=p*(1-4*lossmax)
    assert value(GOAL,C=1,edges=[0],scale=1,moves=2*p,marks=4*p*lossmax), "rounded path certificate insufficient"
    assert rate==F(1,20), "the displayed walk budget no longer gives the stated rate"
    print("scalar witness",A,B,"directional loss",loss,"rate",p*(1-4*loss),"rounded",rate)

def floors():
    # K_(2,2C+1) has a single far vertex for a root on the side of
    # size two. Every short branch descends from this vertex. The tally
    # in (3) is exactly 2C+1, rather than 2C, times its peak squared.
    for C in (1,2,3,4,8,16):
        h=2*C+1
        edges=list(product((0,1),range(2,2+h)))
        level=[0,2]+[1]*h
        fn=check.visit_pass
        den=16*C
        fn(edges[:-1],level,0,C,den**(2*h),den)
        try:
            fn(edges,level,0,C,den**(2*h),den)
        except AssertionError as e:
            tr=e.__traceback__
            while tr.tb_next is not None:
                tr=tr.tb_next
            assert tr.tb_frame.f_code is fn.__code__
            assert "down[v]" in Path(fn.__code__.co_filename).read_text().splitlines()[tr.tb_lineno-1], "wrong level rejection"
        else:
            raise AssertionError("one extra downward neighbor admitted")
    print("level boundary",6,"valid and",6,"invalid")

Row=namedtuple("Row","den score hit extra")

def step(stay,go,u,v,den):
    # A row is indexed by starting vertex u and a remaining edge suffix.
    # The score is E[M-2K] inside the suffix. For each x, hit is the
    # probability of seeing x and extra is the expected extra mark count
    # when x was already visited before this suffix. All are numerators.
    n=len(stay.hit)
    scale=max(stay.den,go.den)
    a=(den-1)*(scale//stay.den)
    b=scale//go.den
    h=[a*f+b*g for f,g in zip(stay.hit,go.hit)]
    h[u]=den*scale
    e=[a*f+b*(g+j) for f,g,j in zip(stay.extra,go.extra,go.hit)]
    e[u]=0
    e[v]=a*stay.extra[v]
    # On moving, this first edge cannot itself earn marks inside the
    # suffix. Only u can be newly known to the rest of the walk.
    val=a*stay.score+b*(go.den+go.score-2*go.extra[u])
    assert len(h)==len(e)==n
    return Row(den*scale,val,h,e)

def suffix(n,edges,den):
    rows=[Row(1,0,[int(t==j) for j in range(n)],[0]*n) for t in range(n)]
    pairs=[]
    for u,v in reversed(edges):
        a,b=rows[u],rows[v]
        pairs.append((a,b))
        rows[u]=step(a,b,u,v,den)
        rows[v]=step(b,a,v,u,den)
    return rows,pairs[::-1]

def measure(path):
    first={}
    last={}
    for i,x in enumerate(path):
        first.setdefault(x,i)
        last[x]=i
    k=sum(1 for i,(s,t) in enumerate(zip(path,path[1:])) for x in first
          if x!=s and x!=t and first[x]<=i<last[x])
    return len(path)-1-2*k

def simple_ordered(path,edges):
    assert len(path)==len(set(path)), "repeated vertex survived erasure"
    rank={frozenset(e):i for i,e in enumerate(edges)}
    times=[rank[frozenset(e)] for e in zip(path,path[1:])]
    assert all(i<j for i,j in zip(times,times[1:])), "nonchronological path after erasure"

def decisions(n,edges,C=1,compare=False):
    # The denominator of a row is den to the longest possible number
    # of coin decisions ahead, bounded by den^m. Only two rows change per
    # edge. Save those old rows and reuse them in a single forward scan.
    den=16*C
    rows,pairs=suffix(n,edges,den)
    scores=[F(r.score,r.den) for r in rows]
    if compare:
        assert C==1
        for j in range(n):
            assert scores[j]==F(check.guarantee(n,edges,j,[]),den**(2*len(edges)+1)), "different conditional scores by start"
    rate=F(2*len(edges),20*C*n)
    assert sum(scores)>=n*rate, "uniform-start walk misses target"
    current=max(scores)
    path=[scores.index(current)]
    # debt[x] counts uncharged moves after the first x and since the
    # latest x. They acquire marks only if x is visited again.
    debt={path[0]:0}
    past=0
    def score(row,a,owed):
        return a+F(row.score-2*sum(r*row.hit[x]+row.extra[x] for x,r in owed.items()),row.den)
    fixed=[]
    for (u,v),(a,b) in zip(edges,pairs):
        if path[-1]==v:
            a,b,u,v=b,a,v,u
        if path[-1]!=u:
            fixed.append(0)
            continue
        wait=score(a,past,debt)
        next_debt={x:r+int(x!=u) for x,r in debt.items()}
        next_debt[v]=0
        next_past=past+1-2*debt.get(v,0)
        move=score(b,next_past,next_debt)
        assert den*current==(den-1)*wait+move, "suffix averaging or outstanding mark error"
        if compare:
            for tail,s in ((0,wait),(den,move)):
                q=check.guarantee(n,edges,path[0],fixed+[tail])
                assert F(q,den**(2*len(edges)+1))==s, "different branch scores by prefix"
        if move>wait:
            debt=next_debt
            past=next_past
            path.append(v)
            fixed.append(den)
            current=move
        else:
            fixed.append(0)
            current=wait
    assert measure(path)==past==current, "final marked score disagrees with the trail"
    result=check.erase(path)
    simple_ordered(result,edges)
    assert len(result)-1>=current>=rate, "actual path misses the rate"
    depth=max(r.den for r in rows)
    assert depth<=den**len(edges)
    print("suffix",n,len(edges),"C",C,"walk",len(path)-1,"path",len(result)-1,
          "row entries",2*n*(n+2*len(edges)),"max denominator bits",depth.bit_length())

def test_suffix():
    rng=Random(93757)
    for d in (2,3,4,7,8,9):
        q=check.four_order() if d==4 else check.cube(d)
        if d!=4:
            rng.shuffle(q)
        decisions(1<<d,q,compare=d<=4)
        if d in (3,7):
            decisions(1<<d,[e for e in q if rng.random()<.72],compare=d==3)
    # A single Euler circuit stresses the largest possible denominator.
    tour=[]
    stack=[0]
    nxt=[set() for _ in range(64)]
    for a,b in check.cube(6):
        nxt[a].add(b)
        nxt[b].add(a)
    while stack:
        u=stack[-1]
        if nxt[u]:
            v=min(nxt[u])
            nxt[u].remove(v)
            nxt[v].remove(u)
            stack.append(v)
        else:
            tour.append(stack.pop())
    assert tour[0]==tour[-1] and len(tour)==193
    assert len(check.erase(tour))==1 and measure(tour)<=0
    decisions(64,list(zip(tour,tour[1:])))
    # Dense noncube example reaching the allowed maximum 2*C at level 2.
    q=list(product(range(24),range(24,48)))
    rng.shuffle(q)
    decisions(48,q,C=12)

def blocks(d):
    if d==4:
        return check.four_order()
    return sorted(check.cube(d),key=lambda e:e[0]^e[1])

def local(d):
    edges=blocks(d)
    n=1<<d
    # Descend through increasing incident edges in the time DAG. Also
    # retain trails with repetitions to check the walk score additivity.
    places=[[] for _ in range(n)]
    for t,(u,v) in enumerate(edges):
        places[u].append((t,v))
        places[v].append((t,u))
    def trails(P,t):
        yield P
        for i,w in places[P[-1]]:
            if i>t:
                yield from trails(P+[w],i)
    all_trails=[P for s in range(n) for P in trails([s],-1)]
    return all_trails,max((p for p in all_trails if len(p)==len(set(p))),key=len)

UPPER_RATE=F(3,4)

def four_lower():
    # At any vertex select an edge that is second in its own star.
    # A cube automorphism puts this edge at 0--1. Enumerate every
    # relative order on the two stars with that rank restriction.
    edges=[e for e in check.cube(4) if 0 in e or 1 in e]
    assert len(edges)==7
    total=0
    for order in permutations(edges):
        t=order.index((0,1))
        if sum(0 in e for e in order[:t])!=1:
            continue
        assert any(len(set(a+b))==4 and (u in a and v in b)
                   for u,v in ((0,1),(1,0)) for a in order[:t] for b in order[t+1:]), "local increasing triple missing"
        total+=1
    assert total==1260
    assert ceil(4*UPPER_RATE)>=3, "upper formula contradicted by universal Q4 path"
    print("forced three-step paths",total)

def cartesian():
    # Every edge in a block precedes every edge in the next block.
    # Each block sees one increasing trail among translated copies of
    # its factor. The best simple paths concatenate without repetition.
    pairs=[local(d) for d in range(1,5)]
    lengths=[len(path)-1 for _,path in pairs]
    assert lengths==[1,2,3,3], "wrong longest path on a Cartesian factor"
    trails,best=pairs[-1]
    add=0
    measures=[measure(P) for P in trails]
    strict=0
    for P,m in zip(trails,measures):
        if len(set(P))<len(P) and m==len(check.erase(P))-1:
            strict+=1
        for T,l in zip(trails,measures):
            path=[v+16*T[0] for v in P]+[P[-1]+16*w for w in T[1:]]
            assert measure(path)==m+l, "marks failed to split across Cartesian blocks"
            add+=1
    assert strict, "no tight erasure debit found"
    # Construct a full path on a specified order of Q_257. A contact's
    # global rank is the tuple (block, local rank, inactive bits).
    d=257
    factors=[4]*(d//4)+[d%4]
    paths=[pairs[h-1][1] for h in factors]
    v=sum(P[0]<<(4*i) for i,P in enumerate(paths))
    seen={v}
    prev=(-1,-1,-1)
    for i,(h,P) in enumerate(zip(factors,paths)):
        table={frozenset(e):t for t,e in enumerate(blocks(h))}
        for x,y in zip(P,P[1:]):
            assert ((v>>(4*i))&((1<<h)-1))==x
            outside=v^(x<<(4*i))
            w=outside^(y<<(4*i))
            tag=(i,table[frozenset((x,y))],outside)
            assert (v^w).bit_count()==1 and w not in seen and tag>prev
            seen.add(w)
            prev=tag
            v=w
    assert len(seen)-1==ceil(UPPER_RATE*d)
    # Verify the bounded remainders in the linear upper certificate,
    # including dimensions above the crossover with d/log_2(d).
    for k in (1,2,17,64,1<<18,1<<28):
        for r in range(4):
            d=4*k+r
            h=k*lengths[3]+(lengths[r-1] if r else 0)
            assert h==ceil(UPPER_RATE*d) and 0<=4*h-3*d<4, "Cartesian ceiling certificate failed"
    print("Q4 trail pairs",add,"tight erased",strict,"Q257 path",len(seen)-1)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    scalar()
    floors()
    four_lower()
    cartesian()
    test_suffix()
