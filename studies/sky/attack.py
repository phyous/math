# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Fresh checks by full rotations, actual wave vectors, Gaussian simulation and q-series."""
from fractions import Fraction as F
from math import isqrt, sqrt, pi
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.optimize import brentq
from scipy.integrate import quad
import csv
def matrices():
 B=np.zeros((5,3,3))
 B[0]=np.diag([1,-1,0])/sqrt(2)
 B[1]=np.diag([1,1,-2])/sqrt(6)
 for k,(i,j) in enumerate([(1,0),(2,0),(2,1)]): B[k+2,i,j]=B[k+2,j,i]=1/sqrt(2)
 return B
B=matrices()
def modes(n):
 a=isqrt(n)
 xyz=np.arange(-a,a+1)
 # brute force all triples
 x,y,z=np.meshgrid(xyz,xyz,xyz)
 ok=(x*x+y*y+z*z==n)
 return np.column_stack([x[ok],y[ok],z[ok]])/sqrt(n)
def cov(n):
 v=modes(n)
 F=sqrt(7.5)*np.einsum('ai,kij,aj->ak',v,B,v)
 C=F.T@F/len(v)
 assert np.max(abs(C-np.diag(C.diagonal())))<1e-13
 assert np.ptp(C.diagonal()[:2])<1e-13 and np.ptp(C.diagonal()[2:])<1e-13
 assert abs(C.trace()-5)<1e-13
 return C,F
