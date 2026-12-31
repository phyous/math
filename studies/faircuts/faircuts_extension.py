"""A different construction, allowing arbitrary bounded values.
Use integer values scaled by the minimum. Short tests use exact arithmetic."""
from collections import Counter
from itertools import product
from random import Random
def fair(a,b):
    x=sum(w if j in b else -w for j,w in enumerate(a))
    return x==0 or abs(x)<=min(w for j,w in enumerate(a)if (j in b)==(x>0))
def costs(a,b):
    p=[j in b for j in range(len(a))]
    t=sum(x!=y for x,y in zip(p,p[1:]))
    return t,t+(p[-1]!=p[0])
def split(a):
    # Partition EFX for either role. Focus on clarity, not running time.
    assert min(a)>0
    m=min(a)
    M=(max(a)+m-1)//m
    if M==1:return set(range(len(a)//2))
    light=sorted(range(len(a)),key=lambda j:a[j])[:M-2]
    S=sum(a[j]for j in light)
    order=[j for j in range(len(a))if j not in light]
    # Empty, full, or an arc of the remaining necklace
    for i in range(max(len(order),1)):
        b=set()
        twice=0
        z=-sum(a[j]for j in order)
        lo=hi=sum(a)+1
        for k in range(len(order)+1):
            if k:
                j=order[(i+k-1)%len(order)]
                b.add(j)
                twice+=2*a[j]
                lo=min(lo,a[j])
            D=twice+z
            if D<0:hi=min(a[j]for j in order if j not in b)
            if abs(D)>S+(lo if D>=0 else hi):continue
            for j in light[::-1]:
                if D<=0:
                    b.add(j);D+=a[j]
                else:D-=a[j]
            return b
    raise AssertionError(a)
def check(a):
    b=split(a)
    M=(max(a)+min(a)-1)//min(a)
    t,c=costs(a,b)
    assert fair(a,b) and c<=max(2,2*M-2) and (M>1 or t<=1),(a,b)
    return M,c
def direct(a):
    n=len(a)
    return tuple(min(costs(a,b)[k]for b in (
        {j for j in range(n)if i>>j&1}for i in range(1<<(n-1)))if fair(a,b))for k in range(2))
if __name__=='__main__':
    ct=Counter()
    for n in range(1,10):
        for a in product(range(1,5),repeat=n):ct[check(a)]+=1
    print(sum(ct.values()),'words over four weights',sorted(ct.items()))
    rng=Random(2405)
    for M in range(2,20):
        # Lower examples from the two-valued family, just above the jump.
        a=([1000,1000*(M-1)+1]*M)[:(2*M if M%2 else 2*M-1)]
        check(a)
        if M<=7:assert direct(a)==(M,M+M%2)
        for j in range(200):
            a=[1000,1000*M]+[rng.randint(1000,1000*M)for _ in range(rng.randrange(1,56))]
            rng.shuffle(a);check(a)
    print(3600,'further bounded examples, and lower witnesses checked')
