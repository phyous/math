"""Cubic orbits and exact rational cubature constraints."""
from math import isqrt, factorial, comb, prod
from itertools import product,combinations
from fractions import Fraction as F
from functools import cache
from collections import defaultdict
def orbits(M,cap=0):
 out=defaultdict(list)
 for x in range(isqrt(M//3)+1):
  for y in range(x,isqrt((M-x*x)//2)+1):
   for z in range(max(1,y),isqrt(M-x*x-y*y)+1):
    n=x*x+y*y+z*z
    if cap and n<cap:continue
    count=2**sum(t>0 for t in (x,y,z))*(1 if x==z else (3 if x==y or y==z else 6))
    out[n].append((x,y,z,count))
 return dict(sorted(out.items()))
def basis(L):return [(i,j)for j in range(L//3+1) for i in range((L-3*j)//2+1)]
def values(o,ij):
 x,y,z,_=o;u=x*x;v=y*y;w=z*z;n=u+v+w
 a=F(u*v+v*w+w*u,n*n);b=F(u*v*w,n**3)
 return [a**i*b**j for i,j in ij]
@cache
def moment(i,j):
 def df(n):return prod(range(2*n-1,0,-2))
 s=0
 for a in range(i+1):
  for b in range(i-a+1):
   c=i-a-b
   s+=comb(i,a)*comb(i-a,b)*df(a+b+j)*df(b+c+j)*df(c+a+j)
 return F(s,df(2*i+3*j+1))
def system(O,L):
 ij=basis(L)
 return [values(o,ij) for o in O],[moment(*k)for k in ij]
def solve(M,b):
 # Matrix by columns. Accept unique solutions only, including overdetermined systems.
 A=[list(row)+[t] for row,t in zip(zip(*M),b)]
 m=len(M);n=len(A)
 if m>n:return
 for k in range(m):
  p=next((r for r in range(k,n) if A[r][k]),None)
  if p is None:return
  A[k],A[p]=A[p],A[k]
  A[k]=[t/A[k][k] for t in A[k]]
  for r in range(n):
   if r==k:continue
   if A[r][k]:
    A[r]=[a-A[r][k]*v for a,v in zip(A[r],A[k])]
 if any(row[-1] for row in A[m:]):return
 return [row[-1] for row in A[:m]]
def first(L,M):
 for n,O in orbits(M).items():
  A,b=system(O,L)
  for d in range(1,min(len(O),len(b))+1):
   for I in combinations(range(len(O)),d):
    q=solve([A[k] for k in I],b)
    if q and min(q)>0:
     return n,[(O[k],w)for k,w in zip(I,q)]
if __name__=='__main__':
 for k in range(2,7):print(k,first(k,500),flush=True)
def blocks(M,width=2048):
 # Generate modest disjoint intervals for large searches.
 for start in range(1,M+1,width):
  last=min(M,start+width-1); d=defaultdict(list)
  for x in range(isqrt(last//3)+1):
   for y in range(x,isqrt((last-x*x)//2)+1):
    s=x*x+y*y
    lo=y if s+y*y>=start else isqrt(start-1-s)+1
    for z in range(lo,isqrt(last-s)+1):
     n=s+z*z
     c=(1 if x==z else 3 if x==y or y==z else 6)*(1<<((x>0)+(y>0)+1))
     d[n].append((x,y,z,c))
  yield from sorted(d.items())
def ab(o):
 x,y,z,_=o;u=x*x;v=y*y;w=z*z
 return u*v+u*w+v*w,u*v*w
