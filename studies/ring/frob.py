"""Small-field counts and a common base field for the six-dimensional representations.
Only standard Python and elementary polynomial operations.
"""
from itertools import product
from math import isqrt
from functools import cache
import csv
BAD=[None,870199,836043,830455,830455,836043,870199]
def prime(p):return p>1 and all(p%j for j in range(2,isqrt(p)+1))
def trim(a,p):
 q=[t%p for t in a]
 while q and not q[-1]:q.pop()
 return q
def mult(a,b,f,p):
 # monic f, coefficients in ascending order
 n=len(f)-1
 c=[0]*(2*n-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]+=x*y
 for k in range(len(c)-1,n-1,-1):
  for j in range(n):c[k-n+j]-=c[k]*f[j]
 return tuple(x%p for x in c[:n])
def gcd(a,b,p):
 a=trim(a,p);b=trim(b,p)
 while b:
  while len(a)>=len(b):
   r=a[-1]*pow(b[-1],-1,p)%p
   delta=len(a)-len(b)
   for j,v in enumerate(b):a[delta+j]-=v*r
   a=trim(a,p)
  a,b=b,a
 if not a:return []
 s=pow(a[-1],-1,p)
 return [(x*s)%p for x in a]
def irreducible(poly,p):
 # Any reducible degree-six polynomial has a factor of degree at most three.
 assert len(poly)==7 and poly[-1]==1
 x=(0,1,0,0,0,0);y=x
 for j in range(1,4):
  z=(1,0,0,0,0,0);k=p
  while k:
   if k%2:z=mult(z,y,poly,p)
   y=mult(y,y,poly,p);k//=2
  y=z
  if gcd(poly,[a-b for a,b in zip(y,x)],p)!=[1]:return False
 return True
def traces(p,d):
 if d==1:f=[0,1]
 else:
  f=next(list(c)+[1]for c in product(range(p),repeat=d) if c[0] and all((x**d+sum(x**i*a for i,a in enumerate(c)))%p for x in range(p)))
 pts=list(product(range(p),repeat=d))
 sq={mult(x,x,f,p) for x in pts}
 assert len(sq)==(p**d+1)//2
 vals=[0]*7
 for x in pts:
  xp=[None,x]
  for a in range(2,8):xp.append(mult(xp[-1],x,f,p))
  for a in range(1,7):
   t=tuple((xp[7][i]+xp[a][i]+int(i==0))%p for i in range(d))
   if any(t):vals[a]+=(-1 if t in sq else 1)
 return vals,f
def charpoly(p,t):
 u,v,w=t
 assert (u*u-v)%2==0 and (u**3-3*u*v+2*w)%6==0
 e=(u*u-v)//2
 return [p**3,-p*p*u,p*e,-(u**3-3*u*v+2*w)//6,e,-u,1]
def bad():
 # valuation 1 certifies one simple collision. Confirm one double root directly.
 from math import comb
 for a,q in enumerate([0,11,17,5,5,17,11]):
  if a:
   disc=7**7+a**a*(7-a)**(7-a)
   assert disc==BAD[a] and disc%q==0 and disc%(q*q)
   f=[int(j in [0,a,7])for j in range(8)]
   g=gcd(f,[i*f[i]for i in range(1,8)],q)
   assert len(g)==2
   print('collision',a,q,'root',(-g[0])%q)
def run(limit=31):
 bad()
 ps=[i for i in range(3,limit+1) if prime(i)]
 rank={a:{} for a in range(1,7)}
 with open('small.csv','w')as f:
  out=csv.writer(f);out.writerow(['p','jump','tr1','tr2','tr3','quadratic','cubic','charpoly_ascending'])
  for p in ps:
   A,_=traces(p,1);B,h=traces(p,2);C,k=traces(p,3)
   for a in range(1,7):
    if BAD[a]%p:
     t=A[a],B[a],C[a]
     poly=charpoly(p,t)
     rank[a][p]=poly
     out.writerow([p,a,*t,h,k,poly])
 for a in range(1,7):
  for b in range(1,a):
   assert any(abs(k[5])!=abs(rank[b][p][5]) for p,k in rank[a].items() if p in rank[b] and p>=7)
 for l in range(limit+1,5000):
  if not prime(l):continue
  candidates={a:[p for p,k in data.items() if k[5] and irreducible(k,l)]for a,data in rank.items()}
  if all(candidates.values()):
   print('common ell',l,candidates)
   for a,v in candidates.items():print(a,v[0],rank[a][v[0]])
   return l,candidates
 raise ValueError('more local data needed')
if __name__=='__main__':run()
