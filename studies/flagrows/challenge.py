"""Independent finite cut and child-contract challenge.
Usage: python3 challenge.py paper.md [upstream/Submission]
Optional second path compares all 42 constants to M39.lean.
"""
from itertools import permutations
from fractions import Fraction as F
from pathlib import Path
from collections import Counter,defaultdict
import re,sys

if not __debug__:
    raise SystemExit("checks need assertions enabled")
if len(sys.argv)==1:
    sys.argv.append(str(Path(__file__).with_name("paper.md")))

def costs():
    rows=[]
    for s in Path(sys.argv[1]).read_text().splitlines():
        if re.match(r'^\| \.\d+ \| (?:\.|0)',s):
            try:
                r=tuple(F(x.strip()) for x in s.split('|')[1:-1])
            except ValueError:
                continue
            if len(r)==7:
                rows.append(r)
    assert len(rows)==6,'six families'
    if len(sys.argv)>2:
        src=(Path(sys.argv[2])/'M39.lean').read_text()
        names='Stop2 AnchorL2 AnchorR2 AnchorW0_2 AnchorW1_2 AnchorD0_2 AnchorD1_2'.split()
        for label,col in zip(names,zip(*rows)):
            part=src.split('def srFam'+label+' ')[1].split('\n\n')[0]
            out=[F(int(a),int(b or 1)) for a,b in re.findall(r'=> (\d+)\s*(?:/ (\d+))?',part)]
            assert len(out)==6 and tuple(out)==col,'mismatched schedule '+label
        print('Child contract compares all 42 schedule constants.')
    nu,J=F(33,6250),F(599,199401)
    H=3-nu+J
    p,c,y,t=map(F,['.33109801953','.98996731436','.00304768512','.01003268562'])
    assert min(1-t-c,1-y-c*(1-nu),1-c*(1+J))>0
    assert p<c*(1-nu-rows[-1][0])
    left=0
    for stop,l,r,w,u,d,f in rows:
        assert l<=left<stop<=r
        for X in (left,stop):
            W=((X-l)*u+(r-X)*w)/(r-l)
            D=((X-l)*f+(r-X)*d)/(r-l)
            assert D<=W and c*W<p
            assert max(2-nu-X,2+J-X)<H-X-D
        left=stop
    n=0
    for k in range(1,257):
        for e in range(int(F(79,250)*k)+1):
            x=F(e,k)
            active=next(row for row in rows if x<=row[0])
            _,l,r,w,u,d,f=active
            assert l<=x<=r
            assert int((1-x)*k)==k-e
            assert int((1-nu-x)*k)==int((1-nu)*k)-e
            assert (1 << int((1-nu-x)*k))*(1<<e) == 1<<int((1-nu)*k)
            n+=1
    assert n==10523,'dyadic cut census'
    print(n,'dyadic cuts pass.')

def gather(a,parts):
    return sum(((a>>b)&1)<<q for q,b in enumerate(parts))

def cases():
    # Three bucket bits, three target bits, two slots, seven columns.
    # Order eight projected to order two, nontrivial masks and ownership.
    tally=Counter()
    for rank,perm in enumerate(permutations(range(6))):
        src=[a for a in perm[:3] if a<3]
        row=[a for a in perm[3:] if a>=3]
        scross=[a for a in perm[3:] if a<3]
        e=len(scross)
        assert len(src)==len(row)==3-e
        sx,rx=src[:1],row[:1]
        xor=1+rank%63
        edges=[]
        for v in range(64):
            w=gather(v^xor,perm)^xor
            if w==v or v%7==0 or w%9==0:
                continue
            for h in range(2):
                k=2*(v%8)+h
                if k>=15 or (k+v//8)%5==0:
                    continue
                phase=lambda a:(a*a+rank*a+3*a**3)%8
                x=(k*7+3*(v//8))%8
                d=(phase(w)-phase(v)-x)%8
                edges.append((v,w,k,d))
        def Y(k,j):
            return (k+j*(k//2)+1)%8
        def Z(i,j):
            return (i*i+2*j+i*j)%8
        actual=Counter()
        decoded=Counter()
        for slab in (0,1):
            rect=defaultdict(list)
            for v,w,k,d in edges:
                key=(gather(v,sx),gather(v,rx),gather(v,scross))
                rect[key].append((v,w,k,d))
            for key,entries in rect.items():
                target,slot={},{}
                inv=defaultdict(list)
                for v,w,k,d in entries:
                    a=gather(v,row[len(rx):])
                    b=2*gather(v,src[len(sx):])+k%2
                    assert target.setdefault(a,w//8)==w//8,'row depends on hidden bits'
                    assert slot.setdefault(b,k)==k,'name depends on hidden bits'
                    inv[a,b,d%2].append((v,w,d))
                    for j in range(slab,7,2):
                        if (k+j)%3 and (w//8+j)%4 and (Y(k,j)-Z(w//8,j))%8==d:
                            actual[v,w,k,j]+=1
                for a,i in target.items():
                    for b,k in slot.items():
                        p=[inv.get((a,b,d),[]) for d in range(2)]
                        assert sum(map(len,p))<=1<<e,'per-h demand cap'
                        for j in range(slab,7,2):
                            if (k+j)%3==0 or (i+j)%4==0:
                                continue
                            rhs=(Y(k,j)-Z(i,j))%8
                            choices=p[rhs%2]
                            if len(choices)>1:
                                tally['collided']+=1
                            for v,w,d in choices:
                                tally['projected']+=1
                                if d==rhs:
                                    decoded[v,w,k,j]+=1
        assert actual==decoded,'lost or repeated record'
        tally['actual']+=sum(actual.values())
        tally['e='+str(e)]+=1
    assert tally['projected']>tally['actual']>0 and tally['collided']>0
    assert (tally['projected'],tally['actual'],tally['collided'])==(75056,18679,16202),'record census'
    print('All 720 six-bit permutations:',sorted(tally.items()))

if __name__=='__main__':
    costs()
    cases()
