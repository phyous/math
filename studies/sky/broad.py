# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""All shells, scale-invariant Sachs-Wolfe toy model. Interval evaluation away from touching."""
from flint import arb, ctx
from functools import cache
from fractions import Fraction as F
from math import comb, factorial as fac, isqrt
from itertools import product
import csv
from exact import score,decimal
ctx.prec=220
pi=arb.pi()
def ball(a):return arb(a.numerator)/int(a.denominator)
def rat(q):
 m,e=q.man_exp()
 return F(int(m))*F(2)**int(e)
def err(a):return arb(0,a.upper())
M=64
R=isqrt(M)
shells={0:[0]*(M+1),4:[0]*(M+1)}
for x,y,z in product(range(-R,R+1),repeat=3):
 n=x*x+y*y+z*z
 if 0<n<=M:
  shells[0][n]+=1
  shells[4][n]+=F(5,3)*(x**4+y**4+z**4)-n*n
@cache
def Z(l,j):
 # Sum P_l(m) norm(m)^(-2j-l). Use Ewald splitting for slow terms.
 s=j+l//2
 if j>20:
  tail=27*arb(M)**(arb('2.5')-j)/(j-arb('2.5'))
  return sum(ball(shells[l][n])/n**s for n in range(1,M+1))+err(tail)
 b=arb("1.5")+l-s
 a=(1/(-b)-arb(1)/s) if l==0 else arb(0)
 for n,u in enumerate(shells[l]):
  if u:
   z=pi*n
   a+=ball(u)*(z.gamma_upper(s)/z**s+z.gamma_upper(b)/z**b)
 # For n>64, both powers of t on [1,infty) are <= t^21.
 # Each integral <= exp(-pi*n)/(pi*n-21). Bound shell by 27*n^(7/2).
 n=M+1
 tail=2*54*arb(n)**4*(-pi*n).exp()
 return pi**s/fac(s-1)*(a+err(tail))
def Q(l,j):
 # coefficient of a^(2j-1) in Q_l(a) on (-1,1)
 def q(k):return F(1,2*k-1) if k>0 else F(0)
 if l==0:return q(j)
 return (3*q(j)-30*q(j-1)+35*q(j-2))/8+{1:F(55,24),2:-F(35,8)}.get(j,0)
@cache
def coeff(l,j):
 # moments of the convolution of two signed P2(u)/2 measures on [-1,1]
 def u(k):return F(2*k,(2*k+3)*(2*k+1))
 v=sum(comb(2*j,2*k)*u(k)*u(j-k) for k in range(j+1))
 return -4*pi*Z(l,j)*ball(Q(l,j)*v/(2*j*4**j))
def trace(l,r,J):
 a=pi/3 if l==0 else arb(0)
 for j in range(2,J+1):
  a+=coeff(l,j)*r**(-2*j)
 return a+err(4*pi*17*16/(2*J+2)*r**(-2*J-2)/(1-r**(-2)))
def known(c):
 r=1-c
 h=(1-r**arb('0.4'))/c
 q=r*h/(1-h+r*h)
 return (1+abs((1-q)**arb('1.5')-(1-h)**arb('1.5')))/2
assert Z(0,2)<17 and Z(4,2)>0
assert Q(4,2)==-8
print('Z',Z(0,2),Z(4,2),'limit',3*Z(4,2)/5,flush=True)
with open('broad.csv','w') as file:
 w=csv.writer(file)
 w.writerow(['cube_side_over_diameter','contrast_lo','contrast_hi','aligned_lo','aligned_hi','blind_lo','blind_hi','scaled_contrast'])
 for r0 in ['1.25','1.35','1.5','2','2.5','3','4','5','10']:
  r=arb(r0)
  T=trace(0,r,130);B=trace(4,r,130)
  c=15*B/(4*T+9*B)
  assert c>0 and c<arb('.5')
  # Mixture score Lipschitz constant at most 7/4 on 0<=c<=.5.
  center=F(round(rat(c.mid())*10**23),10**23)
  delta=rat(abs(c-ball(center)).upper())
  a,b,_,_=score(center,50)
  a-=2*delta;b+=2*delta
  k=known(c)
  assert b-a<F(1,10**14)
  row=[r0,decimal(rat(c.lower()),17),decimal(rat(c.upper()),17,True),
       decimal(rat(k.lower()),16),decimal(rat(k.upper()),16,True),
       decimal(a,19),decimal(b,19,True),str((c*r**4).str(10))]
  print(*row,flush=True);w.writerow(row)
print('interval checks passed')
