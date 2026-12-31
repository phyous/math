"""Check counter equivalence and benchmark a greedy surrogate. Standard library."""
from itertools import product
def xu(b,new,L):
    a=list(b)
    change=new-sum(b)
    for j,y in enumerate(a):
        take=max(-y,min(change,L[j]-y))
        a[j]+=take
        change-=take
    assert change==0
    return a
def paper(b,new,L):
    q=0
    h=[]
    for j,y in enumerate(b):
        h.append(min(new,max(new-q,sum(b[j:]))))
        q+=L[j]
    return [u-v for u,v in zip(h,h[1:]+[0])]
def feasible(x,b):
    # A maximizing integer for (d-x)(b-d) - d^2/100.
    d=min(b,max(x,(100*(x+b)+101)//202))
    return 100*(d-x)*(b-d)<=d*d
def greedy(M,kind):
    c=0
    x=0
    F=1
    while x<M:
        z=x+1
        while z<M:
            b=z+1
            if kind=='integer':
                if not feasible(x,b):break
            elif 100*(b-x)**2>4*x*b:break
            z=b
        c+=1
        F*=1+z-x
        x=z
    return c,(F-1).bit_length()
def parts(n):
    if not n:yield ()
    for j in range(1,n+1):
        for L in parts(n-j):
            yield (j,)+L
if __name__=='__main__':
    if not __debug__:raise ValueError('assertions required')
    comparisons=0
    for M in range(1,10):
        for L in parts(M):
            for b in product(*(range(x+1) for x in L)):
                for new in range(M+1):
                    assert xu(b,new,L)==paper(b,new,L)
                    comparisons+=1
    print('state-transition comparisons',comparisons)
    for M in [255,1023,4095,65535]:
        print(M+1,'greedy runs and bits continuous:',greedy(M,'continuous'),
              'integer:',greedy(M,'integer'))
