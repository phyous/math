# /// script
# dependencies=["python-flint"]
# ///
"""Numerical constants for the Fourier probability proof, a simple pole,
and cross-checks between the independently sampled Mellin calculations."""
from flint import arb,acb,acb_series,dirichlet_char,ctx
import csv
ctx.prec=180;ctx.cap=2
def constants():
 L=arb(10)**11
 # For larger L, the lower bound on the count improves and all errors decrease.
 n=(arb(1)/2-1/L)*(arb(1)/4-1/L)-(arb(2).zeta()-1)/8-L.log()/(4*L)
 assert n>arb('0.04')
 assert (-arb('1.25')).exp()*(1-(-arb('.5')).exp())**2>arb('.04')
 assert (-arb('1.25')).exp()/4>arb('.04')
 assert (arb(1)/2-arb('1.25')**2/24)>arb('.3')
 assert arb('.04')**2*arb('.3')/16>1/arb(40000)
 # If 1/L <= h <= 20/L, m h/2 >= .249, where m is the block size.
 assert (arb('.249').sin()/arb('.249'))/(1-(10/L)**2/6)<arb('.991')
 assert arb('.009')*(L/2-1)>arb('.004')*L
 assert 2*24*arb(3).zeta()<60 and 2*120*arb(3).zeta()/6<50
 K=1200
 a=2*arb('1e-5')*K+50*K**3/L
 assert a<arb('.9') and a.cos()*(-arb('.3')).exp()>arb('.4')
 v=4*arb(40000)*(-arb(K)**2/40000).exp()
 hot=4*arb.pi()**2*L**4*(-L/10000).exp()
 assert v+hot<arb('1e-8')
 assert (arb('.016')-v-hot)/(4*arb.pi()**2)>1/arb(5000)
 assert (160000+hot)/(4*arb.pi()**2)<5000
 print('outer integral after scaling',v.str(8),hot.str(8),'phase <=',a.str(8))
def pole():
 C=dirichlet_char(4,3)
 def completed(y):
  s=acb(arb(1)/2,arb(y));u=(s+1)/2
  return (u*(4/arb.pi()).log()).exp()*u.gamma()*s.dirichlet_l(C)
 assert completed('6.0209489046975966').real>0
 assert completed('6.0209489046975967').real<0
 s=acb(arb(1)/2,arb('6.02094890469759665 +/- 0.00000000000000006'))
 deriv=acb_series([s,1]).dirichlet_l(C)[1]
 assert abs(deriv)>arb('1.309')
 residue=-s.gamma()*(s+1).zeta()*(s-1).dirichlet_l(C)*(-s*arb(2).log()).exp()/deriv
 A=arb(3).zeta()/arb(2).zeta()*11/12
 c=abs(residue)/A.root(6)
 assert c>arb('.00029')
 print('one-sided amplitude constant >=',c.str(12))
def large():
 cols=['L','one_minus_three','two_even_minus_odd_pair','log10_ratio_lower','log10_ratio_upper']
 R=list(csv.DictReader(open('giant.csv')))
 S=list(csv.DictReader(open('check-giant.csv')))
 assert len(R)==len(S)==13
 for i,(x,y) in enumerate(zip(R,S)):
  assert int(x['n'])==int(y['n'])==10**(i+33)
  assert all(arb(x[z]).overlaps(arb(y[z])) for z in cols)
  assert all(arb(r['max_mean_error_in_L2'])<arb('1e-5') for r in [x,y])
  if i==2:assert arb(x[cols[-2]])>150
  if i==4:assert arb(x[cols[-1]])<-379
 print('Mellin checks passed',len(R))
if __name__=='__main__':constants();pole();large()
