"""Full, optional Gaia DR4 asteroid reanalysis, offline given the public input archive.

This explicitly imports third-party code ONLY if you supply
  --run-nominal-code ANALYSIS_ZIP NEW_WORK_DIRECTORY
The archive must match the SHA-256 below, from Leandros Perivolaropoulos (2026)
https://doi.org/10.5281/zenodo.25684819 v4.0.0. We use its ephem.py, dynamics.py
and orbits.py unchanged. Its original materials are CC BY 4.0. This script is
a new analysis, with an independent implementation of the nuisance projection
and new shell integration and testing. It uses Gaia DR4 (ESA, DPAC), DE440s
(JPL) and CODES via the archive. See the accompanying paper for credits,
licenses, numerical conventions, pinned dependencies and limitations.

No downloads. Reserve at least 10 GB disk and 6 GB free RAM. A successful run
writes compact output to NEW_WORK_DIRECTORY/derived/. The upstream code
and local caches stay in that work directory. Do not redistribute these.
"""
import os
for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS',
             'VECLIB_MAXIMUM_THREADS','NUMBA_NUM_THREADS'):
    os.environ[name]='1'
from pathlib import Path
import sys
import json
from concurrent.futures import ThreadPoolExecutor
from threading import local
from time import monotonic
from hashlib import sha256
from zipfile import ZipFile

import numpy as np
from numba import njit
import pandas as pd
from scipy.linalg import eigh
from scipy.optimize import nnls
from scipy.stats import t

def source(path):
    if sha256(path.read_bytes()).hexdigest() != 'bcac02dede3b14e79b9346528eb34b952dccebbc3d658f782993aa1a63c77ffa':
        raise ValueError('The archive checksum does not match the audited version.')
    with ZipFile(path) as z:
        for s in 'ephem.py dynamics.py orbits.py header.440 ephem.npz de440s.bsp transits.csv sample.csv impulses.npy products/base_normal.csv'.split():
            p = Path('upstream') / Path(s).name
            p.parent.mkdir(exist_ok=True)
            b = z.read('analysis/' + s)
            if p.exists():
                raise FileExistsError(p)
            else:
                p.write_bytes(b)

def upstream():
    wd = Path.cwd()
    os.chdir('upstream')
    sys.path.insert(0, str(Path.cwd()))
    try:
        import orbits
    finally:
        os.chdir(wd)
    orbits.initialize()
    return orbits

def fit(z, stop, threads, tag='series', multiplier=1.):
    """Record state at final orbit linearization, design, unchanged residuals."""
    original = z.propagate
    stash = local()
    def tracing(t0, state, times, number, k, mp, ma, ids, p, a, step, inj, which):
        step *= multiplier
        stash.final = np.r_[state, step]
        return original(t0, state, times, number, k, mp, ma, ids, p, a, step, inj, which)
    def one(i):
        M, log = z.one(i, step=2., save=True)
        return M, log, stash.final
    z.propagate = tracing
    root = Path(tag)
    root.mkdir(exist_ok=True)
    t0 = monotonic()
    with ThreadPoolExecutor(threads) as pool:
        for j in range(0,stop,50):
            dest = root / f'{j:04}.npz'
            if dest.exists():
                with np.load(dest) as cache:
                    if len(cache['state']) == min(50, stop-j):
                        continue
            mats, logs, states = zip(*pool.map(one, range(j,min(j+50,stop))))
            np.savez(dest, mat=np.vstack(mats), state=states, quality=logs)
            print(j, 'seconds', round(monotonic()-t0,2), 'worst WRMS', round(max(x[3] for x in logs),4), flush=True)
    z.propagate = original

A, B = 1.5, 3.5

V = B**3-A**3

UNIT = 1.e-9   # unit of mass as a fraction of solar mass

