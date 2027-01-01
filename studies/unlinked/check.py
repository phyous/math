"""Independent finite checks for unlinked regression. Python 3.11+, standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial, isqrt, prod


def signs(weights):
    return tuple(sum(s*x for s,x in zip(t,weights)) for t in product((-1,1),repeat=len(weights)))


def inspect(rows):
    """Test the maximum property recursively within a partition by maximizing column."""
    n=len(rows[0])
    assert len(rows)<=factorial(n)
    if not n:
        return
    maxima=list(map(max,zip(*rows)))
    active=[j for j,m in enumerate(maxima) if m>0]
    if not active:
        assert len(rows)==1
        return
    groups=defaultdict(list)
    for row in rows:
        matching=[j for j in active if row[j]==maxima[j]]
        assert matching
        j=matching[0]
        groups[j].append(row[:j]+row[j+1:])
    for child in groups.values():
        inspect(child)


def exact_pmf(laws,slots):
    # Row r represents standardized coefficients r_i * sd(law_i).
    # Store shifted counting polynomials at a radix larger than total mass.
    # Symmetry between attainable endpoints recovers the center after multiplication.
    # Duplicate support values count.
    shift=prod(map(len,laws)).bit_length()
    tables=[]
    for law in laws:
        assert Counter(law)==Counter(-x for x in law)
        lo=min(law)
        tables.append([sum(1<<(shift*r*(x-lo)) for x in law) for r in range(slots)])
    classes=defaultdict(list)
    for r in product(range(slots),repeat=len(laws)):
        code=prod(w[i] for w,i in zip(tables,r))
        classes[code].append(r)
    for rows in classes.values():
        inspect(rows)
    return len(classes),max(map(len,classes.values()))


def enumeration():
    A=signs([1])
    B=signs([1,2])
    C=signs([1,2,4])
    D=signs([1,3])
    E=signs([1,1,1])
    F=(-2,-1,0,1,2)
    G=(-1,0,0,0,0,1)  # Normalized fourth moment exactly three
    cases=[(A,)*5,(A,B,C,D,E),(B,C,B,A,D),(G,G,G,F,F),(A,B,E,F,G),
           (F,E,E,D,C),(C,E,D,A,G),(G,)*5]
    assert sum(x**4 for x in G)*len(G)==3*sum(x*x for x in G)**2
    total=0
    for laws in cases:
        n,m=exact_pmf(laws,6)
        total+=n
        if len(set(laws))==1:
            assert m==factorial(5) and n==comb(10,5)
    assert exact_pmf([G,G],16)==(comb(17,2),2)
    print("Exact finite laws:",len(cases)*6**5+16**2,"rows,",total+comb(17,2),"response classes")


def blocks():
    # Compare the full set of hidden scales and the Gaussian variance by squares.
    t=Q(1,4)
    weights=[tuple(t**(2*j) for j in range(k)) for k in range(1,8)]
    scales=[sum(b) for b in weights]
    target=[t**(2*j) for j in range(sum(map(len,weights)))]
    seen=set()
    for order in permutations(range(7)):
        r=[0]*7
        i=0
        for j in order:
            r[j]=t**(2*i)*scales[j]
            i+=len(weights[j])
        flat=[r[j]*v/scales[j] for j in range(7) for v in weights[j]]
        assert sorted(flat)==sorted(target)
        assert sum(r)==sum(target)
        seen.add(tuple(sorted(r)))
    assert len(seen)==factorial(7)
    assert tuple(sorted([scales[0],t**2*scales[1]])) != tuple(sorted([t**4*scales[0],scales[1]]))
    # A minimal-support instance by direct discrete Gaussian-mixture centers.
    for order in permutations([1,2,3]):
        raw=[]
        i=0
        for m in order:
            raw.append(signs([4**(5-i-j) for j in range(m)]))
            i+=m
        atoms=Counter(map(sum,product(*raw)))
        assert len(atoms)==64 and max(atoms.values())==1
        for i in range(3):
            assert prod(len(raw[j]) for j in range(3) if j!=i)<len(atoms)
    print("Inequivalent absolute lists for seven blocks:",len(seen))

def continuum():
    # The response characteristic exponent in units 10^-10 has coefficient
    # 2/5 for all the bracketed solutions. Certify comparisons by integers.
    assert Q(36,3**5)<Q(2,5)**2
    assert Q(2,3)**3>Q(1,4) and (1+Q(2,3))**3<Q(5,2)**2
    # 96 rays from the simplex barycenter to rational points on each edge.
    m=10**42
    steps=80
    radii=[]
    for i in range(3):
        for j in range(96):
            y=[0]*3
            y[i]=j
            y[(i+1)%3]=96-j
            left,right=0,1<<steps
            D=96*(1<<steps)
            def sign(t):
                z=[D//3+t*(v-32) for v in y]
                assert sum(z)==D and min(z)>=0
                # Bound sum (k+1)*(z_k/D)^(5/2) above and below.
                v=[(k+1)*u*u for k,u in enumerate(z)]
                total=sum(a*isqrt((b*m*m)//D) for a,b in zip(v,z))
                if 5*total>2*m*D*D:
                    return 1
                assert 5*(total+sum(v))<2*m*D*D
                return -1
            assert sign(left)<0<sign(right)
            for _ in range(steps):
                mid=(left+right)//2
                if sign(mid)<0:
                    left=mid
                else:
                    right=mid
            assert 0<left<right<(1<<steps) and right-left==1
            assert sign(left)<0<sign(right)
            radii.append(Q(left,1<<steps))
    print(len(radii),"distinct rays with positive solution brackets of width 2^-80")


def positivity():
    eps=Q(1,10**9)
    assert 8*eps*Q(11,4)**18<1
    herm=sum(c*c*factorial(d) for d,c in [(25,1),(23,10),(21,15)])
    assert 2*herm<(80*6**14)**2
    # Expand d^6/dt^6 [t^10 exp(-t²/2 - u ε t^5)] algebraically with
    # u ε as an indeterminate. Retain cancellations before majorization.
    p={(10,0):1}
    for _ in range(6):
        new=defaultdict(int)
        for (j,k),v in p.items():
            if j:
                new[j-1,k]+=j*v
            new[j+1,k]-=v
            new[j+4,k+1]-=5*v
        p=new
    b=[2,1]
    for j in range(2,35):
        b.append((j-1)*b[-2])
    upper=sum(abs(v)*b[j]*eps**k for (j,k),v in p.items())
    assert upper<145000000 and eps*upper<1
    # Direct recurrence of the stated positive-coefficient bound.
    q={10:Q(1)}
    for _ in range(6):
        z=defaultdict(Q)
        for j,v in q.items():
            if j:
                z[j-1]+=v*j
            z[j+1]+=v
            z[j+4]+=v*5*eps
        q=z
    M=sum(b[j]*v for j,v in q.items())
    assert upper<=M<145000000
    # The power 7 reverses the boundary sign and cannot be used with -ε.
    def boundary(p):
        return (-1)**((p+1)//2)*(-factorial(p))
    assert boundary(5)==120 and boundary(7)<0
    print("Positive density range through",eps," derivative ceiling",M.numerator//M.denominator+1)


if __name__=="__main__":
    enumeration()
    blocks()
    continuum()
    positivity()
