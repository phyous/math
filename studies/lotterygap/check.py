# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Exact replay for the two-good menu bound. CAP encodes only integer data."""
import os
for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","VECLIB_MAXIMUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
from fractions import Fraction as Fr
from itertools import product
import base64
import lzma
import numpy as np

N,L,D=24,96,10_000
M=3*L
I=np.int64


class Scan:
    """Tables on pairs (z,i), in units of 1/m for both coordinates."""
    def __init__(self,m,premium):
        self.m=m
        self.premium=premium
        off=-m if premium else 0
        z=np.arange(off,off+2*m+1,dtype=I)[:,None]
        i=np.arange(m+1,dtype=I)
        b=i-z if premium else z-i
        self.rows,i=np.nonzero((0<=b)&(b<=m))
        self.i=i
        self.j=self.rows+off
        self.b=b[self.rows,i]
        self.reverse=2*m-self.rows if premium else self.rows
        h=np.arange(m)[None,:]-z if premium else z-np.arange(m)[None,:]-1
        self.height=np.clip(h,0,m)
        self.high=np.clip(h+1,0,m)
        self.lookup=np.full((2*m+1,m+1),-1,dtype=I)
        self.lookup[self.rows,i]=np.arange(len(i))
        self.coefficients=self.make_weights()
        self.prefix=np.full_like(self.lookup,-(1<<58))
        if premium:
            unit=np.broadcast_to(np.arange(m+1,dtype=I),(m,m+1))
            u=self.below(unit)
            self.ax=u[self.rows,i]
            self.ay=u[self.reverse,self.b]
        else:
            c=self.j
            h=2*m*m*c-4*m*c*c+c**3
            def g(a):
                return 4*m*c*a-(2*m+3*c)*a*a+2*a**3
            self.first_pay=g(self.b)+h
            self.second_pay=g(i)

    def make_weights(self):
        # Cache the interpolation for all labels in a slab.
        groups=[]
        for h,t in product(range(3),repeat=2):
            ids=np.flatnonzero((self.i%3==h)&(self.j%3==t))
            r,i=self.rows[ids],self.i[ids]
            def at(di,dj):
                z=self.lookup[r+dj,i+di]
                assert (z>=0).all()
                return z
            if h==t==0:
                terms=[(12,ids)]
            elif h==0 or t==0 or h==t:
                s=1 if max(h,t)==1 else -1
                a,b=s*int(h>0),s*int(t>0)
                terms=[(36,ids),(-18,at(a,b)),(-10,at(-a,-b)),(4,at(2*a,2*b))]
            else:
                tri=[(0,0),(3,3),((3,0) if h>t else (0,3))]
                terms=[(54,ids)]+[(4,at(x-h,y-t)) for x,y in tri]
                for x,y in tri:
                    for u,v in tri:
                        if (x,y)!=(u,v):
                            terms.append((-9,at((2*x+u)//3-h,(2*y+v)//3-t)))
            assert sum(w for w,_ in terms)==12
            groups.append((ids,terms))
        return groups

    def below(self,pfx):
        # Each cut micro-square contributes half its area.
        i=np.arange(self.m)
        a=pfx[i,self.height]+pfx[i,self.high]
        return np.pad(a[:,::-1].cumsum(1)[:,::-1],((0,0),(0,1)))

    def both(self,pfx,j,i):
        one=self.below(pfx)[j,i]
        tot=np.r_[pfx[::-1,-1].cumsum()[::-1]*2,0]
        return one,tot[i]-one

    def sample(self,pfx,pfy):
        # In units of 1/(2*D*m^3).
        i,b,m=self.i,self.b,self.m
        x0,x1=self.both(pfx,self.rows,i)
        y0,y1=self.both(pfy,self.reverse,b)
        if not self.premium:
            return D*self.first_pay-m*(x1+y0), D*self.second_pay-m*(x0+y1)
        first=i*self.ax+b*self.ay
        second=2*m*((m-i)*i+(m-b)*b)-first
        return D*first-m*(x0+y0), D*second-m*(x1+y1)

    def bernstein(self,table):
        result=np.empty_like(table)
        for ids,terms in self.coefficients:
            result[ids]=sum(coef*table[pos] for coef,pos in terms)
        return result

    def maximum(self,pfx,pfy):
        first,second=self.sample(pfx,pfy)
        self.prefix[self.rows,self.i]=self.bernstein(first)
        np.maximum.accumulate(self.prefix,axis=1,out=self.prefix)
        feasible=self.prefix[self.rows,self.i]+self.bernstein(second)
        return int(feasible.max())


def prefixes(price,m):
    factor=m//len(price)
    assert factor*len(price)==m
    expanded=price.repeat(factor,axis=0).repeat(factor,axis=1)
    return np.pad(expanded.cumsum(1),((0,0),(1,0)))


def active_scans(size):
    return [Scan(size,t) for t in (False,True)]


def row_bound(scans,px,py):
    return max(scan.maximum(px,py) for scan in scans)


def unrestricted_tickets():
    """All triples of posted prices on a small grid, with options removable.

    There is no ordering or bundle restriction in this oracle. A price 13/6
    removes that option. The outside option pays zero. Quarter-square
    centroids suffice because every indifference line is on the grid or
    a grid diagonal. Evaluate the same scanner used in the full proof.
    """
    m,f=6,18
    P=np.array(list(product(range(2*m+2),repeat=3)),dtype=I)
    V=np.array([(6*i+h,6*j+k) for i,j in product(range(m),repeat=2)
                for h,k in ((1,3),(3,1),(3,5),(5,3))],dtype=I)
    values=np.column_stack([V,V.sum(1)])
    utilities=values-6*P[:,None,:]
    tickets=np.column_stack([np.zeros(len(P),dtype=I),P])
    q=(utilities.argmax(axis=-1)+1)*(utilities.max(axis=-1)>0)
    pay=D*np.take_along_axis(tickets,q,axis=1).sum(1)
    first=((q&1)!=0).reshape(-1,m*m,4).sum(2)
    second=((q&2)!=0).reshape(-1,m*m,4).sum(2)
    scans=active_scans(f)
    i,j=np.indices((m,m))
    for weight in (0,D):
        X=weight*((2*i<m)|(i<j))
        Y=X.T
        direct=pay-m*(first@X.ravel()+second@Y.ravel())
        # Common units 1/(24 D f^3). Each of the four pieces has area
        # 1/(4 m^2), and direct prices are in units of 1/(D m).
        benchmark=6*(f//m)**3*int(direct.max())
        bound=row_bound(scans,prefixes(X,f),prefixes(Y.T,f))
        assert bound>=benchmark, "unrestricted ticket revenue exceeds the production scan"
    print("Unrestricted posted-price comparisons",2*len(P))


def certify():
    b=N*N
    upper=np.frombuffer(lzma.decompress(base64.b64decode(CAP)),dtype="<i4")
    assert upper.size==166176 and int(upper.min())==0 and int(upper.max())==41354
    x=np.zeros((b,b),dtype=I)
    i,j=np.triu_indices(b)
    x[i,j]=upper
    x[j,i]=upper
    swap=np.arange(b).reshape(N,N).T.ravel()
    y=x[swap][:,swap]
    assert int((np.maximum(x,D)+np.maximum(y,D)).max())==77208
    charges=int(x.sum()+y.sum())
    scans=active_scans(M)
    total=0
    for row in range(b):
        px=prefixes(x[row].reshape(N,N),M)
        py=prefixes(y[row].reshape(N,N).T,M)
        total+=row_bound(scans,px,py)
    u=Fr(charges,D*b*b)+Fr(2*total,24*D*M**3*b)
    print("Integer totals and upper bound",charges,total,u,float(u))
    assert charges==1000410080 and total==950627491460928
    assert u==Fr(279416584397,318504960000)
    floor=Fr(87734522167395187149,10**20) # Sun, Theorem 1, external input
    assert floor-u>Fr(6976,10**8)
    assert (floor-u)/Fr(77208,D)>Fr(9,10**6)
    a=Fr(62,10**6)
    assert (1+a)*floor>u+2*a


def point_tests():
    # Integrate by direct utility maximization on quarter-squares.
    # At integer menu coordinates all option boundaries coincide with grid
    # lines or diagonals. No revenue or capacity formula from the proof is used.
    m=6
    scans=[Scan(m,t) for t in (False,True)]
    choices=nonzero=0
    for seed in (1,37,127):
        x=np.array([[11,61],[43,29]],dtype=I)*seed
        y=np.array([[31,79],[97,53]],dtype=I)*seed
        px,py=prefixes(x,m),prefixes(y.T,m)
        samples=[s.sample(px,py) for s in scans]
        direct=[0,0]
        for a,b in product(range(m+1),repeat=2):
            for c in range(max(a,b),m+min(a,b)+1):
                total=0
                for i,j in product(range(m),repeat=2):
                    cx=int(x[i//3,j//3])*m
                    cy=int(y[i//3,j//3])*m
                    for h,k in ((1,3),(3,1),(3,5),(5,3)):
                        v,w=6*i+h,6*j+k
                        u=[0,v-6*a,w-6*b,v+w-6*c]
                        assert u.count(max(u))==1
                        total+=[0,D*a-cx,D*b-cy,D*c-cx-cy][u.index(max(u))]
                options=[]
                if c<=a+b:
                    options.append((0,c,c-b,a))
                if c>=a+b:
                    options.append((1,a-b+m,a,c-b))
                for pr,idx,lo,hi in options:
                    scan=scans[pr]
                    ix,jx=scan.lookup[idx,lo],scan.lookup[idx,hi]
                    assert ix>=0 and jx>=0
                    row=samples[pr]
                    assert total==2*(int(row[0][ix])+int(row[1][jx]))
                    direct[pr]=max(direct[pr],total)
                    choices+=1
                    nonzero+=int(total!=0)
        for j,scan in enumerate(scans):
            assert 6*direct[j]<=scan.maximum(px,py)
    assert nonzero>500
    print("Exact comparisons to direct menu choices",choices)


def polynomial_tests():
    # Reproduce every monomial from a symmetric product on three vertices.
    from itertools import permutations
    checks=0
    for pr in (False,True):
        scan=Scan(9,pr)
        def vertex(x,i):
            return 3*(x//3)+3*(x%3>i)
        z=[vertex(scan.j,i) for i in range(3)]
        w=[vertex(scan.i,i) for i in range(3)]
        for a in range(4):
            for b in range(4-a):
                expected=np.zeros_like(scan.i)
                for perm in permutations(range(3)):
                    v=np.ones_like(scan.i)
                    for pos in perm[:a]:
                        v*=z[pos]
                    for pos in perm[a:a+b]:
                        v*=w[pos]
                    expected+=2*v
                assert np.array_equal(expected,scan.bernstein(scan.j**a*scan.i**b))
                checks+=expected.size
    # A value-only scan misses this maximum at the non-grid point 3/2.
    scan=Scan(3,False)
    test=-(2*scan.i-3)**2
    assert test.max()<0 and scan.bernstein(test).max()>0
    print("Exact Bernstein coefficients via polarization",checks)


# Matrix entries in upper triangular row order, including the diagonal.
CAP = """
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
Wg==
"""

if __name__=="__main__":
    unrestricted_tickets()
    polynomial_tests()
    point_tests()
    certify()
