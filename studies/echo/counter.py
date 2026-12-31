# /// script
# dependencies=["numpy","scipy","python-flint"]
# ///
"""Vary sample budget, angle and inversion after freezing the ten primes."""
from experiment import *
R,_=read()
v=evalz(1j*y0)
def scores(tag,A,w,unit):
 sv=linalg.svdvals(A)
 rank=int(sum(sv>1.e-10*sv[0]))
 rms=(abs(v)*unit*.01*np.linalg.norm(1/sv)) if rank==n else None
 cond=sv[0]/sv[-1] if rank==n else None
 row=[tag,len(A),rank,sv[0],sv[-1],cond,rms]
 print(tag,rank,cond,rms,flush=True)
 w.writerow(row)
 return rank
with open('counter.csv','w')as f:
 out=csv.writer(f);out.writerow(['pattern','matrix_rows','numeric_rank','largest_sv','smallest_sv','condition','expected_rms_1pct'])
 for angle in [45,0,90,44,30,5]:
  a=R*.05*np.exp(1j*pi*angle/180)
  plus=evalz(z(a),10);minus=evalz(z(-a),10)
  scores('one side '+str(angle),plus,out,1.)
  scores('two sides stacked '+str(angle),np.vstack((plus,minus)),out,1.)
  scores('difference '+str(angle),(plus-minus)/2,out,1/math.sqrt(2))
 # generic different layouts, without precision control
 for t in range(3):
  phases=rng.uniform(0,2*pi,size=(n,1))
  K=field(R*.05*np.exp(1j*phases),10)
  scores('random angles '+str(t),K,out,1/math.sqrt(2))
 # Using a different diagonal independently at each site
 wgt=(rng.integers(2,size=(n,1))-.5)*pi/2
 scores('random diagonals',field(R*.05*np.exp(1j*wgt),10),out,1/math.sqrt(2))
