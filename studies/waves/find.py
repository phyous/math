# /// script
# dependencies = ["python-flint==0.9.0","mpmath","scipy","numpy"]
# ///
"""Find minimum-shell positive rules. Only suggestions use floating point."""
from proof import *
from flint import fmpz_mat
import numpy as np,mpmath as mp,sys
from scipy.optimize import linprog
W=2**60
@cache
def whiten(L):
 # Whiten the invariant monomials for conditioning. The rounded integer
 # change of basis has no role in the validity of a certificate.
 I,b,D=table(L)
 with mp.workdps(100):
  M=mp.matrix([[mp.mpf(moment(i+i1,j+j1).numerator)/moment(i+i1,j+j1).denominator for i1,j1 in I] for i,j in I])
  U=mp.cholesky(M)**-1
  v=[[int(mp.nint(W*x))for x in row]for row in U.tolist()]
 return fmpz_mat(v)
def solve_exact(n,O,L,A,chosen):
 I,b,D=table(L)
 cnt=[o[-1] for o in O];N=sum(cnt);h=len(O)
 assert len(chosen)==len(I) and h in chosen
 B=[[row[k] if k<h else sum(x*y for x,y in zip(row,cnt)) for k in chosen] for row in A]
 y=fmpz_mat(B).solve(fmpz_mat([[v*n**L]for v in b])).tolist()
 raw=[F(0)]*(h+1)
 for k,z in zip(chosen,y):raw[k]=F(str(z[0]))/D
 q=[x+raw[-1]*m for x,m in zip(raw,cnt)]
 assert check(n,O,L,q)
 return q
def suggest(n,O,L):
 I,b,D=table(L)
 if rank_proof(n,O,L):return 'rank',[]
 if L==1:return 'weights',['1']
 A=integer_matrix(n,O,L)
 U=whiten(L)
 flat=(U*fmpz_mat(A)).tolist()
 Z=np.array([[int(t)/(n**L*W) for t in row] for row in flat])
 m=len(I);h=len(O)
 c=np.array([o[-1] for o in O],float);c/=sum(c)
 if h>=m:
  X=np.column_stack([Z,Z@c])
  res=linprog([0.]*h+[-1.],A_eq=X,b_eq=[1.]+[0.]*(m-1),method='highs-ds')
  if res.success and res.x[-1]>1e-9:
   chosen=list(map(int,np.flatnonzero(res.x>1e-10)))
   q=solve_exact(n,O,L,A,chosen)
   return 'weights',list(map(str,q))
 res=linprog(np.zeros(m-1),A_ub=-Z[1:].T,b_ub=-np.ones(h),bounds=(None,None),method='highs-ds')
 assert res.success,(n,L,res.message)
 for bits in [25,40,60]:
  val=[0]+[round(float(t)*2**bits) for t in res.x]
  q=list(map(int,(fmpz_mat([val])*U).tolist()[0]))
  q[0]=0
  if test_sign(n,O,L,q):return 'separator',q
 raise ValueError((n,L))
def go(target):
 want=1
 with open('witness.jsonl','w')as f:
  for n,O in blocks(200000):
   if n%4==0:continue
   while True:
    kind,data=suggest(n,O,want)
    print(json.dumps([n,want,kind,data],separators=(',',':')),file=f)
    if kind!='weights':break
    print('first',want,n,len(O),sum(o[-1] for o in O),flush=True)
    f.flush()
    if want==target:return
    want+=1
 raise ValueError('increase shell limit')
if __name__=='__main__':go(int(sys.argv[1]) if len(sys.argv)>1 else 20)