def euler(n):
 # Haar quadrature via Euler angles. n points in each azimuth and n/2 Gauss nodes in cos beta.
 u=np.arange(n)*(2*pi/n)
 t,w=np.polynomial.legendre.leggauss(n//2)
 a,b,c=np.meshgrid(u,np.arccos(t),u,indexing='ij')
 R=Rotation.from_euler('ZYZ',np.stack([a,b,c],axis=-1).reshape((-1,3))).as_matrix()
 weights=np.broadcast_to(w[None,:,None],a.shape).ravel()/(2*n*n)
 return np.einsum('aik,bkl,ail->abi',R,B[:2],R),weights
def density_factory(c,n):
 # use uniform quadrupole eigenvalues on the unit circle, invariant S = cos(3b).
 M,w=euler(n)
 def mean(s):
  b=np.arccos(s)/3
  # B1 represents (-1,-1,2) with a sign reversed. B0 swaps the first two.
  d=np.sin(b)*M[:,0,:]-np.cos(b)*M[:,1,:]
  h=(d*d).sum(1)
  return ((1-c)*(1-c*h)**(-2.5)*w).sum()
 return mean
def orientation_average(c,n=48):
 g=density_factory(c,n)
 # Split at empirical crossing. The separate exact series enclosure does not require
 # the full likelihood to be monotone or to have exactly one crossing.
 z=brentq(lambda s:g(s)-1,0.,1.,xtol=1e-13)
 acc=.5+sum(quad(lambda s:abs(g(s)-1),l,r,epsabs=1e-13)[0] for l,r in [(0,z),(z,1)])/4
 return acc,z
rows=list(csv.DictReader(open('accuracy.csv')))
for line in rows:
 n=int(line['shell']); c=float(F(line['contrast']))
 C,A=cov(n)
 assert len(A)==int(line['N'])
 assert abs(c-(1-C[4,4]/C[0,0]))<1e-13
 if n in (5,13,17,101):
  ref=float(line['blind_lo'])
  for K in (32,64):
   a,z=orientation_average(c,K)
   print(n,'Euler',K,'blind',a,'abs_diff',abs(a-ref),flush=True)
   if K==64:assert abs(a-ref)<1e-10
# Shell sign, rank and doubling controls
assert np.linalg.matrix_rank(cov(1)[0])==2 and np.linalg.matrix_rank(cov(3)[0])==3
for n in (5,11,13):
 assert np.max(abs(cov(4*n)[0]-cov(n)[0]))<1e-14
print('rank 2 (n=1), rank 3 (n=3), doubling controls passed')
# Independent samples of real waves, known orientation. Compare log likelihood
# in the 5D angular model, not using the Beta tail formula.
C,A=cov(5)
rng=np.random.default_rng(20261230)
correct=[];m2=[]
inv=np.linalg.inv(C)
for signal in (False,True):
 total=0;s2=0
 for j in range(50):
  X=(rng.standard_normal((20000,len(A)))@A/sqrt(len(A))) if signal else rng.standard_normal((20000,5))
  X/=np.linalg.norm(X,axis=1)[:,None]
  vals=np.einsum('bi,ij,bj->b',X,inv,X)
  pred=(np.linalg.det(C)*vals**5<1)
  total+=int(np.sum(pred==signal))
  tensor=np.einsum('bi,ijk->bjk',X,B)
  s2+=54*np.sum(np.linalg.det(tensor)**2)
 correct.append(total);m2.append(s2/1e6)
print('direct tests, two million skies',correct,sum(correct)/2e6,'shape second moments',m2)
assert abs(sum(correct)/2e6-float(rows[0]['aligned']))<.0016
assert abs(m2[0]-1/3)<.002
# An independent q-series enumeration by theta products, all levels <= 10^5.
from scipy.signal import fftconvolve
M=100000;xs=np.arange(isqrt(M)+1);t=np.zeros(M+1)
t[xs*xs]=2;t[0]=1
r2=np.rint(fftconvolve(t,t)[:M+1])
N=np.rint(fftconvolve(r2,t)[:M+1]).astype(np.int64)
A4=np.rint(fftconvolve(r2,t*np.arange(M+1)**2)[:M+1]).astype(np.int64)
assert np.all(N>=0)
coef=(5*A4-N*np.arange(M+1)**2)
prime=np.ones(M+1,dtype=bool);prime[:2]=False
sf=np.arange(M+1)>0
for p in range(2,M+1):
 if not prime[p]:continue
 prime[2*p::p]=False;sf[p*p::p*p]=False
assert np.all(coef[4::4]==16*coef[1:(M//4)+1])
checks=0
for p in np.where(prime)[0]:
 if p*p>M or p==2:continue
 for r in range(1,M//(p*p)+1):
  def rhs(r):
   s=pow(int(-r%p),int((p-1)//2),int(p))
   if s==p-1:s=-1
   return int(coef[p*p*r])+s*int(p)**4*int(coef[r])+(int(p)**9*int(coef[r//(p*p)]) if r%(p*p)==0 else 0)
  assert int(coef[1])*rhs(r)==rhs(1)*int(coef[r])
  checks+=1
print('half-integral Hecke relations checked',checks)
for line in rows:
 n=int(line['shell']); assert N[n]==int(line['N'])
 assert F(int(3*coef[n]),int(9*A4[n]-n*n*N[n]))==F(line['contrast'])
with open('spectrum.csv','w') as f:
 w=csv.writer(f);w.writerow(['level_min','level_max','squarefree_represented','median_abs_c','p90_abs_c','max_abs_c'])
 for j in range(5):
  n=np.flatnonzero(sf&(N>0)&(np.arange(M+1)>=10**j)&(np.arange(M+1)<10**(j+1))&(9*A4!=N*np.arange(M+1)**2))
  a=np.abs(3*coef[n]/(9*A4[n]-N[n]*n**2))
  w.writerow([10**j,10**(j+1)-1,len(n),np.median(a),np.quantile(a,.90),np.max(a)])
print('checks passed')
# A negative control to the cubic cancellation. Two different unit patterns
# in the SAME frame retain a second-order effect. Compute the cross term by
# Haar integration rather than fitting a power law.
angles=np.arange(16)*2*pi/16
nodes,weights=np.polynomial.legendre.leggauss(10)
a,b,c=np.meshgrid(angles,np.arccos(nodes),angles,indexing='ij')
rot=Rotation.from_euler('ZYZ',np.stack([a,b,c],axis=-1).reshape((-1,3))).as_matrix()
weights=np.broadcast_to(weights[None,:,None],a.shape).ravel()/(2*16**2)
M=np.einsum('aik,bkl,ail->abi',rot,B,rot)
def unit(n):
 a=rng.normal(size=(n,5))
 return a/np.linalg.norm(a,axis=-1)[:,None]
def anis(u):return 2.5*((np.einsum('abi,b->ai',M,u))**2).sum(axis=1)-1
def cross(x,y):
 Q=np.einsum('nb,bij->nij',x,B)
 R=np.einsum('nb,bij->nij',y,B)
 z=np.einsum('nij,nij->n',Q@Q,R@R)
 return (5/6)*((x*y).sum(1)**2-.2-(12/7)*(z-1/3))
for i in range(40):
 x,y=unit(2)
 U=anis(x);V=anis(y)
 assert abs(U@weights)<2e-14 and abs((U*U)@weights-3/7)<2e-14
 assert abs((U*V)@weights-cross(x[None,:],y[None,:])[0])<2e-14
vals=np.concatenate([cross(unit(25000),unit(25000)) for k in range(80)])
assert abs((vals**2).mean()-1/49)<8e-5 and abs(vals).max()<3/7
print('two-pattern check',len(vals),'second moment', (vals**2).mean(), 'mean absolute over four',abs(vals).mean()/4, 'Monte Carlo SE',abs(vals).std()/4/np.sqrt(len(vals)))
