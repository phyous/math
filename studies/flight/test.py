# /// script
# dependencies = ["numpy","mpmath","scipy"]
# ///
"""Run directly from this folder with uv run --python 3.12 test.py."""
import subprocess as sp, math,csv
import mpmath as mp
import numpy as np
from scipy.stats import levy_stable
mp.mp.dps=64
sp.run(['c++','-std=c++17','-O3','radial.cpp','-o','radial'],check=True)
# Check the stable large-distance branch with the ordinary law of cosines.
worst=0
for line in sp.check_output(['./radial','check'],text=True).splitlines():
 a,b,u,r=map(mp.mpf,line.split(','))
 x=mp.acosh(mp.cosh(a)*mp.cosh(b)+(2*u-1)*mp.sinh(a)*mp.sinh(b))
 worst=max(worst,float(abs(x-r)))
assert worst<5e-8
print('max absolute error, 300 direct high-precision cosine-law cases',worst,flush=True)
def constant(a):
 alpha=mp.mpf(a)
 # the change of variable u=L^(-alpha) makes U uniform
 mu=mp.quad(lambda u:2*(mp.log(2)-mp.log1p(mp.exp(-u**(-1/alpha)))),[0,1])
 return float(mu/mp.gamma(1-alpha))
def target(a,s):
 if s==0:return 1.
 if a==.5:return math.erfc(s/2)
 # P(S^(-a) >= s). Unit Laplace exponent. SciPy S1, beta=1.
 return levy_stable.cdf(s**(-1/a),a,1,scale=math.cos(math.pi*a/2)**(1/a))
with open('radial.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['alpha','trials','T','s_in_kappa_units','time','inside','observed','target','mc_se'])
 for a,n,p,seed in [(.5,80000,20,281219), (1/3,48000,24,321034), (2/3,48000,16,233091)]:
  c=constant(a)
  print('alpha',a,'kappa',c,flush=True)
  data=sp.check_output(['./radial',str(a),str(n),str(p),str(c),str(seed)],text=True)
  for ln in data.splitlines():
   fields=ln.split(',');T,s=map(float,fields[2:4]);v=float(fields[-1])
   u=target(a,s)
   w.writerow(fields+[u,math.sqrt(v*(1-v)/n)])
   if s==1 or (T==2**p and s in (.5,2.,3.)):print(int(T),s,round(v,6),round(u,6),flush=True)
  f.flush()
