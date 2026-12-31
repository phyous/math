# /// script
# dependencies = ["numpy","scipy>=1.15"]
# ///
"""Test the rules against real spherical harmonics, leakage and noise."""
import numpy as np,csv
from fractions import Fraction as F
from itertools import permutations,product
from scipy.special import sph_harm_y
from math import isqrt
def basis(P,L):
 x,y,z=P.T
 az=np.mod(np.arctan2(y,x),2*np.pi)
 pol=np.arccos(np.clip(z/np.sqrt(x*x+y*y+z*z),-1,1))
 cols=[]
 for l in range(L+1):
  for k in range(-l,l+1):
   v=sph_harm_y(l,abs(k),pol,az)
   u=v.real if k==0 else (v.imag if k<0 else v.real)*np.sqrt(2)
   cols.append(u*np.sqrt(4*np.pi))
 return np.column_stack(cols)
def points(rows):
 ps=[];w=[]
 for r in rows:
  v=tuple(int(r[k])for k in 'xyz')
  P=sorted({(a*i,b*j,c*k)for i,j,k in permutations(v)for a,b,c in product((-1,1),repeat=3)})
  assert len(P)==int(r['orbit_size'])
  ps+=P;w+=[float(F(r['weight_per_direction']))]*len(P)
 return np.array(ps),np.array(w)
def directions(n):
 P=[]
 for i in range(-isqrt(n),isqrt(n)+1):
  for j in range(-isqrt(n),isqrt(n)+1):
   a=n-i*i-j*j
   if a<0 or isqrt(a)**2!=a:continue
   for k in {-isqrt(a),isqrt(a)}:P.append((i,j,k))
 return np.array(P)
def err(E):return float(max(abs(np.linalg.eigvalsh(E))))
rows=list(csv.DictReader(open('rules.csv')))
with open('mixing.csv','w')as f:
 writer=csv.writer(f);writer.writerow(['L','n','points','equal_worst','equal_rms','exact_worst_float','variance_ratio','max_leak_lplus2'])
 for l in range(1,21):
  group=[r for r in rows if int(r['L'])==l];P,q=points(group)
  n=int(group[0]['shell'])
  assert set(map(tuple,P))==set(map(tuple,directions(n)))
  J=(l+1)**2
  modes=basis(P,l+2)
  V=modes[:,:J]
  uniform=V.T@V/len(q)
  W=V.T@(q[:,None]*V)
  extra=V.T@(q[:,None]*modes[:,(l+2)**2:])
  delta=err(uniform-np.eye(J));epsilon=err(W-np.eye(J))
  assert epsilon<5e-12
  leakage=np.linalg.svd(extra,compute_uv=False)[0]
  writer.writerow([l,n,len(q),delta,np.linalg.norm(uniform-np.eye(J))/np.sqrt(J),epsilon,len(q)*(q@q),leakage])
  if l==4:
   assert leakage>.1
   print('shell 81',delta,epsilon,'leak',leakage)
   np.savetxt('unweighted.csv',uniform,delimiter=',',fmt='%.14g')
   np.savetxt('weighted.csv',W,delimiter=',',fmt='%.14g')
   # Test the variance cost with independent equal-variance observation errors.
   rng=np.random.default_rng(20261230)
   errs=np.vstack([np.vstack([v.mean(axis=1),v@q]).T for v in (rng.standard_normal((10000,len(q)))for _ in range(50))])
   rel=np.var(errs,axis=0)
   print('empirical variance penalty',rel[1]/rel[0],'predicted',len(q)*(q@q))
   assert abs(rel[1]/rel[0]-len(q)*(q@q))<.006
# Check the stated equal-weight comparisons directly
for n in [1,41,81,281,531,581,941,9029]:
 Y=basis(directions(n),4)
 print(n,len(Y),err(Y.T@Y/len(Y)-np.eye(25)))
assert np.array_equal(directions(4**6),directions(1)*64) or set(map(tuple,directions(4**6)))==set(map(tuple,directions(1)*64))
