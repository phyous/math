# /// script
# dependencies=["sympy","python-flint"]
# ///
"""Independent search using resultant polynomials, unfiltered intervals and round_two."""
import math,itertools
import sympy as sy
from flint import fmpz_poly
x=sy.Symbol('x')
p=257
def scan(n,cap,D,C,Dmax,E):
 # work with alternate sign convention (negative trace) and global
 # coefficient bounds. Discriminants are polynomials in the constant term.
 y=sy.Symbol('y')
 C2,C3,C4,C5=sy.symbols('a b c d')
 G=x**n+C2*x**(n-1)+C3*x**(n-2)+C4*x**(n-3)+C5*x**(n-4)+(y if n==5 else 0)
 if n==4:G=G.subs(C5,y)
 formula=sy.Poly(sy.resultant(G,G.diff(x),x),y).all_coeffs()
 assert (-1)**(n*(n-1)//2)==1
 val=sy.lambdify([C2,C3,C4,C5],formula,'math')
 total=0;seen=set();matched=0
 for t in range(n//2+1):
  for b in range(-cap//2,2):
   if not 1<=t*t-2*b<=cap:continue
   for c in range(-C,C+1):
    if n==4 and D==p**3 and ((8*b-3*t*t)%p or (16*c-t**3)%p):continue
    for d in (range(-Dmax,Dmax+1) if n==5 else [0]):
     words=val(t,b,c,d)
     # All possible constant terms, using residues of discriminant mod 257.
     if n==4 and D==p**3:
      r=pow(t,4,p)*pow(256,-1,p)%p
      how=range(r-((E+r)//p)*p,E+1,p)
     else:
      how=range(-E,E+1)
     total+=len(how)-(0 in how)
     if n==5:
      h,i,j,k,l=[a%p for a in words]
      how=[e for e in how if e and not ((((h*e+i)*e+j)*e+k)*e+l)%p]
     for e in how:
      if e==0:continue
      val0=0
      for a in words:val0=val0*e+a
      if val0<=0 or val0%D or D*math.isqrt(val0//D)**2!=val0:continue
      matched+=1
      g=sy.Poly(G.subs({C2:t,C3:b,C4:c,C5:d,y:e}),x)
      if not g.is_irreducible or g.count_roots(-sy.oo,sy.oo)<n:continue
      R,m=sy.polys.numberfields.round_two(g)
      seen.add((int(m),int(g.discriminant())))
      if m==D:
       assert n==4 and sy.polys.numberfields.galois_group(g)[0].order()!=24
 print(n,D,total,matched,sorted(seen),flush=True)
 return seen
assert not scan(4,8,257,12,0,5)
assert scan(4,252,p**3,2010,0,3970)=={(p**3*9,p**3*81**2),(p**3,p**3*128**2),(p**3*49,p**3*7**2)}
assert not scan(5,21,p**2,87,89,37)
