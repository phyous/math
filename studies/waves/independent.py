# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""A separate rational-monomial replay. No imports from the search or verifier."""
import csv,json
from collections import defaultdict
from functools import cache
from itertools import permutations,product
from math import isqrt,prod,lcm
from fractions import Fraction as F
from flint import fmpz_mat,nmod_mat
@cache
def parts(L):
 return [(a,b,L-a-b)for a in range(L+1)for b in range(a+1) if 0<=L-a-b<=b]
def df(j):return prod(range(2*j-1,0,-2))
@cache
def sphere(L):
 return [prod(df(i)for i in k)for k in parts(L)]
def all_shells(M):
 # Brute full nonnegative octant, ignoring the search's ordering of coordinates.
 shells=defaultdict(set)
 for k in range(0,isqrt(M)+1):
  for i in range(isqrt(M-k*k)+1):
   for j in range(isqrt(M-k*k-i*i)+1):
    n=k*k+i*i+j*j
    if n:shells[n].add(tuple(sorted((i,j,k))))
 return {n:sorted(shells[n])for n in sorted(shells)}
def poly(L,i,j):
 d={(j,j,j):1}
 for rep in [1]*(L-2*i-3*j)+[2]*i:
  y=defaultdict(int)
  for t,c in d.items():
   for z in range(3):
    q=tuple(t[b]+(int(z==b) if rep==1 else int(z!=b))for b in range(3))
    y[q]+=c
  d=y
 c=defaultdict(int)
 for t,x in d.items():c[tuple(sorted(t,reverse=True))]+=x
 return [c[t]for t in parts(L)]
@cache
def transform(L):
 I=[(a,b) for a in range(L+1) for b in range(L+1) if 2*a+3*b<=L]
 I.sort(key=lambda v:(2*v[0]+3*v[1],v[1]))
 return [poly(L,i,j) for i,j in I]
def sym(xyz,L):
 a,b,c=[[k**(2*j)for j in range(L+1)]for k in xyz]
 return [a[i]*(b[j]*c[k]+b[k]*c[j])+a[j]*(b[i]*c[k]+b[k]*c[i])+a[k]*(b[i]*c[j]+b[j]*c[i]) for i,j,k in parts(L)]
def expand(t):
 return sorted(set(it for p in permutations(t)for it in product(*(set([q,-q])for q in p))))
def run():
 assert __debug__
 docs=[json.loads(r)for r in open('witness.jsonl')]
 M=docs[-1][0];Lmax=docs[-1][1];a=all_shells(M)
 # Compare independent counts via two-square divisor formula.
 u=[0]*(M+1);u[0]=1
 for d in range(1,M+1,2):
  for k in range(d,M+1,d):u[k]+=4*(1 if d%4==1 else -1)
 for n in range(1,M+1):
  cnt=u[n]+2*sum(u[n-i*i] for i in range(1,isqrt(n)+1))
  assert bool(cnt)==(n in a)
  if cnt:
   assert cnt==sum((1<<sum(q!=0 for q in t))*len(set(permutations(t))) for t in a[n])
 print('independent point counts through',M,flush=True)
 it=iter(docs);L=1;num=0;fail=0
 with open('rules.csv','w')as f,open('shell81.csv','w')as small:
  w=csv.writer(f);w.writerow(['L','shell','x','y','z','orbit_size','orbit_mass','weight_per_direction'])
  s=csv.writer(small);s.writerow(['kx','ky','kz','weight'])
  for n,O in a.items():
   if n%4==0:
    assert O==[tuple(2*x for x in t)for t in a[n//4]]
    continue
   while True:
    nn,d,kind,data=next(it)
    assert nn==n and L==d
    A=[sym(t,L)for t in O]
    B=sphere(L)
    H=df(L+1)
    target=[6*n**L*v for v in B]
    num+=1
    if kind=='rank':
     # An independent minor test on a different basis and modulus.
     sub=A+[B]
     if nmod_mat([[v%1000003 for v in r]for r in sub],1000003).rank()!=len(sub):
      assert fmpz_mat(sub).rank()==len(sub);fail+=1
     break
    if kind=='separator':
     trans=transform(L)
     q=[sum(x*y for x,y in zip(c,data))for c in zip(*trans)]
     ref=sum(v*h for v,h in zip(target,q))
     assert all(H*sum(v*h for v,h in zip(row,q))>ref for row in A)
     break
    assert kind=='weights'
    weights=[F(z) for z in data]
    assert len(weights)==len(O)and min(weights)>0 and sum(weights)==1
    D=lcm(*(v.denominator for v in weights));h=[int(v*D)for v in weights]
    for want,col in zip(target,zip(*A)):
     assert H*sum(x*y for x,y in zip(h,col))==want*D
    for t,r in zip(O,weights):
     points=expand(t);m=len(points)
     w.writerow([L,n,*t,m,r,r/m])
     if L==4:
      for p in points:s.writerow([*p,r/m])
    print('certified L',L,'n',n,flush=True)
    if L==Lmax:
     assert n==M and next(it,None) is None
     print('independent checks',num,'integer fallbacks',fail)
     return
    L+=1
 raise ValueError('incomplete')
if __name__=='__main__':run()
