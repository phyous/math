# /// script
# dependencies=["python-flint"]
# ///
"""Separate Gaussian quadrature of the two highlighted large examples.
Unlike the full sweep, integrate the contrast and each mean directly."""
from flint import arb,acb,ctx
import csv
ctx.prec=330
H=240
m=128
A=arb(3).zeta()*arb(11)/(2*arb.pi()**2)  # 11/12 times zeta(3)/zeta(2)
ns=[10**35,10**37]
logs=[((arb(n)/A).log()/3) for n in ns]
assert all(1.e11<t.exp()<1.e13 for t in logs)
# Re(s) = 23/8, analytic disks radius 5/8, one panel has radius 1/4.
# Max L^3.5 < 10^46; integrands bounded by 1e52 on each complex disk.
B=10**52
tail=2*B*(H+2)*(-arb(H)).exp()
q=arb(2)/5
# Gauss and integral agree on a Taylor polynomial of degree 2*m-1.
# Sum of absolute weights and interval lengths over [-H,H] is 4H.
trunc=4*H*B*q**(2*m)/(1-q)
print('error',trunc.str(8),tail.str(8),flush=True)
assert trunc+tail<arb('1e-43')
R=arb(0,'1e-43')
v=[[arb(0)for j in range(3)]for n in ns]
nodes=[arb.legendre_p_root(m,k,weight=True)for k in range(m)]
def beta(w):
 return (w.zeta(arb(1)/4)-w.zeta(arb(3)/4))*(-w*arb(4).log()).exp()
for k in range(2*H):
 if k%100==0:print('panel',k,flush=True)
 for x,w in nodes:
  s=acb(arb(23)/8,(2*k+1+x)/4)
  m0=s.gamma()*(s+1).zeta()*w/4
  u=(-s*arb(2).log()).exp()
  r=(s-1).zeta()/s.zeta()
  O=(1-2*u)*r/(1-u)
  c=-u*(1+beta(s-1)/beta(s))
  h=s*(2*(r+1)-u*(1+O))
  for i,l in enumerate(logs):
   v0=(l*s).exp()*m0
   for j,a in enumerate([c,(h+s*c)/2,(h-s*c)/2]):
    v[i][j]+=(a*v0).real
out=list(csv.DictReader(open('giant.csv')))
for i,n in enumerate(ns):
 delta,r1,r3=[x/arb.pi()+R for x in v[i]]
 z=next(z for z in out if int(z['n'])==n)
 assert delta.overlaps(arb(z['one_minus_three']))
 L=logs[i].exp()
 eps1=abs((r1*L/2-n)/L**2)
 eps3=abs((r3*L/2-n)/L**2)
 assert eps1<arb('1e-5') and eps3<arb('1e-5')
 print(n,delta.str(26),eps1.str(8),eps3.str(8))
