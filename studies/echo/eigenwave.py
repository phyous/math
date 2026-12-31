# /// script
# dependencies=["scipy","numpy"]
# ///
from geometry import *
import math
import numpy as np
from scipy.special import k0,k1
from functools import cache
pi=math.pi
y0=math.sqrt((M+1)/M)
@cache
def first_factor(l):
 assert prime(l)
 if l==p:return 0
 if l==2 or pow(p,(l-1)//2,l)==1:
  # In the real quadratic field of discriminant 257 the class number is 3.
  # A split prime is principal iff |x^2 - 257*y^2| = 4*l. A norm -1
  # unit lets us balance the embeddings, with |y| < 2 sqrt(l).
  principal=False
  for b in range(isqrt(4*l)+1):
   for z in [p*b*b-4*l,p*b*b+4*l]:
    if z>=0 and isqrt(z)**2==z and (isqrt(z)-b)%2==0:principal=True
  u=pow(l,64,p)
  assert u in (1,p-1)
  return (2 if principal else -1)*(1 if u==1 else -1)
 return 0
@cache
def coeff(j):
 if j==1:return 1
 l=next(d for d in range(2,j+1) if not j%d)
 if l==p:return 0
 return first_factor(l)*coeff(j//l)-(coeff(j//(l*l)) if j%(l*l)==0 else 0)
def evalz(z,t=20,gradient=False):
 x,y=z.real,z.imag
 q=0;qx=0;qy=0
 for j in range(1,t+1):
  a=coeff(j)
  if not a:continue
  v=2*pi*j
  c,s,k=np.cos(v*x),np.sin(v*x),k0(v*y)
  q+=a*c*k
  if gradient:
   qx-=a*v*s*k
   qy-=a*v*c*k1(v*y)
 h=np.sqrt(y)
 return (h*q,h*qx,h*qy+.5*q/h) if gradient else q*h
def z(w):return 1j*y0*(1+w)/(1-w)
def value(r,theta,t=20):
 w=r*np.exp(1j*theta)
 return (evalz(z(w),t)-evalz(z(-w),t))*.5
def slope(r,theta,t=20):
 w=r*np.exp(1j*theta)
 def one(u):
  _,x,y=evalz(z(u),t,True)
  dz=-2*y0*u/(1-u)**2
  return dz.real*x+dz.imag*y
 return (one(w)-one(-w))*.5
if __name__=='__main__':
 from scipy.optimize import brentq
 print('A',A,'wave',evalz(1j*y0,20,True),[coeff(j) for j in range(1,25)])
 for r in np.arange(.01,.701,.01):
  V=value(r,pi/4,50)
  D=slope(r,pi/4,50)
  if r<.1 or round(r*100)%5==0:print('test',round(r,4),V,D,D/V)
  if r>.01 and D*last<0:
   ans=brentq(lambda x:slope(x,pi/4,60),r-.01,r)
   print('extreme',ans,value(ans,pi/4,60),slope(ans,pi/4,60))
  last=D
