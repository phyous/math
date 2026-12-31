"""Exact ranks, the physical fold, and the noisy phase decoder. Python 3.9+."""
from itertools import combinations, combinations_with_replacement, product
from math import acos, atan2, cos, sin, tau, pi, sqrt, remainder
from cmath import exp
from random import Random

def rank(d, fold, degenerate=False):
    """Global lifted matrix. Multiply the two linear forms for each pair."""
    m = 2*d
    prime = 1000003
    rng = Random(d)
    x = [1 if degenerate else rng.randrange(1, prime) for _ in range(m)]
    if fold:
        x[d] = 1
    labels = {}
    def entry(a,b):
        h = (a+b)%m
        out = [(0,x[a]*x[b] % prime)]
        if h:
            edge = tuple(sorted([a,b]))
            opposite = tuple(sorted([m-a,m-b]))
            split = fold and h == d
            key = edge if split else min(edge,opposite)
            u = labels.setdefault(key,len(labels)+1)
            out.append((u,x[h] if edge<opposite else -x[h]))
        return out
    L = [[entry(a,b) for a in range(1,m,2)] for b in range(1,m,2)]
    pivots = {}
    for ij,kl in combinations_with_replacement(list(combinations(range(d),2)),2):
        i,j = ij
        k,l = kl
        v = {}
        for a,b,sgn in [(k,l,1),(l,k,-1)]:
            for s,y in L[i][a]:
                for t,z in L[j][b]:
                    h = tuple(sorted((s,t)))
                    v[h] = (v.get(h,0)+sgn*y*z)%prime
        assert v.get((0,0),0) == 0
        v = {k:z for k,z in v.items() if z}
        while v:
            h = max(v)
            if h not in pivots:
                r = pow(v[h],-1,prime)
                pivots[h] = {k:z*r%prime for k,z in v.items()}
                break
            r = v[h]
            for k,z in pivots[h].items():
                u = (v.get(k,0)-r*z)%prime
                if u:
                    v[k] = u
                else:
                    v.pop(k,None)
    c = len(labels)
    assert c == d*d//4 + (d//4 if fold else 0)
    return len(pivots), c*(c+3)//2

def angle(t):
    return remainder(t,tau)

def phase(x,k):
    n = len(x)
    k %= n
    return x[k] if k <= n//2 else -x[n-k]

def fold_data(ph):
    """Start with the spatial samples, average over every shift."""
    n = len(ph)
    d = n//2
    y = [exp(1j*phase(ph,k)) if k!=d else 0 for k in range(n)]
    def fourier(x,k):
        return sum(a*exp(-1j*tau*j*k/n) for j,a in enumerate(x))/sqrt(n)
    x = [fourier(y,-k).real for k in range(n)]
    pairs = [(p,q) for p in range(-d+1,d) for q in range(-d+1,d)
             if p and q and (p+q)%d]
    acc = dict.fromkeys(pairs,0)
    for shift in range(n):
        z = x[shift:]+x[:shift]
        folded = [a+b for a,b in zip(z,reversed(z))]
        f = {k:(fourier(folded,k)*exp(-1j*pi*k/n)).real
             for k in range(-n+1,n)}
        for p,q in pairs:
            acc[p,q] += f[p]*f[q]*f[-p-q]/(2*n)
    return acc