@njit(cache=False,nogil=True)
def make_nodes(t, z, ephem, mu):
    # Values r^3 and G=J^{-1}[0;F], and their time derivatives.
    out=np.zeros((len(t),15))
    for i,s in enumerate(t):
        u=(s-1600.)/.25
        j=int(u)-3
        sun=np.zeros(6)
        for k in range(8):
            w=1.
            for l in range(8):
                if k != l: w*=(u-j-l)/(k-l)
            for a in range(3):
                sun[a]+=w*ephem[j+k,0,a]
                sun[3+a]+=w*ephem[j+k,11,a]
        pos=z[i,:3,0]-sun[:3]
        vel=z[i,3:,0]-sun[3:]
        r2=pos@pos
        r3=r2*np.sqrt(r2)
        rate=3*(pos@vel)/r2
        f=-mu/r3*pos
        df=-mu/r3*vel-rate*f
        out[i,0]=s
        out[i,1]=r3
        out[i,2]=rate*r3
        for a in range(6):
            sign=-1. if a<3 else 1.
            k=a+4 if a<3 else a-2
            for b in range(3):
                out[i,a+3]+=sign*z[i,b,k]*f[b]
                out[i,a+9]+=sign*(z[i,b,k]*df[b]+z[i,b+3,k]*f[b])
    return out

def orbit_table(z, index, state, mesh):
    origin=z.t0[index]
    a,b=z.starts[index:index+2]
    times=z.o.t.to_numpy()[a:b]
    base=np.sort(np.r_[times, origin])
    assert np.all(np.diff(base)>1.e-10)
    step=state[6]
    n=np.ceil(np.diff(base)/(.99999*mesh*step)).astype(int)
    idx=np.r_[0,n.cumsum()]
    j0=np.searchsorted(base,origin)
    grid=np.repeat(base[:-1],n)+(np.arange(n.sum())-np.repeat(idx[:-1],n))*np.repeat(np.diff(base)/n,n)
    grid=np.r_[grid,base[-1]]
    np.testing.assert_array_equal(grid[idx],base)
    number=int(z.s.number_mp.iat[index])
    orbit=z.propagate(origin,state[:6].copy(),grid,number,7,*z.args,step,0.,0)
    ntable=make_nodes(grid,orbit,z.args[3],z.MU)
    return ntable,np.delete(idx,j0),idx[j0]

def paths(z, series='series', root='paths', mesh=1., workers=2, stop=None):
    root=Path(root)
    root.mkdir(exist_ok=True)
    start=monotonic()
    with ThreadPoolExecutor(workers) as pool:
        for f in sorted(Path(series).glob('*.npz')):
            i=int(f.stem)
            if stop and i>=stop: break
            dest=root/f.name
            if dest.exists():continue
            with np.load(f) as file:
                state=file['state']
            points,idx,epoch=zip(*pool.map(lambda p:orbit_table(z,p[0],p[1],mesh), enumerate(state,i)))
            np.savez(dest,table=np.vstack(points),length=list(map(len,points)),indices=np.hstack(idx),epoch=epoch)
            print(i, 'seconds',round(monotonic()-start,2),flush=True)

def cases(series='series',root='paths'):
    for fname in sorted(Path(root).glob('*.npz')):
        with np.load(Path(series)/fname.name) as src, np.load(fname) as paths:
            assert len(src['quality'])==len(paths['length'])
            split=np.cumsum(src['quality'][:-1,1].astype(int))
            mats=np.split(src['mat'],2*split)
            inds=np.split(paths['indices'],split)
            tables=np.split(paths['table'],np.cumsum(paths['length'][:-1]))
            for i,(M,ix,p,j0) in enumerate(zip(mats,inds,tables,paths['epoch']),int(fname.stem)):
                yield i,M,ix,p,j0

@njit(cache=False)
def cubic(v,x,y,a,b):
    v[0]=x
    v[1]=a
    v[2]=3*(y-x)-2*a-b
    v[3]=-2*(y-x)+a+b

