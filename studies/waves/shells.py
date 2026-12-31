"""Fourth moments in squared coordinates for full integer shells. No floating point."""
from math import isqrt,prod
from itertools import product
from functools import cache
import csv
parts=[(4,0,0),(3,1,0),(2,2,0),(2,1,1)]
def enumerate_shells(M):
 # Store N plus four sums of 6*x^(2a)*y^(2b)*z^(2c).
 rows=[[0,0,0,0,0]for j in range(M+1)]
 for x in range(isqrt(M//3)+1):
  u=x*x
  for y in range(x,isqrt((M-u)//2)+1):
   v=y*y
   r=2**((x>0)+(y>0)+1)
   for z in range(max(1,y),isqrt(M-u-v)+1):
    w=z*z
    n=u+v+w
    m=r*(1 if x==z else 3 if x==y or y==z else 6)
    t=rows[n];t[0]+=m
    a=u**4+v**4+w**4
    t[1]+=2*m*a
    t[2]+=m*(n*(u**3+v**3+w**3)-a)
    t[3]+=2*m*((u*v)**2+(v*w)**2+(w*u)**2)
    t[4]+=2*m*n*u*v*w
 for n,(N,a,b,c,d) in enumerate(rows):
  assert 3*a+24*b+18*c+36*d==6*N*n**4
 return rows
def code(a):return parts.index(tuple(sorted(a,reverse=True)))
@cache
def mult(a):
 if sum(a)==4:return tuple(int(code(a)==k) for k in range(4))
 assert sum(a)<4
 return tuple(map(sum,zip(*(mult(tuple(u+int(j==i) for i,u in enumerate(a))) for j in range(3)))))
def exps(d,r):
 # one representative sign-parity block, exactly r odd exponents
 return [t for t in product(range(d+1),repeat=3) if sum(t)==d and all(t[i]%2==int(i<r) for i in range(3))]
def radial(L=4):
 for d in (L,L-1):
  for r in range(d%2,min(d,3)+1,2):
   a=exps(d,r)
   yield d,r,[[mult(tuple((x+y)//2 for x,y in zip(p,q))) for q in a]for p in a]
def df(k):return prod(range(k,0,-2))
sphere=[prod(df(2*a-1) for a in t) for t in parts]
assert sphere==[105,15,9,3]
def combo(q,a):return sum(x*y for x,y in zip(q,a))
def matrix(C,a):
 return [[combo(v,a) for v in row]for row in C]
def positive(A):
 # Integer symmetric elimination. No pivoting is needed for strict positivity.
 A=[r[:]for r in A];p=1
 while A:
  h=A[0][0]
  if h<=0:return False
  A=[[(h*A[i][j]-A[i][0]*A[0][j])//p for j in range(1,len(A))]for i in range(1,len(A))]
  p=h
 return True
def certify(n,line,p,q,rad=None):
 # True iff the normalized Gram is strictly between (1-p/q)I and (1+p/q)I.
 T=line[0]*6*n**4
 if not T:return False
 lower=[945*q*u-(q-p)*T*v for u,v in zip(line[1:],sphere)]
 upper=[(q+p)*T*v-945*q*u for u,v in zip(line[1:],sphere)]
 for _,_,C in (rad or radial()):
  if not positive(matrix(C,lower)) or not positive(matrix(C,upper)): return False
 return True
if __name__=='__main__':
 M=20000
 rows=enumerate_shells(M)
 assert rows[1][0]==6 and rows[581][0]==336 and rows[941][0]==552
 with open('moments.csv','w')as f:
  w=csv.writer(f);w.writerow(['n','N','six_x8','six_x6y2','six_x4y4','six_x4y2z2'])
  for n,row in enumerate(rows):
   if row[0]:w.writerow([n,*row])
 print('represented',sum(bool(r[0]) for r in rows))
 with open('first_equal.csv','w') as f:
  w=csv.writer(f);w.writerow(['tolerance','n','directions'])
  rad=list(radial())
  for q in (2,5,8,10,20,25,40,50,100):
   k=next(n for n in range(1,M+1) if certify(n,rows[n],1,q,rad))
   w.writerow([1/q,k,rows[k][0]])
   print(q,k,rows[k][0])
