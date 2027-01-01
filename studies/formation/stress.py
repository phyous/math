"""Independent 16-robot execution test. Python >=3.10. Run alongside check.py.

A position is a Gaussian integer. Each round has one common denominator.
The scheduler sees the instructions but the geometric planner sees only
the snapshot multiset. Robots know just their own label and local axes.
The tests are finite. They are not the universal termination proof.
"""
from collections import Counter, namedtuple
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd, isqrt, lcm
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
spec=spec_from_file_location("published",Path(__file__).with_name("check.py"))
check=module_from_spec(spec)
spec.loader.exec_module(check)

N = 16
BINS = (2, 2, 12)
counts = Counter()

def add(x, y):
    return (x[0]+y[0], x[1]+y[1])

def sub(x, y):
    return (x[0]-y[0], x[1]-y[1])

def times(x, r):
    return (r*x[0], r*x[1])

def mul(x, y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])

def turn(x):
    return (-x[1], x[0])

def inv(x):
    return (x[0], -x[1])

def length2(x):
    return x[0]**2+x[1]**2

def sq(x, y):
    return length2(sub(x, y))

def norm(x):
    a = isqrt(length2(x))
    assert a*a == length2(x) and a, "simulation requires rational radii at radial preparation"
    return a

def compress(robots):
    offsets = tuple(sub(x, robots[0]) for x in robots)
    d = gcd(*(v for x in offsets for v in x)) or 1
    return tuple((x//d,y//d) for x,y in offsets)

def line(g):
    return (0, 1, -g)

def done(sites, g):
    if sorted(sites.values()) != [2,2,12]:
        return False
    c, = [x for x in sites if sites[x]==12]
    a,b = [sub(x,c) for x in sites if x != c]
    return a==times(b,-g) or b==times(a,-g)

def symmetry(sites):
    # A noncentral orbit has order dividing the noncentral population.
    # Search the exact images of one farthest site.
    c = tuple(sum(p[i]*a for p,a in sites.items()) for i in (0,1))
    pts = {sub(times(p,N),c):a for p,a in sites.items()}
    x = max(pts,key=length2)
    if x==(0,0):
        return 0, c
    r = length2(x)
    k = sum(all(pts.get((v[0]//r,v[1]//r))==a and not v[0]%r and not v[1]%r
                for u,a in pts.items() for v in [mul(mul(u,inv(x)),y)])
            for y in pts if length2(y)==r)
    return k, c

def canonical(sites):
    # Normalize every oriented diameter to (0,1). All denominators agree.
    pairs = list(permutations(sites,2))
    d = max(sq(x,y) for x,y in pairs)
    def key(pair):
        x,y = pair
        return sorted((mul(sub(z,x),inv(sub(y,x))),sites[z]) for z in sites)
    x,y = min((p for p in pairs if sq(*p)==d),key=key)
    v = sub(y,x)
    order = sorted(sites,key=lambda z:mul(sub(z,x),inv(v)))
    return order,v

def sat_masks(piles):
    return [1<<i for i,x in enumerate(piles) if x==2] + [
        (1<<i)|(1<<j) for i,j in combinations(range(len(piles)),2) if piles[i]==piles[j]==1]

def fill(order, sites, Y, den):
    # Every source already on the target must stay there.
    locks = {times(x,den):i for i,x in enumerate(order)}
    forced = [locks.get(y) for y in Y]
    room = (12,2,2)
    if any(i is not None and sites[order[i]]>room[j] for j,i in enumerate(forced)):
        return None
    @lru_cache(None)
    def visit(i, caps):
        if i==len(order):
            return () if caps==(0,0,0) else None
        for t,b in enumerate(caps):
            if i in forced and forced[t]!=i:
                continue
            a = sites[order[i]]
            if b<a:
                continue
            ans = visit(i+1,caps[:t]+(b-a,)+caps[t+1:])
            if ans is not None:
                return (t,)+ans
        return None
    ans = visit(0,room)
    if ans is None:
        return None
    return {x:Y[j] for x,j in zip(order,ans)}

def far(x, cloud):
    return min(sq(x,y) for y in cloud)>100*max((sq(y,z) for y,z in combinations(cloud,2)),default=0)

Plan = namedtuple("Plan","phase score den destinations")
def asymmetric(sites, g, order, v, marker):
    cloud = [x for x in order if x!=marker]
    dest = line(g)
    best = None
    def propose(Y,d):
        nonlocal best
        occupied = {times(x,d):x for x in cloud}
        score = sum(sites[occupied[y]] for y in Y if y in occupied)
        if best and score<=best[0]:
            return
        if any(y in occupied and sites[occupied[y]]>2 for y in Y[1:]):
            return
        mapping = fill(order,sites,Y,d)
        if mapping and far(times(marker,d),set(occupied)|set(Y)):
            best = (score,d,mapping)
    for x,y in combinations(cloud,2):
        for a,b in permutations(dest,2):
            u = times(sub(y,x),6//(b-a))
            propose(tuple(add(times(x,6),times(u,j-a)) for j in dest),6)
    # A tiny copy through the only pinned site also covers every
    # placement with just one match. The copy avoids all other sites.
    for x in cloud:
        if best and sites[x]<=best[0]:
            continue
        for a in dest:
            d = 2
            while True:
                Y = tuple(add(times(x,d),times(v,j-a)) for j in dest)
                U = set(times(y,d) for y in cloud)
                if len(U&set(Y))==1 and far(times(marker,d),U|set(Y)):
                    propose(Y,d)
                    break
                d *= 2
    if not best:
        return None
    score,d,mapping = best
    missed = next((x for x in cloud if times(x,d)!=mapping[x]),marker)
    return Plan("marker" if missed==marker else "cloud",score,d,{missed:mapping[missed]})

def doubled(sites,c,g,m):
    # Symmetric search uses positions relative to c and scaled by N.
    scaled = {sub(times(x,N),c):x for x in sites}
    pole = max(scaled,key=length2)
    r = length2(pole)
    pairs = []
    for u in scaled:
        if u==(0,0):
            continue
        if mul(u,inv(pole))>(0,0):
            pairs.append(u)
    pairs.sort(key=lambda u:mul(u,inv(pole)))
    cloud = [x for x in pairs if x!=pole]
    is_marker = (g==1 and len(sites)>2 and
                 all((100*N)**2*length2(x)<=r for x in cloud))
    if is_marker:
        choices = sat_masks([sites[scaled[u]] for u in pairs])
        if choices:
            best = None
            for mask in choices:
                marked = [x for i,x in enumerate(pairs) if (mask>>i)&1]
                align = max((x for x in marked if x!=pole),
                            key=lambda x:sites[scaled[x]],default=None)
                score = sites.get(scaled.get((0,0)),0)+(2*sites[scaled[align]] if align else 0)
                if not best or score>best[0]:
                    best = score,marked,align
            score,marked,align=best
            d = 1
            if align is None:
                d = 2
                while d<100*N or any(pole==times(x,d) for x in cloud):
                    d *= 2
            x = next((x for x in cloud if x!=align),pole)
            u = (times(align,d) if align else pole) if x in marked else (0,0)
            return Plan("marker" if x==pole else "cloud",score,d*N,
                        {scaled[times(x,j)]:add(times(c,d),times(u,j)) for j in (-1,1)})
    if (0,0) not in scaled and len(pairs)>=m:
        # The only possible symmetric launch for these two headline targets.
        assert g==1 and len(pairs)==8, "impossible rotational launch"
        x = pairs[0]
        d = 1
        while d*d*length2(x)<(200*N)**2*r:
            d *= 2
        return Plan("launch",-1,N,{scaled[times(x,j)]:add(c,times(x,j*d)) for j in (-1,1)})
    return None


def prepare(sites,k,c,v,m):
    # Compute a small, invariant rational step. To within 4 epsilon,
    # a putative approximate rotation preserves every pair distance and
    # orientation exactly by the two gaps below. Its angle is then fixed
    # since distinct rotations of orders <= N differ by >= 4/N^2 in norm.
    pts = {x:sub(times(x,N),c) for x in sites}
    ranks = sorted({sq(x,y) for x,y in combinations(pts.values(),2)}|{0})
    gap = min(b-a for a,b in zip(ranks,ranks[1:]))
    for a,b,z in combinations(pts.values(),3):
        area = abs(mul(inv(sub(a,z)),sub(b,z))[1])
        if area:
            gap=min(gap,area)
    gap = min([gap]+[length2(x) for x in pts.values() if x!=(0,0)])
    d = 128*N*N
    while gap*d<=128*ranks[-1]:
        d *= 2
    if k==1:
        return Plan("scatter",-1,m*d,{x:v for x in sites})
    if (0,0) in pts.values():
        z, = [x for x in sites if pts[x]==(0,0)]
        return Plan("center",-1,N*d,{z:norm(min((t for t in pts.values() if t!=(0,0)),key=length2))})
    # Tested radial inputs have rational radii. This is checked, not rounded.
    rad = {x:norm(z) for x,z in pts.items()}
    q = lcm(*rad.values())
    tangential = len(sites)>=3 and all(mul(x,inv(y))[1]==0 for x,y in combinations(pts.values(),2))
    w = min(rad.values())
    source = {x:times(turn(z) if tangential and rad[x]==w else z,w*q//rad[x])
              for x,z in pts.items()}
    return Plan("tangent" if tangential else "radial",-1,m*d*q*N,source)

def plan(sites,g,m):
    if done(sites,g):
        return 1 if g==2 else 2, Plan("stop",N,1,{})
    k,c = symmetry(sites)
    if not k:
        return 0,Plan("pile",-1,1,{})
    if k==1:
        order,v=canonical(sites)
        if len(order)>=3:
            for x in order:
                cloud = [y for y in order if y!=x]
                if min(sq(x,y) for y in cloud)<=100*sq(cloud[0],cloud[1]):
                    continue
                if far(x,cloud):
                    p = asymmetric(sites,g,order,v,x)
                    if p:
                        return k,p
        if len(order)>=m:
            x=max(order,key=lambda p:sites[p])
            return k,Plan("launch",-1,1,{x:add(x,times(v,100))})
        return k,prepare(sites,k,c,v,m)
    if k==2:
        p=doubled(sites,c,g,m)
        if p:
            return k,p
    return k,prepare(sites,k,c,None,m)

def execute(x,prog,axis,p):
    # Called separately for each robot. No other program labels supplied.
    y = times(x,p.den)
    if p.phase=="pile":
        return y if prog==1 else add(y,axis)
    if x not in p.destinations:
        return y
    u=p.destinations[x]
    if p.phase=="center":
        assert norm(axis)>0 and u%norm(axis)==0, "central-frame denominator"
        return add(y,times(axis,u//norm(axis)))
    if p.phase in {"tangent","radial","scatter"}:
        return add(y,times(u,prog))
    return u

def frame_challenge(x,g,m,labels,p,k,i):
    # Re-read the snapshot in rotated, rescaled private coordinates.
    if p.phase in {"pile","center","stop"}:
        return
    a=(3,4) if i%2 else (-12,5)
    local=tuple(mul(a,sub(y,x[i])) for y in x)
    k1,p1=plan(Counter(local),g,m)
    assert (k1,p1.phase,p1.score)==(k,p.phase,p.score),"private-frame phase disagreement"
    for t,y in enumerate(local):
        dl=sub(execute(y,labels[t],(1,0),p1),times(y,p1.den))
        dw=sub(execute(x[t],labels[t],(1,0),p),times(x[t],p.den))
        assert times(dl,p.den)==times(mul(a,dw),p1.den),"private-frame destination disagreement"
    counts["frame"]+=1

def transitions(x,labels,axes,g,m,k,p,how,r):
    dest=tuple(execute(y,j,a,p) for y,j,a in zip(x,labels,axes))
    origin=tuple(times(y,p.den) for y in x)
    moves = [i for i in range(N) if origin[i]!=dest[i]]
    assert moves, "non-goal snapshot cannot stall at full activation"
    if len(moves)<N:
        # Add one adversarial idle round. The same instructions recur.
        assert all(dest[i]==origin[i] for i in range(N) if i not in moves)
        counts["idle"]+=1
    if how=="branch":
        # Every nonempty partial activation up to permutations of robots
        # with equal source and destination. No other label is consulted.
        classes={}
        for i in moves:
            classes.setdefault((origin[i],dest[i]),[]).append(i)
        groups=list(classes.values())
        choices=([i for group,h in zip(groups,ns) for i in group[:h]]
                 for ns in product(*(range(len(y)+1) for y in groups)) if sum(ns)>0)
    elif how=="full" or p.phase=="pile":
        choices=[moves]
    elif how=="partial":
        if p.phase in ("tangent","radial","scatter","center"):
            choices=[moves]
        else:
            choices=[[moves[r%len(moves)]]]
    elif how=="break":
        choices=[moves[:max(1,len(moves)//2)] if r==0 else moves]
    else:
        raise ValueError(how)
    for indices in choices:
        new=tuple(dest[i] if i in indices else origin[i] for i in range(N))
        y=compress(new)
        sites=Counter(y)
        knew,pnew=plan(sites,g,m)
        counts[p.phase]+=1
        counts["strict subset"]+=len(indices)<len(moves)
        counts["moved"]+=len(indices)
        if p.phase!="pile" and pnew.phase!="stop":
            assert knew and k%knew==0, "rotation order rose or changed incompatibly"
            counts["symmetry drop"]+=knew!=k
        if p.phase in {"marker","cloud","launch"} and knew==k and pnew.phase!="stop":
            assert pnew.phase in {"marker","cloud"}, "lost reference under partial activation"
            if p.phase!="launch":
                assert pnew.score>=p.score+len(indices), "marker score failed strict progress"
                counts["score"]+=1
        if p.phase in {"tangent","radial","scatter"}:
            assert len(sites)>=len(set(x)), "preparation merged occupied sites"
        if p.phase=="center" and knew==k:
            assert Counter(x)[next(iter(p.destinations))] > new.count(
                times(next(iter(p.destinations)),p.den)), "center did not empty"
        yield y,knew,pnew

def walk(name,x,labels,g,m,how,axes=None,frames=False):
    assert sorted(set(labels))==list(range(1,m+1)), "test did not use every program"
    axes=axes or [(1,0)]*N
    k,p=plan(Counter(x),g,m)
    for r in range(100):
        if p.phase=="stop":
            assert done(Counter(x),g), "stopped away from the prescribed multiset"
            # Repeating full activation is a fair infinite stationary suffix.
            assert all(execute(x[i],labels[i],axes[i],p)==x[i] for i in range(N)), "goal not stationary"
            counts["completed"]+=1
            return r
        if frames:
            frame_challenge(x,g,m,labels,p,k,r%N)
        (x,k,p),=transitions(x,labels,axes,g,m,k,p,how,r)
    raise AssertionError(("failed to form target",name,p.phase))

def atlas(start,labels,g,m):
    # At fixed order, marker instructions are independent of labels.
    # Cache states up to translation and scale. At a symmetry loss take
    # one representative continuation under a fair full schedule.
    seen={}
    initial=symmetry(Counter(start))[0]
    def visit(x,k,p):
        if p.phase=="stop":
            assert done(Counter(x),g), "atlas stopped off target"
            return 0
        if k<initial:
            counts["drop continuation"]+=1
            walk("dropped symmetry",x,labels,g,m,"full")
            return 0
        assert k in (1,2) and p.phase in {"launch","cloud","marker"}, "outside marker atlas"
        key=tuple(sorted(compress(sorted(x))))
        if key in seen:
            assert seen[key]>=0, "cyclic marker execution"
            return seen[key]
        seen[key]=-1
        ans=1+max(visit(y,h,t) for y,h,t in transitions(x,labels,[(1,0)]*N,g,m,k,p,"branch",0))
        seen[key]=ans
        return ans
    depth=visit(start,*plan(Counter(start),g,m))
    counts["atlas states"]+=len(seen)
    assert depth<=N+1, "marker exceeded strict score budget"
    return len(seen),depth


def partitions(total,largest):
    if total==0:
        yield ()
    for a in range(min(largest,total),0,-1):
        for b in partitions(total-a,a):
            yield (a,)+b

def lower(g):
    # Two independent impossibility searches. One physically locks each
    # label, the other repeats a surjective labeling around a regular polygon.
    # A multisite collinear target admits at most a half-turn.
    Y = Counter({(0,0):12, (1,0):2, (-g,0):2})
    target_k,_=symmetry(Y)
    rows=list(partitions(N,N))
    failed=[]
    for m in range(1,N+1):
        bad=next((a for a in rows if len(a)==m and
                  not any(x&y==0 for x in sat_masks(a) for y in sat_masks(a))),None)
        if bad:
            failed.append(("locked",bad))
            continue
        impossible=next((d for d in range(2,N+1) if N%d==0 and N//d>=m and target_k%d),None)
        if impossible:
            failed.append(("rotation",impossible))
            continue
        break
    assert len(failed)==m-1 and (failed[-1][0]=="locked" if g==1 else failed[-1]==("rotation",2)), "missing last impossibility witness"
    assert check.mas(BINS,target_k)==m, "program threshold disagrees with locked-stack and rotational obstruction search"
    return m,failed[-1],[x for x in rows if len(x)==m]

def repeated(positions,amounts):
    return tuple(z for z,a in zip(positions,amounts) for _ in range(a))

def locked_rotation():
    # A concrete mirrored execution at eight programs. Each pair sees
    # identical private snapshots even after the first total collision.
    # Equality of inputs is the obstruction for arbitrary programs.
    x=[(1,0)]*8+[(-1,0)]*8
    for _ in range(18):
        inputs=[]
        new=[]
        for i,a in enumerate(x):
            j=i%8+1
            sign=1 if i<8 else -1
            local=tuple(sorted(times(sub(b,a),sign) for b in x))
            inputs.append((j,local))
            if len(set(local))==2:
                # In this mirrored two-site configuration both stacks
                # head to the midpoint.
                u=next(p for p in local if p!=(0,0))
                assert not (u[0]%2 or u[1]%2)
                step=(u[0]//2,u[1]//2)
            elif len(set(local))==1:
                step=(j,j*j)
            else:
                step=local[j-1]
            new.append(add(a,times(step,sign)))
        assert inputs[:8]==inputs[8:], "opposite robots no longer indistinguishable"
        assert all(new[t]==times(new[t+8],-1) for t in range(8)), "synchronous rotational obstruction failed"
        assert not done(Counter(new),2), "unequal satellites admitted a half-turn"
        counts["mirror lock"]+=1
        x=new

def challenge():
    locked_rotation()
    for g in (1,2):
        m,witness,rows=lower(g)
        ends=[]
        for i,a in enumerate(rows):
            labels=repeated(range(1,m+1),a)
            pos=[(0,0)]+[(2*t+1,t*t) for t in range(1,m)]
            x=repeated(pos,a)
            axes=[z if z!=(0,0) else (0,1) for z in x]
            start=[(0,0)]*N
            for mode in ("full","partial"):
                ends.append(walk("one site",start,labels,g,m,mode,axes,frames=(i==0)))
            # The canonical marker may be launched partially. Exhaust each
            # equivalence class of activations thereafter on large stacks.
            a0,b0=atlas(x,labels,g,m)
            if i==0: print("largest starting stack marker atlas",g,a0,b0)
        labels=[i%m+1 for i in range(N)]
        starts=[
            ("asymmetric",[(0,0)]*6+[(2,0)]*10),
            ("center",[(0,0)]*4+[(3,0)]*6+[(-3,0)]*6),
            ("collinear",[(1,0)]*4+[(3,0)]*4+[(-1,0)]*4+[(-3,0)]*4),
            ("quarter turn",[(1,0)]*4+[(0,1)]*4+[(-1,0)]*4+[(0,-1)]*4),
            ("two poles",[(x,0) for x in range(1,9)]+[(-x,0) for x in range(1,9)]),
            ("valid pair marker",[(2,0),(-2,0)]+[(10000,0)]*2+[(-10000,0)]*2+[(0,0)]*10),
        ]
        for name,start in starts:
            if name in ("two poles","valid pair marker") and g==1:
                print("rotational marker atlas",name,atlas(start,labels,g,m))
            for mode in ("full","partial","break"):
                trial=labels[:]
                if name=="quarter turn" and m==8:
                    trial[0],trial[5]=trial[5],trial[0]
                ends.append(walk(name,start,trial,g,m,mode,frames=(mode=="full")))
        print("target offset",g,"first unexcluded programs",m,"last lower witness",witness,
              "surjective class partitions",len(rows),"executions",len(ends),"max nonidle rounds",max(ends))
    for key in ("symmetry drop","score","frame","center","tangent","radial","scatter",
                "launch","cloud","marker","strict subset","idle","atlas states"):
        assert counts[key], "unexecuted adversarial branch "+key
    print(dict(sorted(counts.items())))

if __name__=="__main__":
    challenge()