@njit(cache=False)
def piece(z,i,x,g):
    h=z[i+1,0]-z[i,0]
    cubic(x,z[i,1],z[i+1,1],z[i,2]*h,z[i+1,2]*h)
    for k in range(6):
        cubic(g[k],z[i,k+3]*h,z[i+1,k+3]*h,z[i,k+9]*h*h,z[i+1,k+9]*h*h)

@njit(cache=False)
def poly(x,u):
    return ((x[3]*u+x[2])*u+x[1])*u+x[0]

@njit(cache=False)
def turn(x,t):
    t[0],n=0.,1
    c,b,a=x[1],x[2],3*x[3]
    d=b*b-a*c
    if d>0:
        w=-b-np.copysign(np.sqrt(d),b)
        if a!=0.:
            r=w/a
            if 0.<r<1.:
                t[n]=r
                n+=1
        if w!=0.:
            r=c/w
            if 0.<r<1.:
                t[n]=r
                n+=1
    if n==3 and t[1]>t[2]:t[1],t[2]=t[2],t[1]
    t[n]=1.
    return n

@njit(cache=False)
def inverse(x,low,high,target):
    # Bisect on the monotone arc. low, high in increasing radius order.
    for _ in range(50):
        m=(low+high)*.5
        if poly(x,m)<target:low=m
        else:high=m
    return (low+high)*.5

@njit(cache=False)
def primitive(y,u):
    ans=0.
    for j in range(len(y)-1,-1,-1):
        ans=(ans+y[j]/(j+1))*u
    return ans

@njit(cache=False,nogil=True)
def integrals(z,ix,j0,rad):
    # Separate thin shells X and tails Y=(r^3-c)_+ at each c.
    targets=rad**3
    n=len(rad)
    result=np.zeros((len(ix),6,2*n+2))
    state=np.zeros((6,2*n+2))
    init=state.copy()
    x=np.empty(4)
    g=np.empty((6,4))
    gx=np.empty((6,7))
    t=np.empty(4)
    full=np.zeros(6)
    moment=np.zeros(6)
    j=0
    for i in range(len(z)):
        if i==j0:init[:]=state
        if j<len(ix) and ix[j]==i:
            result[j]=state
            j+=1
        if i==len(z)-1:break
        piece(z,i,x,g)
        gx[:]=0.
        for k in range(6):
            for m in range(4):
                for l in range(4):
                    gx[k,m+l]+=g[k,m]*x[l]
        for h in range(turn(x,t)):
            lo,hi=t[h],t[h+1]
            a,b=poly(x,lo),poly(x,hi)
            sign=1.
            if a>b:
                lo,hi=hi,lo
                a,b=b,a
                sign=-1.
            for k in range(6):
                full[k]=sign*(primitive(g[k],hi)-primitive(g[k],lo))
                moment[k]=sign*(primitive(gx[k],hi)-primitive(gx[k],lo))
                state[k,-2]+=full[k]
                state[k,-1]+=moment[k]
            for l in range(n):
                c=targets[l]
                if c>=b:break
                if c<=a:
                    for k in range(6):
                        state[k,l]+=full[k]
                        state[k,l+n]+=moment[k]-c*full[k]
                else:
                    u=inverse(x,lo,hi,c)
                    for k in range(6):
                        s=sign*(primitive(g[k],hi)-primitive(g[k],u))
                        m=sign*(primitive(gx[k],hi)-primitive(gx[k],u))
                        state[k,l]+=s
                        state[k,l+n]+=m-c*s
    assert j==len(ix)
    return result-init

def raw_case(M,ix,path,j0,rad):
    weights=integrals(path,ix,j0,rad)
    return (M[:,:6].reshape((-1,2,6)) @ weights).reshape(len(M),-1)

EDGES=np.linspace(A,B,17)

N0=len(EDGES)-1

THIN=np.array([1.5,2.400390625,2.6279296875,3.5])

GRID=np.unique(np.r_[EDGES,THIN])

