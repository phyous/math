# /// script
# dependencies=["python-flint"]
# ///
"""Exclude two projective possibilities by an exhaustive Hunter-style search.
No lookup of precomputed field tables. The search does not require the Hermite
constants. We over-enumerate the basic Minkowski bounds instead."""
from flint import fmpz_poly,fmpq_poly
import math,itertools,csv
p=257
def real_count(f):
 x=fmpq_poly(f)
 y=x.derivative()
 sig=[]
 while x:
  sig.append((1 if x.leading_coefficient()>0 else -1,x.degree()))
  if not y:break
  x,y=y,-(x%y)
 def changes(z):
  return sum(a!=b for a,b in zip(z,z[1:]))
 return changes([s*(-1)**k for s,k in sig])-changes([s for s,_ in sig])
def limit(n,k,U):
 return math.isqrt(math.comb(n,k)**2*U**k//n**k)
def scan(n,D,U):
 # Squared-volume check for the (n-1)-ball, using pi > 3.14
 assert n==4 and (4*314)**2*(U*n-(n//2)**2)**3*n>64*D*(3*100)**2*n**3 or n==5 and 314**4*(U*n-(n//2)**2)**4*n>256*D*4*100**4*n**4
 stats=[0]*6
 candidates=[]
 for t in range(n//2+1):
  for k in range(1,U+1):
   b,r=divmod(t*t-k,2)
   if r or n*k<=t*t:continue
   # Necessary coefficients of (X - t/4)^4 in the quartic case
   if n==4 and D==p**3 and (8*b-3*t*t)%p:continue
   cl=limit(n,3,k)
   dl=limit(n,4,k)
   el=limit(n,5,k) if n==5 else 0
   for c in range(-cl,cl+1):
    if n==4 and D==p**3 and (16*c+t**3)%p:continue
    # f = X^n-t X^(n-1)+b X^(n-2)+c X^(n-3)+d X^(n-4)+e (n=5)
    s3=t*k-b*t-3*c
    for d in range(-dl,dl+1):
     if n==4 and ((D==p**3 and (256*d-t**4)%p) or d==0):continue
     stats[0]+=2*el if n==5 else 1
     s4=t*s3-b*k-c*t-4*d
     if not k*k<=n*s4<=n*k*k or s3*s3>k*s4:continue
     # Nonnegative determinant of Gram(1,x,x^2)
     if (n*k-t*t)*(n*s4-k*k)<(n*s3-t*k)**2:continue
     # All roots real and distinct => derivative has simple real roots
     v=[d,c,b,-t,1]
     if n==5:v=[0]+v
     F=fmpz_poly(v)
     if F.derivative().discriminant()<=0:continue
     for e in (range(-el,el+1) if n==5 else (1,)):
      if not e:continue
      if n==5:
       F[0]=e
      stats[1]+=1
      disc=int(F.discriminant())
      if disc<=0 or disc%D:continue
      stats[2]+=1
      m=math.isqrt(disc//D)
      if m*m*D!=disc:continue
      stats[3]+=1
      if real_count(F)!=n:continue
      stats[4]+=1
      fac=F.factor()[1]
      if len(fac)>1:continue
      stats[5]+=1
      candidates.append([n,*list(map(int,F.coeffs())),disc,m])
 return stats,candidates
if __name__=='__main__':
 F=fmpz_poly([-1,0,1])
 assert real_count(F)==2 and real_count(fmpz_poly([1,0,1]))==0
 # Include all squared lengths up to the stated conservative limits.
 for row in [(4,p,8),(4,p**3,252),(5,p**2,21)]:
  stats,res=scan(*row)
  print(row,stats,len(res),flush=True)
  print(res[:20])
  if row[1]==p:
   assert not res
   continue
  with open('trial'+str(row[0])+'.csv','w') as f:csv.writer(f).writerows(res)