def cos_table(ph,eps,rng):
    """The same perturbed observation is reused under all permutations and signs."""
    n = len(ph)
    memo = {}
    def obs(p,q):
        a = tuple(sorted(i%n for i in (p,q,-p-q)))
        assert all(i%(n//2) for i in a)
        b = tuple(sorted(n-i for i in a))
        key = min(a,b)
        if key not in memo:
            memo[key] = cos(sum(phase(ph,k) for k in a))+rng.uniform(-eps,eps)
        return memo[key]
    return obs

def ac(z):
    return acos(max(-1,min(1,z)))

def solve(n,C,stats):
    """Recover one representative, with the Nyquist bin omitted."""
    d = n//2
    out = [0.]*n
    if n == 16:
        obs = [ac(C(1,j)) for j in range(1,7)]
        def mismatch(a):
            return max(abs(cos(-a[0]+a[j]+a[j+1])-C(2,j+1)) for j in range(1,5))
        a = min(([obs[0]]+[s*t for s,t in zip(ss,obs[1:])]
                 for ss in product([-1,1],repeat=5)),key=mismatch)
        # D minus H is a_2 minus a_6.
        delta = a[1]-a[5]
        cd,ch = C(2,7),C(3,6)
        D = atan2((ch-cd*cos(delta))/sin(delta),cd)
        out[1] = (D+a[0]+2*sum(a))/16
        for k in range(1,7):
            out[k+1] = (k+1)*out[1]-sum(a[:k])
    else:
        even = solve(d,lambda i,j:C(2*i,2*j),stats)
        for k,v in enumerate(even):
            out[2*k] = v
        signs = list(product((-1,1),repeat=3))
        votes = {}
        for p in range(1,d,2):
            row = []
            L = 8*(n.bit_length()-1)
            if L >= d:
                pool = list(range(1,n,2))
                K = (2*d+2)//3
            else:
                starts = list(range(1,2*L,2))
                pool = starts + [(q+2*p)%n for q in starts]
                K = 7*L//4
            for q in pool:
                if (p+q)%d == 0 or (p-q)%d == 0:
                    continue
                a,b,c = ac(C(p,q)),ac(C(p,-q)),ac(C(q,q))
                s,t,u = out[(p+q)%n],out[(p-q)%n],out[(2*q)%n]
                r = u-s+t
                order = sorted((abs(angle(i*a-j*b-k*c-r)),i*a,j*b)
                               for i,j,k in signs)
                first,A,B = order[0]
                row.append((order[1][0]-first,q,A+s,B+t))
            row = sorted(row,reverse=True)[:K]
            stats.append(row[-1][0])
            votes[p] = {q:u for _,q,u,v in row}
            ref = row[0][2]+row[0][3]
            out[p] = (ref+sum(angle(u+v-ref) for _,q,u,v in row)/K)/2
            if p>1:
                q = min(set(votes[p]) & set(votes[1]))
                diff = votes[p][q]-votes[1][q]
                if cos(out[p]-out[1]-diff)<0:
                    out[p] += pi
    for k in range(1,d):
        out[n-k] = -out[k]
    return out

def distance(a,b):
    n = len(a)
    return min(max(abs(angle(a[k]-s*b[k]-tau*h*k/n)) for k in range(1,n//2))
               for h in range(n) for s in (-1,1))

def signal(n,rng):
    x = [0.]*n
    for i in range(1,n//2):
        x[i] = rng.uniform(-pi,pi)
        x[-i] = -x[i]
    return x

def main():
    for d in (4,8,12,16):
        r = [rank(d,b) for b in (False,True)]
        assert all(a == b for a,b in r)
        print("d, global ranks",d,r)
    bad = rank(8,True,True)
    assert bad[0] < bad[1]
    print("constant spectrum folded rank",bad)

    # Nonidentifiability at length eight. Alter only the second coupling sign.
    def eight(a,b,c):
        x,y,z = (3*a+2*b+c)/8,(-a+2*b+c)/4,(a-2*b+3*c)/8
        return [0.,x,y,z,0.,-z,-y,-x]
    u,v = eight(.57,1.13,1.77),eight(.57,-1.13,1.77)
    f,g = fold_data(u),fold_data(v)
    assert max(abs(f[k]-g[k]) for k in f)<1e-12 and distance(u,v)>.1
    print("length-eight separation",distance(u,v))
    rng = Random(1729)
    x = signal(16,rng)
    f = fold_data(x)
    c = cos_table(x,0.,rng)
    direct = max(abs(v-c(p,q)) for (p,q),v in f.items())
    assert direct < 1e-12
    assert distance(solve(16,lambda p,q:f[p,q],[]),x)<1e-10
    print("folded moments",len(f),"maximum error",direct)

    for n in (16,32,64,128,256,512,1024):
        rng = Random(1300+n)
        row = []
        gaps = []
        for _ in range(6 if n<=256 else 1):
            x = signal(n,rng)
            err = []
            for eps in (0.,1e-8,1e-6):
                y = solve(n,cos_table(x,eps,rng),gaps)
                err.append(distance(x,y))
            row.append(err)
        maxima = [max(z) for z in zip(*row)]
        print("length",n,"maximum phase errors",maxima,"min retained gap",min(gaps,default=None))
        assert maxima[0] < 1e-9 and maxima[1] < 1e-4 and maxima[2] < 1e-2

if __name__ == "__main__":
    main()
