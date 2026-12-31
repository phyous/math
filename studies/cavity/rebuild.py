# /// script
# dependencies=["numpy","scipy"]
# ///
from modes import *
from scipy.optimize import minimize_scalar
import csv,sys
def locate(center,odd):
 M=math.ceil((center+90)/(np.pi*np.sqrt(3)))
 def score(t):
  Z=operator(t,odd,M)
  Z/=np.linalg.norm(Z,axis=0)
  return np.linalg.svd(Z,compute_uv=False)[-1]
 def refine(t):
  # Newton correction from the residual orthogonal to all coefficient changes.
  for i in range(7):
   Z=operator(t,odd,M);w=solve(t,odd,M)[2]
   step=1e-6
   D=(operator(t+step,odd,M)-operator(t-step,odd,M))@w/(2*step)
   A=Z[:,1:]
   v=D-A@np.linalg.lstsq(A,D,rcond=None)[0]
   inc=-(v@(Z@w))/(v@v)
   t+=inc
   if abs(inc)<2e-14:break
  return t
 # Select the nearest detected frequency, without considering detector outcome.
 g=np.linspace(center-.6,center+.6,81);s=[score(t)for t in g]
 S=[i for i in range(1,len(s)-1) if s[i-1]>s[i]<s[i+1]]
 for i in sorted(S,key=lambda j:abs(g[j]-center)):
  p=minimize_scalar(score,bounds=(g[i-1],g[i+1]),method='bounded',options=dict(xatol=1e-8))
  t=refine(p.x)
  if abs(t-center)<.65 and score(t)<1e-10:return t
 raise ValueError('no candidate')
def frame(t,odd):
 # The Hecke identities, a second set of test heights, and pointwise
 # inversion tests use data excluded from the SVD fit.
 s,h,c=solve(t,odd)
 verify=operator(t,odd,len(c),(.218,.285,.333,.411,.52),640)
 err=np.linalg.norm(verify@c)/np.linalg.norm(c)
 assert s<2e-11 and err<1e-10 and hecke_test(c)<1e-8
 k=Profile(t)
 x=np.linspace(-.49,.49,300);y=.675+.22*np.sin(np.arange(len(x)))
 r=x*x+y*y
 e=max(abs(k.eval(x,y,c,odd)-k.eval(-x/r,y/r,c,odd)))
 # At y<.866 the usual truncation is too short. Repeat with a much larger basis
 # fitted on independent heights, long enough for the unreduced coordinates.
 M=math.ceil((t+130)/(2*math.pi*.45))
 _,_,extra=solve(t,odd,M,ht=(.108,.142,.16,.20,.217),N=1024)
 S=max(abs(k.eval(x,y,extra,odd)-k.eval(-x/r,y/r,extra,odd)))
 assert S<1e-9 and max(abs(extra[:len(c)]-c))<1e-9
 print('mode',t,odd,'singular',s,'held-out',err,'Hecke',hecke_test(c),'short',e,'extended',S,flush=True)
 return c
if __name__=='__main__':
 suffix='holdout-' if '--holdout' in sys.argv else ''
 start=95 if suffix else 91
 roots=list(csv.DictReader(open(suffix+'seeds.csv')))
 with open(suffix+'coefficients.csv','w')as f:
  w=csv.writer(f);w.writerow(['group','seed','t','odd','Fourier coefficients beginning at n=1'])
  for family in ['close','spread']:
   for i,r in enumerate(roots):
    odd=int(r['odd'])
    t=float(r['spectral_parameter']) if family=='close' else locate(start+15*i,odd)
    y=frame(t,odd)
    w.writerow([family,r['label'] if family=='close' else start+15*i,t,odd,*y])
    f.flush()
