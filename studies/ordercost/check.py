"""Independent determinant search for the adjacent order examples.

The variance brackets use exact rational endpoint signs. Node and weight
recovery uses 100-digit decimal arithmetic. No external library is required.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import comb,factorial

getcontext().prec=100

def heat(seq,v):
    # Moments of X² after adding formal Gaussian variance v to X.
    return [sum(comb(2*j,2*a)*(factorial(2*a)//(2**a*factorial(a)))
                *(v**a if a else 1)*seq[j-a] for a in range(j+1))
            for j in range(len(seq))]

def solve(A,b):
    n=len(b)
    A=[r[:]+[y] for r,y in zip(A,b)]
    det=1
    for j in range(n):
        if not A[j][j]:
            swap=next((k for k in range(j+1,n) if A[k][j]),None)
            if swap is None: return None,0
            A[swap],A[j]=A[j],A[swap];det=-det
        d=A[j][j]
        det*=d
        A[j]=[t/d for t in A[j]]
        for k in range(n):
            if k!=j:
                r=A[k][j]
                A[k]=[x-r*y for x,y in zip(A[k],A[j])]
    return [r[-1] for r in A],det

def design(k,T,grid):
    # Equal full-order weights on the line. t denotes the squared inner node.
    t=T(1)/grid
    b=(k-2)//2
    xs=[t]+list(map(T,range(1,b+1)))
    return [T(1)]+[2*sum(x**j for x in xs)/k for j in range(1,k+1)]

def brackets(k,grid):
    # The shifted Hankel determinant vanishes at a candidate smaller law.
    shift=1-k%2
    r=(k-1)//2
    def det(M):
        A=[[M[shift+i+j] for j in range(r+1)] for i in range(r+1)]
        return solve(A,[0]*(r+1))[1]
    m=design(k,D,grid)
    lo=D(0);hi=D(1)/grid
    if k!=2:
        for _ in range(70):
            hi/=2
            if det(heat(m,-hi))>0:
                lo=hi
                hi*=2
                break
        assert det(heat(m,-hi))<0
        for _ in range(180):
            mid=(lo+hi)/2
            if det(heat(m,-mid))>0:lo=mid
            else:hi=mid
        m_exact=design(k,F,grid)
        assert det(heat(m_exact,-F(lo)))>0
        assert det(heat(m_exact,-F(hi)))<0
    else:
        lo=hi
        assert det(heat(design(k,F,grid),-F(lo)))==0
    return (lo+hi)/2

def shared(k,grid=100000):
    v=brackets(k,grid)
    full=design(k,D,grid)
    m=heat(full,-v)
    r=(k-1)//2
    offset=1-k%2
    A=[[m[i+j+offset] for j in range(r)] for i in range(r)]
    coeff,det=solve(A,[-m[i+r+offset] for i in range(r)])
    assert det>0
    coeff+=[D(1)]
    def poly(y):
        return sum(c*(y**j if j else 1) for j,c in enumerate(coeff))
    nodes=[]
    for i in range(r):
        mid=D(i+offset)
        lo=max(D(0),mid-D('.2'))
        hi=mid+D('.2')
        sign=poly(lo)
        assert sign*poly(hi)<0
        for _ in range(240):
            mid=(lo+hi)/2
            if poly(mid)*sign>0:lo=mid
            else:hi=mid
        nodes.append((lo+hi)/2)
    if offset:nodes=[D(0)]+nodes
    def mon(x,j):
        return x**j if j else D(1)
    w,_=solve([[mon(x,j) for x in nodes] for j in range(len(nodes))],
              m[:len(nodes)])
    assert all(t>0 for t in w)
    support=sum(1 if x==0 else 2 for x in nodes)
    assert support==k-1
    minw=min(t/(1 if x==0 else 2) for t,x in zip(w,nodes))
    assert (minw>D('.99')/k)==(grid==100000)
    lower=[sum(t*mon(x,j) for t,x in zip(w,nodes)) for j in range(k+1)]
    diff=[a-b for a,b in zip(full,heat(lower,v))]
    assert max(map(abs,diff[:-1]))<D('1e-39')
    assert diff[-1]<-D('1e-40')
    print(k, 'variance',f'{v:.6E}', 'k*min lower weight',f'{k*minw:.8f}',
          'first even discrepancy',f'{diff[-1]:.4E}')

def chebyshev_moment(n,r):
    # cos^r(x)=sum_l binomial(r,l) cos((r-2l)x)/2^r.
    # The average of cos(a x) on the n midpoint nodes vanishes unless
    # 2n divides a, when it equals (-1)^(a/(2n)).
    return sum(F(comb(r,j)*(-1 if ((r-2*j)//(2*n))%2 else 1),2**r)
               for j in range(r+1) if (r-2*j)%(2*n)==0)

def unshared():
    for k in range(2,101):
        for r in range(2*k-2):
            assert chebyshev_moment(k,r)==chebyshev_moment(k-1,r)
        r=2*k-2
        assert chebyshev_moment(k,r)-chebyshev_moment(k-1,r)==F(2,2**r)
    print('99 adjacent-order variance pairs through k=100')

def risk_checks():
    for k in (2,3,5):
        for b in (1,2):
            # At h=(log n/n)^(1/(4k)) the oracle term is exactly
            # h^b / sqrt(log n). Check both losses over a range of n.
            for l in (10,100,500):
                n=D(l).exp()
                h=(D(l)/n)**(D(1)/(4*k))
                oracle=min(n**(-D(b)/(4*k)),h**(b-2*k)/n.sqrt())
                assert abs(h**b/oracle-D(l).sqrt())<D('1e-90')
    print('18 risk comparisons')

if __name__=='__main__':
    for k in range(2,13):shared(k)
    print('negative control at ten times the squared inner node')
    shared(12,10000)
    unshared()
    risk_checks()
