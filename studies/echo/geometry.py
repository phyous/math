"""Exact integer check of the sites, rotations and degeneracy maps."""
from math import isqrt,prod,gcd
from fractions import Fraction
import csv
p=257
M=p*p
B=M*(M+1)
s=10
n=1<<s
def prime(t):return t>=2 and all(t%j for j in range(2,isqrt(t)+1))
def near(m=10):
 out=[]
 for k in range(100000):
  for a in (M-k,M+1+k):
   q=a*a+B
   if q%2 and prime(q):
    out.append(a)
    if len(out)>=m:return out
 raise ValueError
A=near(s)
P=[a*a+B for a in A]
Q=prod(P)
I=(1,0,0,1)
J=(0,-M-1,M,0)
def dot(X,Y):
 a,b,c,d=X;e,f,g,h=Y
 return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def det(X):return X[0]*X[3]-X[1]*X[2]
def adj(X):return X[3],-X[1],-X[2],X[0]
def rot(a,e):return a,-e*(M+1),e*M,a
def divide(X,d):
 assert not any(t%d for t in X)
 return tuple(t//d for t in X)
def sig(U,k):
 # diag(1/d,1) [[1,k],[0,1]] U, d=det(U)
 a,b,c,f=U;d=det(U)
 assert (a+k*c)%d==(b+k*f)%d==0 and c%M==0
 S=((a+k*c)//d,(b+k*f)//d,c,f)
 assert det(S)==1
 return S
def signs(i):return [1-2*((i>>j)&1) for j in range(s)]
def subproducts(i):
 L=[I]
 for a,e in zip(A,signs(i)):
  U=rot(a,e)
  L+=[dot(X,U) for X in L]
 return L
def crt(i):
 return sum(-a*pow(e*M,-1,q)*(Q//q)*pow(Q//q,-1,q) for a,q,e in zip(A,P,signs(i)))%Q
def exact():
 assert prime(257) and len(set(P))==s and all(q%2 and prime(q) and gcd(q,B)==1 for q in P)
 assert all(det(rot(a,1))==q and dot(rot(a,1),rot(a,-1))==(q,0,0,q) for a,q in zip(A,P))
 # Product projections are certified over integers. The other way to check
 # each site is to compute its translation by CRT and its coset by a bottom row.
 H=set();C=set()
 with open('sites.csv','w') as f:
  out=csv.writer(f);out.writerow(['index','signs_lsb_first','h','sigma11','sigma12','sigma21','sigma22'])
  for i in range(n):
   U=subproducts(i)
   G=U[-1]
   assert det(G)==Q
   k=crt(i)
   assert k==(-G[0]*pow(G[2],-1,Q))%Q
   S=sig(G,k);H.add(k);C.add(S[3]*pow(S[2],-1,Q)%Q)
   out.writerow([i,''.join('+' if e==1 else '-' for e in signs(i)),k,*S])
   # d sigma(w) = gamma G_d(w),  gamma in Gamma0(M)
   for X in U:
    d=det(X)
    assert Q%d==0 and X[1]*M==-X[2]*(M+1) and X[0]==X[3]
    ga=divide(dot((d*S[0],d*S[1],S[2],S[3]),adj(X)),d)
    assert det(ga)==1 and ga[2]%M==0
 assert len(H)==len(C)==n
 print('sites',len(H),'distinct cosets',len(C),'identities',n*n)
 print('Q',Q)
 with open('angles.csv','w') as f:
  out=csv.writer(f);out.writerow(['a','prime','cosine_numerator','cosine'])
  for a,q in zip(A,P):out.writerow([a,q,a*a-B,float(Fraction(a*a-B,q))])
 lo=prod(1-Fraction(abs(a*a-B),q) for a,q in zip(A,P))
 hi=prod(1+Fraction(abs(a*a-B),q) for a,q in zip(A,P))
 assert lo>Fraction(9929,10000)**2 and hi<Fraction(10072,10000)**2
 assert Fraction(10142,10000)**2<hi/lo<Fraction(10143,10000)**2
 print('singular value bounds',float(lo)**.5,float(hi)**.5,'condition',float(hi/lo)**.5)
if __name__=='__main__':exact()
