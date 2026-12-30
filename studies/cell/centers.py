"""All inverse triangular hits for 1% area-preserving stretch. Exact integers."""
import math,csv
from fractions import Fraction as F
from functools import cache
S=2**30
def floorsqrt3(f):
 return math.isqrt((3*f.numerator**2)//(f.denominator**2))
def isprime(n):return n>1 and all(n%j for j in range(2,math.isqrt(n)+1))
def sigma(n):return sum(k for k in range(1,n+1) if n%k==0)
@cache
def targets(n):
 # First column u=(a,c), second v=(b,d). Multiplication by rho rotates
 # the triangular lattice by 60 degrees. Work in its closed positive sector.
 # Squared length of u is s, 2*dot(u,v) is h.
 out=set()
 for a in range(math.isqrt(2*n)+1):
  for c in range(math.isqrt(2*n)+1):
   s=a*a+a*c+c*c
   if 4*s<n or 20*s>21*n: continue
   g=math.gcd(a,c)
   if n%g:continue
   i=a//g;j=c//g
   if j:
    d=(n//g*pow(i,-1,j))%j
    b=(i*d-n//g)//j
   else:d=n//g;b=0
   assert a*d-b*c==n
   h=(2*a+c)*b+(a+2*c)*d
   step=2*s//g
   for l in range((-2*s-h)//step,(2*s-h)//step+1):
    h0=h+step*l
    if 5*abs(h0)<=6*s:out.add((F(h0,2*s),F(n,2*s)))
 return out
def bound(x,y):
 # x, sqrt(3)*y are the hyperbolic center coordinates.
 e=F(101,100)**2
 return (int(x*S//1),floorsqrt3(S*y*(e+1/e)/2),floorsqrt3(S*y*(e-1/e)/2))
if __name__=='__main__':
 p=[n for n in range(400,451) if isprime(n)]
 assert p==[401,409,419,421,431,433,439,443,449]
 with open('centers.dat','w') as f:
  for group,ns,res in [(str(n),[n],14) for n in range(400,451)]+[
   ('432_fine',[432],20),('449_fine',[449],20),('420_fine',[420],20),('450_fine',[450],20),
   ('pair',[432,420],19),('trio',[432,420,450],19),
   ('four',[432,420,450,440],19),('five',[432,420,450,440,424],20),
   ('primes',p,20),('all',list(range(400,451)),16)]:
   z=sorted(set().union(*(targets(n) for n in ns)))
   f.write(f'{group} {res} {len(z)} {sum(sigma(n) for n in ns)}\n')
   for a,b in z:f.write('%d %d %d\n'%bound(a,b))
