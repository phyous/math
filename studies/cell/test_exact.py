"""Independent forward enumeration. Only integers. No interval sweep or floating point."""
from math import isqrt
from random import Random
from fractions import Fraction as F
from centers import targets
e=F(101,100)**2;inv=e+1/e
V,U=inv.denominator,inv.numerator
# cosh(distance) <= U/(2V)
def forms(n):
 for a in range(1,n+1):
  if n%a:continue
  for b in range(n//a):
   yield (n//a,b,a)
def fits(n,z,mat):
 # Gram reduction of every column pair, taking a closest triangular basis.
 X,Y,D=z
 for h,b,a in mat:
  A=(h*D)**2
  B=h*D*(b*D+a*X)
  C=(b*D+a*X)**2+(a*Y)**2
  while True:
   if A>C:A,C=C,A
   if 2*abs(B)<=A:break
   q=(2*B+A)//(2*A)
   C+=q*(q*A-2*B);B-=q*A
  assert A*C-B*B==(n*D*Y)**2
  if (2*V*(A+C-abs(B)))**2<=3*(U*n*D*Y)**2:return True
 return False
def inverse(z,centers):
 # Distance to x0+i sqrt(3) y0. Clear rational denominators, then square.
 X,Y,D=z
 for x,y,r in centers:
  L=V*((X*r-D*x)**2+Y*Y*r*r+3*(D*y)**2)
  R=U*D*r*y*Y
  if L*L<=3*R*R:return True
 return False
rng=Random(450024)
sample=[(0,1,1),(0,3,1),(-1,2,2),(1,6,2),(500000,866026,1000000)]
while len(sample)<100:
 X=rng.randrange(-5000,5001);Y=rng.randrange(8660,30001)
 if X*X+Y*Y>=10**8:sample.append((X,Y,10000))
def test():
 from math import lcm
 passes=0;positives=0
 for n in range(400,451):
  centers=[]
  for u,v in targets(n):
   t=lcm(u.denominator,v.denominator)
   centers.append((int(u*t),int(v*t),t))
  mat=list(forms(n))
  for z in sample:
   k=fits(n,z,mat)
   assert k==inverse(z,centers),(n,z)
   passes+=1;positives+=int(k)
 # Square target and square parent negative control.
 # A conformal integral basis of index p exists precisely for prime p=2 or 1 mod 4.
 from centers import isprime
 for p in range(3,451):
  if not isprime(p):continue
  found=any(isqrt(p-x*x)**2==p-x*x for x in range(isqrt(p)+1))
  assert found==(p%4==1)
 print(passes,'exact forward/inverse comparisons passed,',positives,'positive. Split/inert test passed.')
if __name__=='__main__':test()
