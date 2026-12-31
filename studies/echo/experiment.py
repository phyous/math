# /// script
# dependencies=["numpy","scipy","python-flint"]
# ///
"""Compare actual 1024 x 1024 response matrices and run reconstruction trials."""
from eigenwave import *
from scipy.optimize import brentq
from scipy import linalg
from flint import fmpz
rng=np.random.default_rng(728509)
def read():
 rows=list(csv.DictReader(open('angles.csv')))
 samples=list(csv.DictReader(open('sites.csv')))
 assert len(samples)==n and len(rows)==s
 values=np.array([int(r['a']) for r in rows])
 for r in rows:assert fmpz(r['prime']).is_prime()
 # Recover sign choices from the sites. Use the bottom row, not the sign strings.
 mat=[]
 for r in samples:
  a,b,c,d=[int(r[k]) for k in ('sigma11','sigma12','sigma21','sigma22')]
  assert a*d-b*c==1 and c%M==0
  e=[]
  for p0,v in zip(P,values):
   res=d*pow(c,-1,p0)*M*pow(int(v),-1,p0)%p0
   assert res in [1,p0-1];e.append(1 if res==1 else -1)
  assert e==signs(int(r['index']))
  mat.append(e)
 # Acting in the disk uses conjugate eigenvalue divided by eigenvalue.
 E=np.array(mat,dtype=float)
 roots=np.empty((n,n),dtype=np.complex128);roots[:,0]=1
 W=np.empty((n,n));W[:,0]=1
 for j,a in enumerate(values):
  K=1<<j
  u=a+1j*math.sqrt(B)*E[:,j]
  roots[:,K:2*K]=roots[:,:K]*(np.conj(u)/u)[:,None]
  W[:,K:2*K]=W[:,:K]*E[:,j,None]
 assert len(set(tuple(x)for x in E))==n
 assert np.max(abs(W.T@W-n*np.eye(n)))==0.
 return roots,W
def field(w,terms=13):
 return (evalz(z(w),terms)-evalz(z(-w),terms))/2
def slope_check(R):
 D=(R.imag+R.real)
 sv=linalg.svdvals(D)/math.sqrt(n)
 assert abs(sv.max()/sv.min()-1.0142747561419065)<1e-12
 print('limiting slope',sv.min(),sv.max())
def proof_sample():
 # Check the group action on perturbed sites against a different integer matrix route
 # at high precision. Includes subproducts with 100-digit entries.
 from flint import acb,arb,ctx
 ctx.prec=3200
 def act(G,w):return (G[0]*w+G[1])/(G[2]*w+G[3])
 err=arb(0)
 for i in [0,1,36,121,99,777,1023]:
  U=subproducts(i);S=sig(U[-1],crt(i))
  for j in [0,1,2,7,59,386,618,994,1023]:
   X=U[j];d=det(X)
   T=divide(dot((d*S[0],d*S[1],S[2],S[3]),adj(X)),d)
   Z=acb(0,(arb(M+1)/M).sqrt())
   w=acb(1,1)/(20*arb(2).sqrt())
   start=Z*(1+w)/(1-w)
   # first lift, project by d, return using inverse T
   direct=act(adj(T),act(S,start)*d)
   val=(direct-Z)/(direct+Z)
   ratio=arb(1)
   for k,(a,e) in enumerate(zip(A,signs(i))):
    if (j>>k)&1:ratio=ratio*(a-e*M*Z)/(a+e*M*Z)
   difference=val-w*ratio
   assert difference.contains(0) and abs(difference)<arb('1e-150')
 print('63 high-precision perturbed site identities passed')
 ctx.prec=120
def main():
 R,W=read()
 proof_sample()
 slope_check(R)
 root=brentq(lambda r:value(r,pi/4,26),.25,.26,xtol=2e-14)
 print('zero of first column near',root)
 V=evalz(1j*y0)
 g=1/math.sqrt(n)
 with open('outcomes.csv','w') as f:
  out=csv.writer(f);out.writerow(['direction','rho','rank_relative_1e-10','max_sv','min_sv','condition','normalized_defect'])
  out.writerow(['center',0,1,V*n,0,'inf',''])
  for angle in [0,90,45]:
   r=.05;K=field(R*(r*np.exp(1j*pi*angle/180)))
   sv=linalg.svdvals(K)
   rank=np.count_nonzero(sv>1e-10*sv[0])
   cn=sv[0]/sv[-1] if rank==n else 'inf'
   expected=(K[0,0]*W*np.array([1 if j.bit_count()%4 in (0,1) else -1 for j in range(n)]))
   change=linalg.svdvals(K-expected)[0]/(abs(K[0,0])*math.sqrt(n)) if angle==45 else ''
   print(angle,rank,sv[0],sv[-1],cn,change,flush=True)
   assert rank==(n if angle==45 else n//2)
   out.writerow([angle,r,rank,sv[0],sv[-1],cn,change])
 assert change<.0181 and cn<1.037
 assert np.max(abs(K-field(R*(r*np.exp(1j*pi/4)),8)))<3e-16
 np.savetxt('strength.csv',sv,delimiter=',',header='singular_value',comments='')
 # Check normalized errors for 256 synthetic unit coefficient vectors.
 C=rng.standard_normal((n,256));C/=np.linalg.norm(C,axis=0,keepdims=True)
 Y=K@C
 with open('noise.csv','w') as f:
  out=csv.writer(f);out.writerow(['relative_to_single_center','trials','rms_l2','median_l2','p95_l2','worst_observed','expected_rms'])
  for noise in [0.,.001,.01,.05,.1]:
   sigma=noise*abs(V)
   measurements=Y+sigma*(rng.standard_normal(Y.shape)-rng.standard_normal(Y.shape))/2
   est=linalg.solve(K,measurements)
   err=np.linalg.norm(C-est,axis=0)
   theory=sigma/math.sqrt(2)*np.linalg.norm(1/sv)
   rms=np.sqrt(np.mean(err**2))
   assert abs(theory-rms)<.02*theory+1e-11
   out.writerow([noise,C.shape[1],rms,np.median(err),np.quantile(err,.95),err.max(),theory])
   print('noise',noise,'RMS',rms,'expected',theory)
 # Sensitivity to number of sites, using the first powers of two in the same design
 with open('progression.csv','w') as f:
  out=csv.writer(f);out.writerow(['n','center_rank','diagonal_rank','condition','min_sv','max_sv'])
  for j in range(s+1):
   k=2**j
   y=linalg.svdvals(K[:k,:k])
   out.writerow([k,1,k,y[0]/y[-1],y[-1],y[0]])
 # A deliberately bad larger radius check.
 bad=field(R*(root*np.exp(1j*pi/4)),30)
 assert np.max(abs(bad[:,0]))<1e-14
 print('blind radius maximum first column',np.max(abs(bad[:,0])))
if __name__=='__main__':main()
