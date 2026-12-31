# /// script
# dependencies = ["numpy","scipy","mpmath"]
# ///
"""Independent controls. No assumption of a spectral gap in the numeric checks."""
import math, csv, cmath, random
import numpy as np
from scipy.integrate import quad
from scipy.special import hyp2f1, erfc
import mpmath as mp
rng=random.Random(456150)
# Spectral multiplier using the Legendre function vs Poisson angular integral.
mp.mp.dps=44
e=0
for r in (.05,.9,3.,6.,11.):
 edge=mp.legenp(-mp.mpf('.5'),0,mp.cosh(r)).real
 for k in (0,.1,1,4):
  arg=-mp.mpf('.5')+1j*k
  measured=mp.quad(lambda th:(mp.exp(r)*mp.cos(th)**2+mp.exp(-r)*mp.sin(th)**2)**arg,[0,mp.pi/4,mp.pi/2])*2/mp.pi
  expected=mp.legenp(arg,0,mp.cosh(r))
  e=max(e,float(abs(measured-expected)))
  assert abs(measured)<=(1+r)*mp.exp(-r/2)
  assert abs(measured)<=edge+1e-28
 slow=mp.legenp(-mp.mpf('.5')+mp.mpf('.28'),0,mp.cosh(r)).real
 assert slow>edge
print('spherical transform max error', e)
assert e<1e-23
r=35
v=float(mp.legenp(-mp.mpf('.5')+mp.mpf('.28'),0,mp.cosh(r)).real)
print('subthreshold multiplier / proposed tempered majorant',v/((1+r)*math.exp(-r/2)))
assert v>(1+r)*math.exp(-r/2)
# H^2 walk directly via Mobius steps at finite t. Independently compare its loss distribution
# with the sum of Busemann delays using the *same* physical paths.
n=120000
R=np.random.default_rng(66598)
x=np.zeros(n);y=np.ones(n);time=np.full(n,70.);B=np.zeros(n);steps=np.zeros(n)
while (time>0).any():
 j=np.flatnonzero(time>0)
 s=np.minimum(time[j],R.random(len(j))**(-2)); time[j]-=s
 a=math.pi*R.random(len(j));c=np.cos(a);h=np.sin(a)
 z=np.exp(-s);b=h*h+z*z*c*c
 x[j]+=y[j]*c*h*(1-z*z)/b
 y[j]*=z/b
 B[j]+=s+np.log(b)
 steps[j]+=1
rad=np.arccosh(1+(x*x+(y-1)**2)/(2*y))
assert abs(B+np.log(y)).max()<1.e-10 and (rad<=70.00000001).all()
print('max negative difference R-B',max(0,-(rad-B).min()),'mean difference',np.mean(rad-B))
assert np.min(rad-B)>-1e-10
assert np.mean(rad-B)<1.42
assert abs((steps==1).mean()-70**(-.5))<.005
# Direct mean loss for given length, without using the identity for log-cosh.
for L in (1,2,5,9):
 v=quad(lambda theta:-math.log(math.cos(theta)**2+math.exp(-2*L)*math.sin(theta)**2),0,math.pi/2)[0]*2/math.pi
 assert abs(v-(L-2*math.log(math.cosh(L/2))))<2e-9
# Fixed-length control. The scaled loss grows without bound when lengths are fixed.
print('mean delay, fixed unit step',1-2*math.log(math.cosh(.5)))
# Isotropic sheet label check by independently rebuilding full SL2(Z) matrices using arbitrary precision.
from pathlib import Path
import subprocess
check=r'''
#define main original_sheet_main
#include "sheets.cpp"
#undef main
#include <iostream>
int main(){
  Q M(16319); long double x,y;
  while(std::cin>>x>>y)std::cout<<M.label(x,y)<<"\n";
}
'''
source=Path('control_sheet.cpp'); source.write_text(check)
subprocess.run(['c++','-std=c++17','control_sheet.cpp','-o','control_sheet'],check=True)
pts=[(rng.uniform(-500,500),10**rng.uniform(-9,4)) for _ in range(3500)]
obs=list(map(int,subprocess.check_output(['./control_sheet'],input=''.join(f'{x} {y}\n' for x,y in pts),text=True).split()))
for (xx,yy),label in zip(pts,obs,strict=True):
 z=mp.mpc(str(xx),str(yy))
 # Multiply forward reducing matrices. For g=[[a,b],[c,d]], inverse bottom row is [-c,a].
 a,b,c,d=1,0,0,1
 while True:
  h=int(mp.floor(z.real+mp.mpf('.5')))
  a,b=a-h*c,b-h*d;z-=h
  if abs(z)>=1: break
  z=-1/z
  a,b,c,d=-c,-d,a,b
 assert a*d-b*c==1
 ref=(a*pow(-c,-1,16319))%16319 if c%16319 else 16319
 assert label==ref
print('sheet labels checked',len(obs))
for row in csv.DictReader(open('sheets.csv')):
 n=int(row['n_per_set'])
 assert abs(float(row['uniform_control']))<5*.5/math.sqrt(n)
 assert abs(float(row['origin_atom'])-float(row['time'])**(-.5)) < 5*.5/math.sqrt(2*n)
print('held-out uniform control and no-turn atom passed for 18 cases')
