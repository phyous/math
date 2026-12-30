# /// script
# dependencies=["python-flint"]
# ///
"""Test local maximality using cosets and characteristic polynomials of multiplication."""
from flint import fmpz_mat,fmpz_poly,fmpq_mat
from itertools import product
p=257
def obstruction(d,c,basis,r,k):
 mat=fmpz_mat([[0,0,0,-d],[1,0,0,-c],[0,1,0,96],[0,0,1,1]])
 G=mat.charpoly()
 P=[mat**j for j in range(4)]
 def Z(c):
  return sum((m*z for m,z in zip(P,c)),fmpz_mat(4,4))
 def integral(A,t):
  return all(x%(t**(4-j))==0 for j,x in enumerate(A.charpoly().coeffs()))
 L=[Z(w) for w in basis]
 assert all(integral(X,k) for X in L)
 disc=G.discriminant()*fmpz_mat(basis).det()**2//(k**8)
 assert disc==257**3*r*r
 count=0
 for v in product(range(r),repeat=4):
  if not any(v):continue
  C=sum((x*a for x,a in zip(L,v)),fmpz_mat(4,4))
  assert not integral(C,k*r)
  count+=1
 print(G,'nonintegral cosets',count,'residual prime',r,'valuation 2')
 return G
if __name__=='__main__':
 A=obstruction(256,-241,[[9,0,0,0],[0,9,0,0],[3,3,3,0],[5,3,0,1]],3,9)
 C=obstruction(770,273,[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]],7,1)
 B=fmpz_poly([256,16,-96,-1,1])
 c,d=16,256
 R=fmpz_poly([4*(-96)*d-d-c*c,-c-4*d,96,1])
 assert R(-32)==0
 print(B,'reducible cubic resolvent',R.factor())
 import csv
 ids=list(csv.reader(open('trial4.csv')))
 assert len(ids)==3 and not list(csv.reader(open('trial5.csv')))
 assert {tuple(map(int,z[1:6])) for z in ids}=={tuple(map(int,x.coeffs()))for x in [A,B,C]}
