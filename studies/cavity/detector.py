# /// script
# dependencies=["numpy","scipy","mpmath"]
# ///
"""Numerical experiment on a modular surface. Probability area normalization."""
from modes import *
from scipy.special import roots_legendre
from concurrent.futures import ThreadPoolExecutor
import csv,sys
from math import pi,sinh,cosh
class Wave:
 def __init__(self,r):
  self.group,self.seed=r[0],r[1]
  self.t,self.odd=float(r[2]),int(r[3])
  self.profile=Profile(self.t);self.coef=np.array(list(map(float,r[4:])))
 def __call__(self,x,y):return self.profile.eval(x,y,self.coef,self.odd)
def profiles(suffix=""):
 return [Wave(r)for r in list(csv.reader(open(suffix+'coefficients.csv')))[1:]]
def gram(waves,X,Y,w):
 x,y=reduce(X.ravel(),Y.ravel())
 assert y.min()>=math.sqrt(.75)-1e-12
 A=np.array([f(x,y) for f in waves])
 return (A*w.ravel())@A.T
def global_gram(waves,nx=180,nu=68):
 # Strip x in [-.5,.5], u=log(y/sqrt(1-x*x)), log bands up to 5.
 x,v=roots_legendre(nx);x=x*.5;v=v*.5
 u,w=roots_legendre(nu)
 G=np.zeros((len(waves),len(waves)))
 for i in range(20):
  s=(u+1)*.125+i*.25
  Y=np.sqrt(1-x*x)[:,None]*np.exp(s)[None,:]
  W=v[:,None]*(w*.125)[None,:]/Y*(3/pi)
  G+=gram(waves,np.broadcast_to(x[:,None],Y.shape),Y,W)
 return G
@lru_cache(maxsize=100)
def quadrature(r,factor=1.,alt=False):
 # Radial and angular integrals. The Euclidean-coordinate alternative has an
 # entirely different Jacobian, and also changes the angular starting phase.
 k=170*sinh(r)
 nr=int((22+1.02*k)*factor+.99)
 nq=int((40+2.85*k)*factor+.99)
 x,w=roots_legendre(nr);u=(x+1)[:,None]/2
 a=2*pi*(np.arange(nq)[None,:]+(.301 if alt else 0))/nq
 h=2*sinh(r/2)**2
 if alt:
  X=sinh(r)*u*np.cos(a)
  Y=cosh(r)+sinh(r)*u*np.sin(a)
  W=(w[:,None]/2)*u*(1+cosh(r))/(nq*Y**2)
 else:
  rho=np.sqrt(h/(2+h*u**2))*u
  z=rho*np.exp(1j*a)
  p=1j*(1+z)/(1-z)
  X,Y=p.real,p.imag
  W=np.broadcast_to(w[:,None]*u/nq,X.shape)
 assert abs(W.sum()-1)<1e-12
 return X,Y,W
def local(waves,x,y,r,factor=1.,alt=False):
 X,Y,W=quadrature(r,factor,alt)
 return gram(waves,x+y*X,y*Y,W)
def centers(n,seed):
 rng=np.random.default_rng(seed)
 a=[]
 while len(a)<n:
  x=rng.uniform(-.5,.5);v=rng.uniform(0,2/math.sqrt(3))
  if v*v*(1-x*x)<=1:a.append((x,1/v))
 return a
def run(holdout=False):
 n=1024 if holdout else 512
 suffix="holdout-" if holdout else ""
 waves=profiles(suffix)
 assert len(waves)==12 and [f.odd for f in waves[:6]]==[f.odd for f in waves[6:]]
 G=global_gram(waves)
 for Q,f in enumerate(waves):f.coef/=np.sqrt(G[Q,Q])
 err=np.max(abs(global_gram(waves,232,85)-np.eye(12)))
 print('Global inner products, max residual',err,flush=True)
 assert err<3e-10
 radii=[.08,.10,.15,.2,.3,.5] if holdout else [.04,.10,.20,.36,.60]
 locations=centers(n,668321 if holdout else 441628)
 np.savetxt(suffix+'centers.csv',np.array(locations),delimiter=',',header='x,y',comments='')
 # Explicit cusp falsifier and two representative points.
 for x,y,r in [(0.,75.,.60),(.277,1.,.36),(-.062,1.26,.60),(.27,2.81,.10)]:
  M=local(waves,x,y,r)
  Q=local(waves,x,y,r,1.9,True)
  print('disk',x,y,r,'diag range',M.diagonal().min(),M.diagonal().max(),'independent error',np.max(abs(Q-M)),flush=True)
  assert np.max(abs(Q-M))<2e-9
  if y>70:assert 0<np.linalg.norm(Q)<1e-36
 with open(suffix+'detectors.csv','w')as f,open(suffix+'summary.csv','w')as g,ThreadPoolExecutor(6)as pool:
  out=csv.writer(f);s=csv.writer(g)
  out.writerow(['r','group','id','min','max','operator_deviation','frob2','cross2','trace_per_wave'])
  s.writerow(['r','group','n','median_min','median_max','median_op','mean_op2','p10_min','median_cross2','average_energy','under_half'])
  for r in radii:
   arr=np.array(list(pool.map(lambda pos:local(waves,*pos,r),locations)))
   for j,name in enumerate(['close','spread']):
    K=arr[:,j*6:j*6+6,j*6:j*6+6];eigs=np.linalg.eigvalsh(K)
    assert eigs.min()>-1e-10
    lo=eigs[:,0];hi=eigs[:,-1];q=np.max(abs(eigs-1),axis=1)
    total=np.sum((K-np.eye(6))**2,axis=(1,2))
    cross=total-np.sum((np.diagonal(K,axis1=1,axis2=2)-1)**2,axis=1)
    energy=np.mean(eigs,axis=1)
    for i in range(n):out.writerow([r,name,i,lo[i],hi[i],q[i],total[i],cross[i],energy[i]])
    line=[r,name,n,np.median(lo),np.median(hi),np.median(q),np.mean(q*q),np.quantile(lo,.10),np.median(cross),np.mean(energy),int(sum(lo<.5))]
    s.writerow(line);g.flush()
    print(r,name,*np.round(line[3:],5),flush=True)
if __name__=='__main__':run('--holdout' in sys.argv)
