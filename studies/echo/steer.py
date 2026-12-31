# /// script
# dependencies=["numpy","scipy","python-flint"]
# ///
"""Create source data for the angle control. Rank in this plot is numerical."""
from experiment import *
R,W=read()
g=evalz(1j*y0)
with open('steer.csv','w')as f:
 out=csv.writer(f);out.writerow(['angle','rank','condition','rms_1pct','corner_16x16_row_major'])
 for angle in [-1,0,5,10,15,20,25,30,35,40,44,45,46,50,55,60,65,70,75,80,85,90]:
  if angle==-1:
   out.writerow(['center',1,'','',*([float(g)]*256)])
   continue
  A=field(R*.05*np.exp(1j*angle*pi/180),10)
  S=linalg.svdvals(A)
  rank=sum(S>S[0]*1e-10)
  cond=S[0]/S[-1] if rank==n else None
  rms=abs(g)*.01/math.sqrt(2)*np.linalg.norm(1/S) if rank==n else None
  out.writerow([angle,rank,cond,rms,*A[:16,:16].ravel()])
  print(angle,rank,cond,rms,flush=True)
