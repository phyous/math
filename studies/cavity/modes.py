"""Reconstruct level-one Maass waves from spectral parameters."""
import ctypes as c, numpy as np, math
from functools import lru_cache
lib=c.CDLL('./bessel.so')
P=c.c_void_p
lib.make_profile.argtypes=[c.c_double];lib.make_profile.restype=P
lib.del_profile.argtypes=[P];lib.del_profile.restype=None
lib.evaluate.argtypes=[P,c.c_longlong,P,P];lib.evaluate.restype=None
lib.eig.argtypes=[P,c.c_longlong,P,P,c.c_int,P,c.c_int,P];lib.eig.restype=None
def a(x):return np.ascontiguousarray(x,dtype=np.float64)
def ptr(A):return A.ctypes.data
class Profile:
 def __init__(self,t):self.p=lib.make_profile(float(t));self.t=t
 def __del__(self):lib.del_profile(self.p)
 def __call__(self,x):
  x=a(x);z=np.empty_like(x)
  lib.evaluate(self.p,x.size,ptr(x),ptr(z));return z
 def eval(self,x,y,coef,odd):
  x=a(x);y=a(y);coef=a(coef);z=np.empty_like(x)
  assert x.shape==y.shape
  lib.eig(self.p,x.size,ptr(x),ptr(y),len(coef),ptr(coef),int(odd),ptr(z))
  return z
def reduce(x,y):
 x,y=np.broadcast_arrays(x,y);x=np.array(x,float);y=np.array(y,float)
 for i in range(30):
  x-=np.rint(x)
  r=x*x+y*y;idx=r<1-1e-14
  if not idx.any():return x,y
  x[idx]/=-r[idx];y[idx]/=r[idx]
 raise ValueError
twopi=2*np.pi
@lru_cache(maxsize=24)
def setup(M,odd,ht,N):
 w=twopi*np.arange(1,M+1)
 # Fourier projection at low test heights, with symmetry to halve the work
 x=(np.arange(N//2)+.5)/N
 y=np.array(ht)
 trig=np.sin if odd else np.cos
 H=trig(w[:,None]*x[None,:])*(4/N)
 X,Y=reduce(x[None,:],y[:,None])
 vals=trig(w*X[:,:,None])*np.sqrt(Y[:,:,None])
 return w,y,H,vals,Y[:,:,None]*w
def operator(t,odd,M=None,ht=(.197,.251,.319,.362,.427),N=512):
 if M is None:M=math.ceil((t+85)/(np.pi*np.sqrt(3)))
 w,y,H,vals,arg=setup(M,odd,tuple(ht),N)
 k=Profile(t)
 D=np.sqrt(y[:,None])*k(y[:,None]*w)
 Z=-H@(vals*k(arg))
 Z[:,np.arange(M),np.arange(M)]+=D
 return Z.reshape(-1,M)
def solve(t,odd,M=None,**args):
 Z=operator(t,odd,M,**args)
 L=np.linalg.norm(Z,axis=0)
 B=Z/L
 u,s,v=np.linalg.svd(B,full_matrices=False)
 coef=v[-1]/L;coef/=coef[0]
 return s[-1],s[-2],coef
def hecke_test(coef):
 v=np.r_[0.,coef];err=0
 for i in range(2,len(v)):
  for j in range(2,(len(v)-1)//i+1):
   e=sum(v[i*j//d**2] for d in range(1,math.gcd(i,j)+1) if i%d==0 and j%d==0)
   err=max(err,abs(e-v[i]*v[j]))
 return err
