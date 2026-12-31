# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Exact standalone checker for search certificates. No optimization library is needed."""
from design import *
from flint import nmod_mat
from math import lcm
import json,csv
MOD=1000000007  # nonzero integer minors are sufficient, even over a finite test field
@cache
def table(L):
 I=sorted(basis(L),key=lambda u:(2*u[0]+3*u[1],u[1]))
 b=[moment(*j) for j in I]
 D=lcm(*(q.denominator for q in b))
 return I,[int(D*q) for q in b],D
def integer_matrix(n,O,L):
 I,b,D=table(L)
 r=[n**k for k in range(L+1)]
 a=[ab(o) for o in O]
 return [[(x**i)*(y**j)*r[L-2*i-3*j] for x,y in a]for i,j in I]
def rank_proof(n,O,L):
 I,b,D=table(L)
 if len(O)>=len(I):return False
 A=integer_matrix(n,O,L)
 # Compare rank after adding a uniformly scaled moment column.
 m=MOD;T=pow(n,L,m)
 mat=nmod_mat([[v%m for v in row]+[B*T%m] for row,B in zip(A,b)],m)
 return mat.rank()==len(O)+1
def test_sign(n,O,L,q):
 # The separating polynomial has exactly zero spherical integral and is
 # strictly positive on every representative, hence on the entire shell.
 I,b,D=table(L)
 assert len(q)==len(I) and all(type(x)==int for x in q)
 zero=sum(u*v for u,v in zip(q,b))*(n**L)
 rows=integer_matrix(n,O,L)
 return all(D*sum(x*v for x,v in zip(col,q))>zero for col in zip(*rows))
def check(n,O,L,q):
 if len(O)!=len(q) or min(q)<=0 or sum(q)!=1:return False
 I,b,D=table(L)
 a=integer_matrix(n,O,L)
 return all(D*sum(u*v for u,v in zip(row,q))==t*n**L for row,t in zip(a,b))
def replay(target=20):
 assert __debug__
 cnt=defaultdict(int);want=1;checked=0
 with open('witness.jsonl') as f,open('optima.csv','w') as g:
  w=csv.writer(g);w.writerow(['L','degree','patterns','n','directions','orbits','min_relative_weight','max_relative_weight','noise_multiplier'])
  for n,O in blocks(200000):
   if n%4==0:
    cnt['doubling']+=1
    continue
   assert O and all(0<=x<=y<=z and x*x+y*y+z*z==n and m in [6,8,12,24,48] for x,y,z,m in O)
   checked+=1
   while True:
    row=json.loads(next(f));nn,l,kind,q=row
    assert (nn,l)==(n,want)
    cnt[kind]+=1
    if kind=='rank':
     assert not q and rank_proof(n,O,want)
     break
    if kind=='separator':
     assert test_sign(n,O,want,q)
     break
    assert kind=='weights'
    q=list(map(F,q))
    assert check(n,O,want,q)
    N=sum(o[-1] for o in O)
    rel=[float(u*N/o[-1])for u,o in zip(q,O)]
    w.writerow([want,2*want+1,(want+1)**2,n,N,len(O),min(rel),max(rel),float(sum(u*u*N/o[-1] for u,o in zip(q,O)))])
    print('L',want,'n',n,'N',N,'orbits',len(O))
    if want>=target:
     print('verified',checked,'n not divisible by four',dict(cnt))
     return
    want+=1
 raise ValueError('increase shell limit')
if __name__=='__main__':
 import sys
 replay(int(sys.argv[1]) if len(sys.argv)>1 else 20)