def setup():
    data=pd.read_csv('upstream/sample.csv')
    obs=pd.read_csv('upstream/transits.csv')
    assert np.array_equal(np.repeat(data.source_id.to_numpy(),data['size']),obs.source_id)
    start=np.r_[0,data['size'].cumsum().to_numpy()]
    times=obs.t.to_numpy()
    weeks,week_id=np.unique(times//7,return_inverse=True)
    return data,start,times,week_id

def build(rad,out,root='paths',series='series',extra=False,motion=False,reduced=False,dense=False):
    data,start,times,week_id=setup()
    phaethon=np.load('upstream/impulses.npy')
    nuis=19 if extra else 15
    if motion:
        with np.load('motion.npz') as m:
            labels_motion=m['labels']
            trend=m['trend']
    d=nuis+55*int(motion)+3*(week_id.max()+1)
    H=np.zeros((d,d))
    Ys=[]
    globals_=[]
    nloc=0
    cross=None
    n=len(rad)
    edge=rad if dense else EDGES
    kedge=np.searchsorted(rad,edge)
    assert np.array_equal(rad[kedge],edge)
    errors=[]
    for i,M,ix,path,j0 in cases(root=root,series=series):
        a,b=start[i:i+2]
        assert len(M)==2*(b-a)
        L=M[:,[0,1,2,3,4,5,6,7,25]]
        if data.q.iat[i]<1.3 or extra: L=np.column_stack([L,M[:,24]])
        if data.number_mp.iat[i]==3200:L=np.column_stack([L,phaethon])
        U,s,_=np.linalg.svd(L/np.linalg.norm(L,axis=0),full_matrices=False)
        U=U[:,s>1.e-9]
        nloc+=U.shape[1]
        weeks,idx=np.unique(week_id[a:b],return_inverse=True)
        base=d-3*(week_id.max()+1)
        labels=np.r_[np.arange(base),base+(weeks[:,None]*3+np.arange(3)).ravel()]
        D=np.zeros((len(M),len(labels)))
        D[:,:12]=M[:,8:20]
        D[:,12:15]=M[:,20:23]*np.repeat((times[a:b]-2670)/365.25,2)[:,None]
        if extra:D[:,15:19]=M[:,47:51]
        if motion:
            D[np.arange(len(M)),nuis+np.repeat(labels_motion[a:b],2)]=trend[a:b].ravel()
        for j in range(3): D[np.arange(len(M)),base+j+3*np.repeat(idx,2)]=M[:,20+j]
        D-=U@(U.T@D)
        shells=raw_case(M,ix,path,j0,rad)
        errors.append(np.linalg.norm(shells[:,-2]-M[:,24])/np.linalg.norm(M[:,24]))
        thin=shells[:,:0 if dense else n]
        if reduced:
            assert np.array_equal(rad,GRID)
            thin=thin[:,np.searchsorted(rad,THIN)]
        tails=shells[:,kedge+n]
        bins=-np.diff(tails)/np.diff(edge**3)
        # observer inside the inner boundary. Use public full uniform to
        # supply its response. The outer exterior has zero observer response.
        inside=M[:,27]-tails[:,0]
        outside=tails[:,-1]
        # original y and eleven Gaussian force templates, full r^3, new cases
        Y=np.column_stack([M[:,23],UNIT*np.column_stack([M[:,54:65],M[:,27],inside,outside,bins,thin])])
        Y-=U@(U.T@Y)
        if cross is None:cross=np.zeros((d,Y.shape[1]))
        cross[labels]+=D.T@Y
        H[np.ix_(labels,labels)]+=D.T@D
        globals_.append((labels,D))
        Ys.append(Y)
        if i%500==0: print('projected local',i,flush=True)
    assert len(Ys)==len(data)
    sc=np.sqrt(H.diagonal())
    sc[sc==0]=1.
    vals,P=eigh(H/np.outer(sc,sc))
    keep=vals>1.e-12
    W=P[:,keep]/sc[:,None]/np.sqrt(vals[keep])
    nm=keep.sum()
    dof=2*len(times)-nm-nloc
    for rep in range(2):
        coef=W@(W.T@cross)
        cross[:]=0.
        for y,(labels,D) in zip(Ys,globals_):
            y-=D@coef[labels]
            cross[labels]+=D.T@y
    del globals_
    R=np.vstack(Ys)
    del Ys
    print('local',nloc,'global',nm,'dof',dof,'worst solar error',max(errors))
    if not extra and not motion:
        orig=np.loadtxt('upstream/base_normal.csv',delimiter=',')
        select=np.r_[0,29:40,2]
        G=orig[np.ix_(select,select)]*np.outer(np.r_[1.,np.full(12,UNIT)],np.r_[1.,np.full(12,UNIT)])
        G1=R[:,:13].T@R[:,:13]
        print('normal discrepancies',np.max(np.abs((G1-G)/np.sqrt(np.outer(G.diagonal(),G.diagonal())))),G[0,0],G1[0,0])
        a=np.array([1.,-.5,-.5])@np.exp(-.5*((np.array([2.7,2.3,3.1])[:,None]-np.linspace(1.7,3.7,11))/.2)**2)
        for Q in G,G1:
            w=np.linalg.solve(Q[1:12,1:12],a)
            print('peak score and formal sigma', w@Q[1:12,0], np.sqrt(w@a)*1.1058132)
    Z=R[:,13:15]
    q,s,_=np.linalg.svd(Z,full_matrices=False)
    assert s.min()>1.e-7
    C=np.column_stack([R[:,0],R[:,15:]])
    C-=q@(q.T@C)
    np.savez(out,rad=THIN if reduced else rad,C=C,dof=dof-2,errors=errors,extsing=s)
    return C,dof-2

def nearest(X):
    # min ||Xb||, b in simplex. Whiten a Cholesky factor and solve
    # min_{a>=0} 1/2 a'Ga-1'a, then renormalize.
    L=np.linalg.cholesky(X.T@X)
    a,_=nnls(L.T,np.linalg.solve(L,np.ones(len(L))))
    b=a/a.sum()
    z=X@b
    w=z/(z@z)
    v=w@X
    assert v.min()>1.-1.e-7
    return w,b,v

@njit(cache=False)
def control_low(p,x,y):
    # Bernstein control values on the subinterval, valid in either direction.
    xval=poly(p,x)
    yval=poly(p,y)
    a=xval+((3*p[3]*x+2*p[2])*x+p[1])*(y-x)/3
    b=yval-((3*p[3]*y+2*p[2])*y+p[1])*(y-x)/3
    return min(0.,xval,yval,a,b)

@njit(cache=False,nogil=True)
def sweep(z,ix,j0,adj,targets,tot,neg):
    # Each input adj row is an observation's sensitivity to initial state.
    nw=adj.shape[1]
    g=np.empty((6,4))
    x=np.empty(4)
    t=np.empty(4)
    w=np.empty((nw,4))
    j=0
    prefix=np.zeros((nw,6))
    suffix=np.zeros_like(prefix)
    for k in range(len(adj)):suffix+=adj[k]
    for i in range(len(z)-1):
        while j<len(ix) and ix[j]<=i:
            prefix-=adj[j]
            suffix-=adj[j]
            j+=1
        D=prefix if i<j0 else suffix
        piece(z,i,x,g)
        assert abs(x[1])+abs(x[2])+abs(x[3])>0.
        for l in range(nw):
            for k in range(4):
                val=0.
                for m in range(6):
                    val+=D[l,m]*g[m,k]
                w[l,k]=val
        for h in range(turn(x,t)):
            l,r=t[h],t[h+1]
            a,b=poly(x,l),poly(x,r)
            if a>b:l,r,a,b=r,l,b,a
            cur=l
            k=np.searchsorted(targets,a)
            while True:
                end=(k==len(targets) or b<=targets[k])
                nxt=r if end else inverse(x,l,r,targets[k])
                sign=1. if nxt>=cur else -1.
                for d in range(nw):
                    s=sign*(primitive(w[d],nxt)-primitive(w[d],cur))
                    total_low=control_low(w[d],cur,nxt)*abs(nxt-cur)
                    tot[k,d]+=s
                    neg[k,d]+=min(s,total_low)
                if end:break
                k+=1
                cur=nxt

def envelope(us,edges,root='paths',series='series'):
    assert edges[0]==A and edges[-1]==B and np.all(np.diff(edges)>0.)
    targets=edges**3
    tot=np.zeros((len(edges)+1,len(us)))
    neg=np.zeros_like(tot)
    U=np.asarray(us).T.copy()
    k=0
    for i,M,ix,p,j0 in cases(root=root,series=series):
        mat=U[k:k+len(M)].reshape((-1,2,len(us)))
        adj=(mat.transpose(0,2,1)@M[:,:6].reshape((-1,2,6)))*UNIT
        sweep(p,ix,j0,adj,targets,tot,neg)
        k+=len(M)
        if i%500==0:print('envelope',i,flush=True)
    assert k==len(U)
    val=tot[:0:-1].cumsum(axis=0)[::-1]
    lo=val[1:]+neg[1:-1]
    hi=val[:-1]-neg[1:-1]
    return val,lo,hi

def motion(z,series='series'):
    sp=z.SPK.open('upstream/de440s.bsp')
    t=z.o.t.to_numpy()
    vel=(sp[0,3].compute_and_differentiate(z.JD,t)[1]+sp[3,399].compute_and_differentiate(z.JD,t)[1]).T/z.AU
    sp.close()
    # Approximate along-scan by the precise principal axis of transit covariance.
    covariance=z.o[['c0','c1','c1','c2']].to_numpy().reshape((-1,2,2))
    eigenvalues,Q=np.linalg.eigh(covariance)
    W=np.linalg.inv(np.linalg.cholesky(covariance+.25*np.eye(2)))
    along=Q[:,:,0]
    ra=z.o.ra.to_numpy()
    dec=z.o.dec.to_numpy()
    east=np.column_stack((-np.sin(ra),np.cos(ra),np.zeros_like(ra)))
    north=np.column_stack((-np.cos(ra)*np.sin(dec),-np.sin(ra)*np.sin(dec),np.cos(dec)))
    e=east*along[:,:1]+north*along[:,1:]
    speed=np.zeros(len(t))
    for f in sorted(Path(series).glob('*.npz')):
        with np.load(f) as a:states=a['state']
        for i,state in enumerate(states,int(f.stem)):
            a,b=z.starts[i:i+2]
            orbit=z.propagate(z.t0[i],state[:6].copy(),t[a:b],int(z.s.number_mp.iat[i]),7,*z.args,state[6],0.,0)
            U,p,R,lag,q,V=z.sky(orbit,z.earth[a:b],z.sun[a:b])
            rel=V-vel[a:b]
            rel-=V*z.dot(p,rel)/(z.C+z.dot(p,V))
            speed[a:b]=z.dot(rel/R,e[a:b]).ravel()*z.MAS/86400.
        if int(f.stem)%500==0:print('speed',f.stem,flush=True)
    return (W@along[:,:,None])[:,:,0]*speed[:,None]/1000.,speed

def groups(z,source):
    with ZipFile(source) as file:
        phot=pd.read_csv(file.open('analysis/validation/magnitudes.csv'))
    g=z.o[['source_id','transit_id']].merge(phot,on=['source_id','transit_id'],how='left',validate='one_to_one').g_mag.to_numpy()
    assert np.sum(np.isnan(g))==8887
    time=np.searchsorted(np.array([2015.05,2015.56,2016.06,2016.57,2017.07,2017.58,2018.08,2018.59,2019.09,2019.60]),2010.+z.o.t.to_numpy()/365.25,side='right')
    b=np.digitize(g,[17.,18.,19.])
    b[~np.isfinite(g)]=4
    labels=11*b+time
    print(np.bincount(labels).reshape(-1,11))
    return labels

def panels():
    x=np.linspace(1.5,3.5,2049)
    m=np.flatnonzero((x[:-1]<1.51)|(x[1:]>3.49)|((x[:-1]<2.66)&(x[1:]>2.36)))
    interior=x[m,None]+np.arange(16)[None,:]/16384.
    return np.unique(np.r_[x,interior.ravel()])

def diagnostics(w,err):
    data,start,times,weeks=setup()
    z=np.repeat(np.arange(len(data)),np.diff(start))
    h=(w*err).reshape(-1,2).sum(axis=1)
    l=np.add.reduceat(w**2,2*start[:-1])/(w@w)
    j=z*(np.max(weeks)+1)+weeks
    a,b,c=[np.linalg.norm(np.bincount(idx,weights=h)) for idx in (z,weeks,j)]
    probe=Path('motion.npz')
    offset=[]
    if probe.exists():
        with np.load(probe) as m:
            v=(w.reshape((-1,2))*m['trend']).sum(axis=1)
            offset=np.bincount(m['labels'],weights=v).tolist()
    return dict(object=float(a),week=float(b),intersection=float(c),two_way=float(np.sqrt(a*a+b*b-c*c)),neff=float(1/(l@l)),top_weight=float(l.max()),top_asteroid=int(data.number_mp.iat[l.argmax()]),motion=offset)

def report(name,root='paths',series='series',extra=False,motion=False):
    path=Path(name+'.npz')
    if not path.exists():
        build(GRID,path,root,series,extra,motion,True)
    with np.load(path) as f:
        C,dof=f['C'],int(f['dof'])
        err0=float(f['errors'].max())
        sv0=f['extsing'].tolist()
        np.testing.assert_equal(f['rad'],THIN)
    y=C[:,0]
    nu=dof-len(C[0])+1
    coef,res,srank,sing=np.linalg.lstsq(C[:,1:],y,rcond=None)
    assert srank==20
    e=y-C[:,1:]@coef
    s=np.linalg.norm(e)/np.sqrt(nu)
    gram=C.T@C
    print(name, 'designs',nu, 'condition',sing[0]/sing[-1], 's',s,flush=True)
    E=panels()
    Xs=[C[:,1:1+N0],C[:,1+N0:]]
    solutions=[nearest(X) for X in Xs]
    W=[sol[0] for sol in solutions]
    v,lower,upper=envelope(W,E,root,series)
    record=dict(name=name,nu=nu,solar_check=err0,exterior_singular=sv0,gram=gram.tolist(),diagnostics=[])
    for i,(X,sol) in enumerate(zip(Xs,solutions)):
        w,b,p=sol
        print('contact',b,'weight contacts',p,flush=True)
        print('bounds',lower[:,i].min(),v[:,i].min(),v[:,i].max(),upper[:,i].max(),'at',E[lower[:,i].argmin()])
        assert np.max(abs(C[:,1+N0:].T@w-v[np.searchsorted(E,THIN),i]))<2.e-7
        d=diagnostics(w,e)
        record['diagnostics'].append(d)
        print({k:y for k,y in d.items() if k!='motion'})
        if d['motion']:print('motion L1 per ms',np.linalg.norm(d['motion'],ord=1))
        sigma=s*np.linalg.norm(w)
        print('mass',w@y,'formal',sigma,'upper uncorrected',w@y+t.ppf(.95,nu)*sigma,'repaired',(w@y+t.ppf(.95,nu)*sigma)/lower[:,i].min(),flush=True)
    # Round individual radial strip integrals down to units 1e-10.
    # Row i includes full interval mass and a lower bound on any selected
    # subpart. Final row gives the whole mass with x>=3.5^3.
    total=np.vstack((v[:-1]-v[1:],v[-1:]))
    neg=np.vstack((lower-v[1:],np.zeros((1,2))))
    scaled=np.column_stack((np.rint((E-1.5)*16384),np.floor(1.e10*total),np.floor(1.e10*neg))).astype(np.int64)
    np.savetxt(name+'.csv',scaled,delimiter=',',fmt='%d',header='index,bins,atoms,bins_lower,atoms_lower',comments='')
    Path(name+'.json').write_text(json.dumps(record,indent=1)+'\n')
    return C,v,lower,upper

def dense_baselines():
    step=256
    edge=np.linspace(1.5,3.5,step+1)
    C,dof=build(edge,'dense.npz',dense=True)
    W=[]
    for n in (16,32,64,128,256):
        ix=np.arange(0,step,step//n)
        X=np.add.reduceat(C[:,1:]*np.diff(edge**3),ix,axis=1)/np.diff(edge[::step//n]**3)
        w,b,v=nearest(X)
        print(n,'length',np.linalg.norm(w),'active',np.sum(b>1.e-8),flush=True)
        W.append(w)
    E=panels()
    v,lo,hi=envelope(W,E)
    nrm=np.linalg.norm(W,axis=1)
    print('dense table',np.column_stack((nrm,lo.min(axis=0),v.min(axis=0),nrm/lo.min(axis=0))),flush=True)
    np.savez('dense_validation.npz',nrm=nrm,E=E,v=v,lo=lo,hi=hi)

NAMES=('main','timing','extra','combined','half')

def export(prefix):
    output=Path(prefix)
    output.mkdir(exist_ok=True,parents=True)
    record={}
    columns=[]
    labels=['index']
    for name in NAMES:
        a=json.loads(Path(name+'.json').read_text())
        c=np.loadtxt(name+'.csv',delimiter=',',skiprows=1,dtype=np.int64)
        if not columns:columns.append(c[:,0])
        assert np.array_equal(c[:,0],columns[0])
        columns.extend(c[:,1:].T)
        labels.extend([name+'_'+s for s in ('bins','atoms','bins_lower','atoms_lower')])
        record[name]=a
    np.savetxt(output/'strips.csv',np.column_stack(columns),fmt='%d',delimiter=',',header=','.join(labels),comments='')
    with np.load('dense_validation.npz') as d:
        samples=np.searchsorted(d['E'],np.linspace(1.5,3.5,17))
        dense=dict(radii=d['E'][samples].tolist(),norm=d['nrm'].tolist(),panels=d['v'][samples].T.tolist(),minimum=d['v'].min(axis=0).tolist(),lower=d['lo'].min(axis=0).tolist())
    unit=np.load('upstream/ephem.npz')['pm'][0]*149597870700.**3/86400.**2/6.67430e-11*1.e-9
    data=dict(source='Perivolaropoulos (2026), Zenodo 25684819 v4.0.0. New fits and derived responses using ESA Gaia DR4, DPAC, JPL DE440s and CODES. Attribution and terms in paper.',unit_kg=unit,knots=THIN.tolist(),dense=dense,models=record)
    (output/'gravity.json').write_text(json.dumps(data,indent=1,allow_nan=False)+'\n')


def main():
    if len(sys.argv)!=4 or sys.argv[1]!='--run-nominal-code':
        raise SystemExit(__doc__)
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    archive=Path(sys.argv[2]).resolve(strict=True)
    wd=Path(sys.argv[3]).resolve()
    wd.mkdir()
    os.chdir(wd)
    source(archive)
    z=upstream()
    fit(z,len(z.s),3)
    paths(z,workers=3)
    labels=groups(z,archive)
    trend,velocity=motion(z)
    np.savez('motion.npz',labels=labels,trend=trend,velocity=velocity)
    report('main')
    report('timing',motion=True)
    report('extra',extra=True)
    report('combined',extra=True,motion=True)
    dense_baselines()
    z.observer=z.emb(.25)
    fit(z,len(z.s),3,tag='refit',multiplier=.5)
    paths(z,'refit','fine',workers=3)
    report('half',root='fine',series='refit')
    export('derived')

if __name__=='__main__':
    main()
