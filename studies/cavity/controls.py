# /// script
# dependencies=["numpy","scipy","mpmath"]
# ///
"""Recheck threshold decisions in a second coordinate system for both panels."""
from detector import *
import mpmath as mp
mp.mp.dps=55
def special(f):
 # Compare after a single common normalization, never per evaluation point.
 x=np.array([.7,1.2,3,7,12,13.423,.51*f.t,.86*f.t,f.t,f.t+8,f.t+32,f.t+90])
 u=f.profile(x)
 z=np.array([float(mp.re(mp.besselk(1j*mp.mpf(f.t),mp.mpf(v))*mp.exp(mp.pi*mp.mpf(f.t)/2))) for v in x])
 q=u@z/(z@z)
 return max(abs(u-q*z))/max(abs(u))
def check(holdout):
 prefix='holdout-' if holdout else ''
 waves=profiles(prefix)
 err=max(map(special,waves))
 print(prefix or 'first', 'max normalized K error',err,flush=True)
 assert err<5e-12
 G=global_gram(waves,226,95)
 for q,f in enumerate(waves):f.coef/=np.sqrt(G[q,q])
 locations=np.loadtxt(prefix+'centers.csv',delimiter=',',skiprows=1)
 n=len(locations)
 with ThreadPoolExecutor(5) as pool:
  M=np.array(list(pool.map(lambda pos: local(waves,*pos,.1,1.45,True),locations)))
 rows=list(csv.DictReader(open(prefix+'detectors.csv')))
 both=[]
 for j,group in enumerate(['close','spread']):
  freq=[f.t for f in waves[6*j:6*j+6]]
  K=M[:,6*j:6*j+6,6*j:6*j+6]
  amin=np.linalg.eigvalsh(K)[:,0]
  diag=np.diagonal(K,axis1=1,axis2=2)
  direct=diag.min(axis=1)
  L=np.array([float(r['min']) for r in rows if r['group']==group and float(r['r'])==.10])
  multi=np.array([float(r['min']) for r in rows if r['group']==group and float(r['r'])>=.10]).reshape(-1,n).min(axis=0)
  assert max(abs(amin-L))<1e-9 and np.array_equal(amin<.5,L<.5)
  assert np.all(direct>=amin-1e-10)
  f=(amin<.5);inner=locations[:,1]<=2
  both.append(f)
  print(group,len(f), 'range',min(freq),max(freq),'mean',np.mean(freq),'min gap',min(np.diff(sorted(freq))))
  print('alternative chart max abs diff',max(abs(amin-L)),'closest margin',min(abs(amin-.5)))
  print('any mixture',sum(f),'of which no solo',sum(f&(direct>=.5)),'any group-and-radius',sum(multi<.5))
  print('mean individual failure',np.mean(diag<.5),'any solo',sum(direct<.5),'central region',sum(f&inner),'of',sum(inner))
  with open(prefix+group+'-checks.csv','w')as file:
   out=csv.writer(file);out.writerow(['id','y','alternative_min','least_single','multi_r_min'])
   out.writerows(zip(range(n),locations[:,1],amin,direct,multi))
 print('only close',sum(both[0]&~both[1]),'only spread',sum(~both[0]&both[1]),'both',sum(both[0]&both[1]),flush=True)
check(False)
check(True)
