# /// script
# dependencies=["python-flint"]
# ///
"""Rigorous vertical trapezoid for the route partition functions and their means."""
from flint import arb,acb,ctx,dirichlet_char
import csv,sys
alt='--check' in sys.argv
ctx.prec=390 if alt else 340
steps=91 if alt else 80
height=256 if alt else 240
sigma=arb(13)/4 if alt else arb(3)
# Both strips have half width 1/2, inside [2.5,3.75]. L < 1e16.
# Bound for M(s) and s*M(s) is 1e6 L^3.75 (1+|v|)e^(-|v|).
h=arb(1)/steps
bound=10**66
trap=8*bound/((arb.pi()/h).exp()-1)
trunc=2*bound*(height+2)*(-arb(height)).exp()
err=arb(0,'1e-34')
print('quadrature bounds',trap.str(6),trunc.str(6),flush=True)
assert trap+trunc<arb('1e-34')
A=arb(3).zeta()/arb(2).zeta()*11/12
ns=[10**k for k in range(33,46)]
Ls=[(arb(n)/A).root(3) for n in ns]
assert all(L>10**11 and L<10**16 for L in Ls)
logs=[L.log() for L in Ls]
C=dirichlet_char(4,3)
# columns Z_even, Z_one, Z_three and first radial moments, before factors
total=[[arb(0) for j in range(6)]for n in ns]
for k in range(steps*height+1):
 s=acb(sigma,k*h)
 u=(-s*arb(2).log()).exp()
 F=(s-1).zeta()/s.zeta()
 if alt:
  def beta(z):
   return (z.zeta(arb(1)/4)-z.zeta(arb(3)/4))*(-z*arb(4).log()).exp()
  G=beta(s-1)/beta(s)
 else:G=(s-1).dirichlet_l(C)/s.dirichlet_l(C)
 H=(1-2*u)*F/(1-u)
 m=s.gamma()*(s+1).zeta()*(1 if k==0 else 2)
 if alt:
  factors=[F-u*F*u/(1-u)+1,F-u*(H+G)/2+(1-u),F-u*(H-G)/2+1]
 else:
  factors=[F+1-u*d for d in (F-H,1+(H+G)/2,(H-G)/2)]
 terms=[v*m for v in factors]
 for i,logL in enumerate(logs):
  z=(s*logL).exp()
  for j,g in enumerate(terms):
   y=g*z
   total[i][j]+=y.real
   total[i][j+3]+=(s*y).real
 if k%4000==0:print('sample',k,flush=True)
name='check-giant.csv' if alt else 'giant.csv'
with open(name,'w')as f:
 w=csv.writer(f);w.writerow(['n','L','one_minus_three','two_even_minus_odd_pair','max_mean_error_in_L2','log_endpoint_allowance','log10_ratio_lower','log10_ratio_upper'])
 for i,n in enumerate(ns):
  L=Ls[i]
  x=[q*h/(2*arb.pi())+err for q in total[i]]
  delta=x[1]-x[2]
  eta=2*x[0]-x[1]-x[2]
  deviations=[abs((r*L/2-n)/L**2) for r in x[3:]]
  maxerr=max([z.upper() for z in deviations])
  assert maxerr<arb('1e-5')
  exposure=2*arb(5000).log()
  assert delta.rad()<arb('1e-21')
  lo=(delta-exposure)/arb(10).log();hi=(delta+exposure)/arb(10).log()
  print(n.bit_length(),delta.str(10),maxerr.str(4),exposure.str(7),lo.str(8),hi.str(8),flush=True)
  w.writerow([n]+[r.str(26) for r in [L,delta,eta,maxerr,exposure,lo,hi]])
