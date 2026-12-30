"""Absolute counts by recursive choice of successive increasing slopes.
Then compare the diagonal approximation to the counts. No fits."""
from functools import cache
import math,csv,glob
def count(n,q,r):
 @cache
 def back(x,y,u,v):
  if x==0 and y==0:return 1
  total=0
  for i in range(x+1):
   for j in range(y+1):
    g=math.gcd(i,j)
    if g==0 or u*j-v*i<=0:continue
    m=(i+j)//g
    if g>1 and q>1 and ((q==4 and r==0 and m%2==0) or (r and m%q==r)):continue
    total+=back(x-i,y-j,i//g,j//g)
  return total
 return [back(j,j,0,-1) for j in range(n+1)]
def table(path):
 rows=list(csv.DictReader(open(path)))
 assert all(int(v['n'])==i for i,v in enumerate(rows))
 return [int(v['count'])for v in rows]
def diagonal(t,q,r):
 # sides allow the extra horizontal and vertical primitive at m=1
 N=math.ceil(50/t)
 phi=list(range(N+1))
 for i in range(2,N+1):
  if phi[i]==i:
   for j in range(i,N+1,i):phi[j]-=phi[j]//i
 phi[1]+=1
 return math.fsum(phi[m]*math.log(-math.expm1(-2*t*m)) for m in range(1,N+1)
    if (r==0 and m%2==0)or (r and m%q==r))
def check():
 for q in [1,3,4,5,8]:
  for r in range(q):
   if not(math.gcd(r,q)==1 or (q==4 and r==0)):continue
   f=table(f'run{q}.{r}.csv')
   assert f[:17]==count(16,q,r)
   print('recursive pass',q,r,16)
 F={r:table(f'long4.{r}.csv') for r in [0,1,3]}
 for r,S in F.items():
  assert len(S)==1025 and S[:321]==table(f'run4.{r}.csv')
  R=list(csv.DictReader(open(f'check4.{r}.csv')))
  assert len(S)==len(R)
  assert all(int(v['n'])==i and int(v['remainder'])==S[i]%(2**32) for i,v in enumerate(R))
 print('residues',3*len(S))
 print('non-wins of 3 at n=2..1024',[i for i in range(2,1025) if F[3][i]<=F[1][i]])
 assert F[1][0:2]==F[3][0:2] and all(F[3][i]>F[1][i] for i in range(2,1025))
 A=1.2020569031595942854/(math.pi**2/6)*11/12
 with open('exact.csv','w')as f:
  w=csv.writer(f)
  w.writerow(['n','even','one','three','three_over_one','log_one_over_three','Mellin_sum','residual'])
  for i in range(1,1025):
   t=(A/i)**(1/3)
   z=diagonal(t,4,1)-diagonal(t,4,3)
   y=math.log(F[1][i]/F[3][i])
   w.writerow([i,F[0][i],F[1][i],F[3][i],math.exp(-y),y,z,y-z])
   if i in [4,10,20,100,320,1024]:print(i,math.exp(-y),y,z,y-z)
 # A defect control. Incorrectly labeling the total instead of the
 # primitive segment length would never reject a doubled odd step.
 assert count(2,4,1)[-1]==4 and count(2,1,0)[-1]==5
if __name__=='__main__':check()
