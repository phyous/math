# /// script
# dependencies = ["numpy","scipy"]
# ///
from shells import *
import numpy as np
import scipy.linalg as la
def spectra():
 data=[list(map(int,line)) for line in list(csv.reader(open('moments.csv')))[1:]]
 n=np.array([r[0] for r in data])
 W=np.array([np.array(r[2:],float)/(6.*r[1]*r[0]**4) for r in data])
 eig=[]
 for d,r,C in radial():
  Q=np.linalg.cholesky(np.array(matrix(C,sphere))/945)
  F=np.linalg.inv(Q)
  G=np.einsum('ijr,nr->nij',C,W)
  eig.extend([np.linalg.eigvalsh(F@G@F.T)]*(3 if r in [1,2] else 1))
 Y=np.column_stack(eig)
 assert Y.shape[1]==25 and np.max(abs(Y.sum(axis=1)-25))<1e-10
 E=np.max(abs(Y-1),axis=1);rms=np.sqrt(((Y-1)**2).mean(axis=1))
 rec=np.flatnonzero(E<=np.minimum.accumulate(E))
 with open('frontier.csv','w') as f:
  w=csv.writer(f);w.writerow(['n','directions','min','max','worst','rms'])
  for i in sorted(set(rec)|set(np.flatnonzero(np.isin(n,[1,581,941])))):
   row=[int(n[i]),data[i][1],Y[i].min(),Y[i].max(),E[i],rms[i]]
   w.writerow(row)
   print(*[round(float(x),6) for x in row])
 print('first', [(bound,int(n[E<bound][0])) for bound in [.5,.4,.3,.25,.2,.15,.1,.075,.05,.04,.03,.025,.02,.01] if np.any(E<bound)])
 return n,E,Y
if __name__=='__main__':spectra()
