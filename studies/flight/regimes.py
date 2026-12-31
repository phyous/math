# /// script
# dependencies = ["scipy","numpy"]
# ///
"""Holdout. Shorter path lengths and three border cases. This tests the lift only."""
import math, numpy as np, subprocess as sp, csv
from scipy.special import gamma, ndtr
from scipy.stats import levy_stable
from scipy.integrate import quad
def loss(a):
 return quad(lambda u: 2*(math.log(2)-math.log1p(math.exp(-u**(-1/a)))),0,1,epsabs=1e-13)[0]
def profile(a,x):
 if a==1:
  return .5-quad(lambda t: math.exp(-math.pi*t/2)*math.sin(t*(1-np.euler_gamma-math.log(t)-x))/t,0,36,epsabs=1e-12)[0]/math.pi
 if 1<a<2:return levy_stable.cdf(x,a,1,scale=(gamma(1-a)*math.cos(a*math.pi/2))**(1/a))
 return ndtr(x)
def sigma(a):
 mu=a/(a-1); d=loss(a)
 def h(u):
  l=u**(-1/a)
  return quad(lambda x:(-math.log(math.cos(x)**2+math.exp(-2*l)*math.sin(x)**2)-d*l/mu)**2,0,math.pi/2)[0]*2/math.pi
 # integrate in w=u^(1/a) instead to remove boundary singularity at a=3
 return math.sqrt(quad(lambda w:h(w**a)*a*w**(a-1),0,1,epsabs=1e-8)[0])
sp.run(['c++','-O3','-std=c++17','regimes.cpp','-o','regimes'],check=True)
with open('regimes.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['alpha','flights_scale','T','time','s','paths','inside','observed','target','mc_se'])
 for a in (1.,1.5,2.,3.):
  d=loss(a)
  if a>1: mu=a/(a-1)
  if a>2: sd=sigma(a)
  print('alpha',a,'d',d,'sigma',sd if a>2 else '-',flush=True)
  Q=[]; args=[]
  for n in (256,4096,32768):
   center=n*(math.log(n) if a==1 else mu)
   T=center-d*n
   if a==1:b=d*n/math.log(n)
   elif a<2:b=d*n**(1/a)/(mu-d)
   elif a==2:b=d*math.sqrt(n*math.log(n))/(mu-d)
   else:b=sd*math.sqrt(n)*mu/(mu-d)
   for s in [-2.,-1.,0.,1.,2.]:
    args.extend([str(center+s*b),str(T)])
    Q.append([a,n,T,center+s*b,s])
  data=sp.check_output(['./regimes',str(a),'6000',str(541882+int(10*a)),*args],text=True)
  for row,ln in zip(Q,data.splitlines(),strict=True):
   k=int(ln); v=k/6000; expect=profile(a,-row[-1])
   w.writerow(row+[6000,k,v,expect,math.sqrt(v*(1-v)/6000)])
   if row[-1]==0 or row[1]==32768:print(row[1],row[-1],round(v,4),round(expect,4),flush=True)
  f.flush()
