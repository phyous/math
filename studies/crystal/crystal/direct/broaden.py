# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.3.4","scipy==1.16.3"]
# ///
"""Finite-width whole-zone audit. No energy surface, determinant or prediction used."""
import json,sys,csv,math
import numpy as np
from scipy.stats import qmc
from pathlib import Path
bonds=np.array(json.loads(Path(__file__).with_name('bonds.json').read_text()))
sigmas=np.array([.2,.1,.05,.025,.0125,.00625,.003125,.0015625])
def integrate(rep):
    pts=qmc.Sobol(3,scramble=True,seed=7301+rep).random_base2(int(sys.argv[1]))
    i,j=bonds[:,:2].T
    R=bonds[:,2:]
    tot=np.zeros((len(sigmas),2,5))
    for off in range(0,len(pts),1024):
        k=pts[off:off+1024]
        H=np.zeros((len(k),12,12),complex)
        t=np.exp(2j*np.pi*k@R.T)
        H[:,i,j]=t
        H[:,j,i]=np.conjugate(t)
        E,U=np.linalg.eigh(H)
        # edge currents contract with translations to give all three velocities
        J=-2*np.imag(U[:,i,:].conj()*t[:,:,None]*U[:,j,:])
        v=J.transpose(0,2,1)@R
        sx=(v**2).sum(axis=2)/3
        # angular flux in [100], [110], [111] averaged over signed axes
        mag=np.abs(v)
        flux1=mag.mean(axis=2)
        flux2=(np.maximum(mag[:,:,0],mag[:,:,1])+np.maximum(mag[:,:,0],mag[:,:,2])+np.maximum(mag[:,:,1],mag[:,:,2]))/(3*np.sqrt(2))
        flux3=np.abs(v@np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1]])).mean(axis=2)/np.sqrt(3)
        data=np.stack([np.ones_like(E),sx,flux1,flux2,flux3],axis=-1).reshape(-1,5)
        for h,s in enumerate(sigmas):
            diff=(E.reshape(-1,1)-np.array([0.,2.]))/s
            tot[h]+=(np.exp(-diff.T**2/2)@data)/(s*np.sqrt(2*np.pi))
    return tot/(len(pts)*12)
if __name__=='__main__':
    from multiprocessing import get_context
    start,count,pool=map(int,sys.argv[2:])
    with get_context('spawn').Pool(pool) as mp,open('zone%d.csv'%start,'w') as f:
        out=csv.writer(f);out.writerow(['seed','k','width','E','DOS','T','F100','F110','F111'])
        for rep,X in enumerate(mp.imap(integrate,range(start,start+count)),start):
            print('replicate',rep,flush=True)
            for h,s in enumerate(sigmas):
                for j in range(2):out.writerow([7301+rep,2**int(sys.argv[1]),s,2*j,*X[h,j]])
