# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0"]
# ///
"""Independent exact audit of bias from the previous pulse.
Run with python3 and NumPy. The supplied JSON suffices. No solver or study
files are used, and every signed label and every word is tested directly.
All SOS, dual, and probability sums are unbounded Python integers.
"""
from fractions import Fraction
from itertools import permutations,product
from pathlib import Path
from collections import defaultdict
import json
import numpy as np
if not __debug__:raise RuntimeError("enable assertions")
eye=np.eye(3,dtype=np.int64)
E=np.array([[[0,0,0],[0,0,-1],[0,1,0]],
            [[0,0,1],[0,0,0],[-1,0,0]],
            [[0,-1,0],[1,0,0],[0,0,0]]],dtype=np.int64)
def rotations():
    # Images of two orthogonal unit axes determine the right-handed frame.
    out=[]
    for a,b in product(range(6),repeat=2):
        if a//2==b//2:continue
        i,j=a//2,b//2;k=3-i-j
        z=2*k+((a%2)^(b%2)^int((i-j)%3==1))
        out.append([a,a^1,b,b^1,z,z^1])
    return np.array(out,dtype=int)
CUBE=rotations();assert CUBE.shape==(24,6) and len(np.unique(CUBE,axis=0))==24
def gates(den):
    # Rodrigues formula with the denominator removed
    c,s=(0,1) if den==1 else (-3,4)
    return np.array([den*eye+t*s*E[j]+(den-c)*(E[j]@E[j]) for j in range(3) for t in [1,-1]])
def parse(y):
    ans=defaultdict(list)
    for key,v in y.items():
        fields=key.split(',')
        if fields[0]=='nom':key=(-1,-1)
        else:
            word=fields[1]
            key=(int(fields[0]),sum(int(x)*6**i for i,x in enumerate(reversed(word))))
        k,z=divmod(int(fields[-1]),81)
        i,j=divmod(z,9)
        ans[key].append((k,i,j,int(v)))
    return ans
def check(data,den,N,h,first=None):
    A=gates(den);short=first is not None
    y=parse(data['shorter' if short else 'y'])
    S=24*den**(2*N)
    if not short:
        e,d=int(data['e']),int(data['d'])
        assert d>0 and e>0
        x={word:int(v) for word,v in data['x'].items()}
        assert all(0<len(word)<=N and all(i in '012345' for i in word) and v>0 for word,v in x.items())
        assert sum(x.values())==d
        obj=Fraction(sum(len(word)*v for word,v in x.items()),d)
        assert obj==Fraction(data['opt'])
        assert Fraction(sum(v for _,i,j,v in y[(-1,-1)] if i==j),3*e)==obj
        count=0;tot=0
        cov=np.zeros((9,9),object)
        grad=defaultdict(lambda:np.zeros((3,9,9),object))
    lo=None;seen=0;classes=0;active=0
    for n in range(N+1):
        W=np.array(list(product(range(6),repeat=n)),dtype=int)
        a=len(W);seen+=a
        raw=CUBE[:,W].reshape(24,a,n)
        # integer indices into the lexicographic list of physical words
        idx=raw@(6**np.arange(n-1,-1,-1,dtype=np.int64))
        canon=idx.min(axis=0)
        classes+=np.sum(canon==np.arange(a))
        if not short:
            probs=np.zeros(a,dtype=object)
            for word,v in x.items():
                if len(word)!=n:continue
                i=int(word,6) if word else 0
                assert i==canon[i]
                for j in idx[:,i]:probs[j]+=v
            active+=np.count_nonzero(probs)
            tot+=sum(probs);count+=n*sum(probs)
        # Products and derivatives individually have entries bounded by den**n.
        assert N<=6 and den<=5 and 2*den**(2*N)<2**31
        pre=[np.broadcast_to(eye,(a,3,3))]
        for j in range(n):pre.append(A[W[:,j]]@pre[-1])
        R=pre[-1].reshape(a,9)
        scale=den**(2*(N-n))
        charge=np.zeros(a,dtype=object)
        if not short:
            for _,i,j,v in y[(-1,-1)]:
                charge+=(R[:,i]*R[:,j]).astype(object)*v
            supp=np.flatnonzero(probs)
            weighted=R[supp].astype(object)*probs[supp,None]
            cov+=(weighted.T@R[supp].astype(object))*scale
        right=np.broadcast_to(eye,(a,3,3))
        for k in reversed(range(n)):
            ctx=W[:,k] if (k==0 or h==0) else W[:,k-1]*6+W[:,k]
            for u in np.unique(ctx):
                coeff=y[(k,int(u))]
                sel=np.flatnonzero(ctx==u)
                if not coeff and (short or not np.any(probs[sel])):continue
                deriv=(right[sel,None]@E@pre[k+1][sel,None]).reshape(-1,3,9)
                mat=R[sel]
                if coeff:
                    vloc=np.zeros(len(sel),dtype=object)
                    for t,i,j,v in coeff:
                        val=deriv[:,t,i]*mat[:,j]+deriv[:,t,j]*mat[:,i]
                        vloc+=val.astype(object)*v
                    charge[sel]+=vloc
                if not short:
                    good=np.flatnonzero(probs[sel])
                    if len(good):
                        U=mat[good].astype(object)*probs[sel[good],None]
                        T=deriv[good].transpose(1,2,0).astype(object)@U
                        grad[k,int(u)]+=(T+T.transpose(0,2,1))*scale
            right=right@A[W[:,k]]
        orbit_sum=charge[idx].sum(axis=0)*scale
        if not short:
            delta=np.array([e*S*n],dtype=object)[0]-orbit_sum
            assert min(delta)>=0 and all(delta[i]==0 for i in supp)
        elif n>=first:
            assert min(orbit_sum)>0
            lo=min(orbit_sum) if lo is None else min(lo,min(orbit_sum))
        else: assert all(orbit_sum==0)
    if short:
        print('strict separation',den,'cap',N,'words',seen,'orbits',classes,'minimum',lo,flush=True)
    else:
        assert tot==24*d and count*obj.denominator==tot*obj.numerator
        assert (3*cov==np.eye(9,dtype=object)*(d*S)).all()
        assert not any(T.any() for T in grad.values())
        print('mean at cap',N,'words',seen,'orbits',classes,'active',active,
              'directions checked',3*len(grad),'mean',float(obj),flush=True)
def fixed_C():
    A=gates(1)
    U=np.zeros((9,9),np.int64)
    for (i,j),p in [((0,1),1),((0,0),3),((0,2),8)]:
        for g in CUBE:
            r=(A[g[j]]@A[g[i]]).ravel()
            U+=p*np.outer(r,r)
    assert (3*U==12*24*np.eye(9,dtype=np.int64)).all()
if __name__=='__main__':
    z=json.loads(Path(__file__).with_suffix('.json').read_text())
    fixed_C()
    check(z['C'],1,3,0,2)
    check(z['V'],5,5,1,3)
    check(z['C'],1,5,1)
    check(z['V'],5,6,1)
    print('PASS')
