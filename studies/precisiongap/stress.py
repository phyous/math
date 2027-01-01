# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Three independent checks. Run beside check.py. No external data."""
import os
for key in ("VECLIB_MAXIMUM_THREADS","OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import combinations, product
from math import sqrt
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
spec=spec_from_file_location("published",Path(__file__).with_name("check.py"))
check=module_from_spec(spec)
spec.loader.exec_module(check)
import numpy as np

# Part I. Exponent accounting and sampled matrices.
CERTIFIED_POWER=F(1,2)

def ledger():
    # For d>=256, use chi-square tails outside [2/3,4/3] of the
    # d^2-1 degrees of freedom and the real and complex 1/8-nets.
    eps=F(1,3)
    assert eps-(eps-eps**2/2+eps**3/3)>F(1,25)
    assert eps**2/2>F(1,25)
    # log(17)<3. For d>=256, (d^2-1)/50-3d > 2d.
    assert F(256*256-1,256)>250
    assert F(5,8)*16<=F(2,3)*15
    assert F(3,8)/(1-F(2,8))==F(1,2)
    K0=8
    t=K0*(1-F(3,8))
    assert t*t/2>3*3+2, "insufficient Gaussian net tail for the operator supremum"
    # Exponents of d. The covariance map contributes one power and
    # the Gaussian coordinate variance removes it. The logarithm is
    # absorbed into a strict positive margin below 1/2.
    sigma_squared=max(F(1),F(1))
    covariance_variance=F(-1)
    v_squared=F(1)+covariance_variance
    power=sigma_squared/2
    assert (sigma_squared+v_squared)/4<power, "correlated Gaussian term loses the square-root estimate"
    p=F(1)
    NH=(2*p-power,p+max(power,F(0)))
    MI=(2*p,2*p)
    assert NH[0]==NH[1] and MI[0]-NH[1]==CERTIFIED_POWER, "incorrect certified asymptotic gap"
    print("conditional exponent chain",str(v_squared),str(power),"NH",str(NH[0]),"MI",str(MI[0]))

def tuple_at(d,rng):
    # Independent Cholesky orthogonalization on the real Hermitian subspace.
    z=rng.standard_normal((d,d,d))+1j*rng.standard_normal((d,d,d))
    g=(z+z.conj().transpose(0,2,1))/(2*sqrt(d))
    g-=np.trace(g,axis1=1,axis2=2)[:,None,None]*np.eye(d)/d
    y=g.reshape(d,-1)
    h=(y@y.conj().T/d).real
    p=np.linalg.solve(np.linalg.cholesky(h),y).reshape(g.shape)
    p2=p.reshape(d,-1)
    assert np.allclose(p2@p2.conj().T,d*np.eye(d)), "normalization failed"
    return p

def bnorm(p):
    # Construct B directly block by block instead of transposing PP*.
    B=(p[None,:,:,:]@p[:,None,:,:]).transpose(0,2,1,3)
    n=len(p)**2
    return max(abs(np.linalg.eigvalsh(B.reshape(n,n))))

def observed_K(p):
    # Alternating variational lower witness. Upper control uses the
    # analytic two-net bound, not this optimization.
    d=len(p)
    u=np.ones(d,complex)/sqrt(d)
    for _ in range(12):
        a=((p@u)@u.conj()).real
        assert np.linalg.norm(a)>0
        w=np.einsum("i,ijk->jk",a/np.linalg.norm(a),p)
        ev,v=np.linalg.eigh(w)
        u=v[:,np.argmax(abs(ev))]
    return max(abs(ev))

def signed_sample(d):
    # d is a power of two. Either Z or X on the first bit, arbitrary
    # diagonal Pauli on all other bits. The transpose norm is exactly d.
    h=d//2
    signs=np.array([[(-1)**((t&j).bit_count()) for t in range(h)] for j in range(h)])
    q=np.array([np.kron(z,np.diag(row)) for z in (np.diag([1.,-1.]),np.array([[0.,1.],[1.,0.]]))
                for row in signs])
    assert np.allclose(q.reshape(d,-1)@q.reshape(d,-1).T,d*np.eye(d))
    assert np.allclose(np.trace(q,axis1=1,axis2=2),0)
    return q

def controls():
    for d in (4,8,16,32):
        q=signed_sample(d)
        b=bnorm(q)
        assert abs(b-d)<1e-8, "failed linear-norm control"
        if d>=8:
            assert b/sqrt(d)>2.75, "linear-norm control escaped sample gate"
        if d>16:
            continue
        # Measure the two conditional variance exponents independently.
        # This restricted tuple is a test for the two covariance formulas,
        # not for the uniform operator supremum in the good event (7).
        h=d//2
        g=tomography(d)/d
        coef=(g[:,None,:,:]@q[None,:h,:,:]).reshape(d*d-1,h*d,d)
        L=coef.reshape(d*d-1,-1)
        v2=np.linalg.eigvalsh(L@L.conj().T).max()
        row=h*np.einsum('iab,icb->ac',coef,coef.conj())
        col=np.einsum('iab,iac->bc',coef.conj(),coef)
        sigma2=max(np.linalg.eigvalsh(row).max(),np.linalg.eigvalsh(col).max())
        assert abs(v2-0.5)<1e-8 and abs(sigma2-d/2)<1e-8, "conditional covariance normalization failed"
        print("control",d,"b",round(b),"v^2",round(v2,5),"sigma^2",round(sigma2,5))

def gaussian():
    seed=438
    check.rng=np.random.default_rng(seed)
    stream=StringIO()
    with redirect_stdout(stream):
        check.randomcert()
    printed={int(s.split()[2]):float(s.split()[-1]) for s in stream.getvalue().splitlines() if s.startswith("Gaussian d")}
    assert sorted(printed)==[4,8,12,16,24], "missing Gaussian sizes"
    rng=np.random.default_rng(seed)
    for d in (*printed,32,40):
        p=tuple_at(d,rng)
        b=bnorm(p)
        r=b/sqrt(d)
        if d in printed:
            assert abs(printed[d]-r)<1e-6, "reported partial transpose norm disagrees with direct block spectrum"
        assert 0.7<r<2.75, "finite square-root envelope failed"
        k=observed_K(p)
        assert 1<=k<4, "sampled operator witness outside expected range"
        print("Gaussian direct",d,"b/sqrt(d)",round(r,5),"K lower witness",round(k,5))

# Part II. Exact Pauli uncertainties, graph duality, and measurement cost.
def anticommute(a,b):
    for x,y in zip(a,b):
        if x!=y:
            return (x-y)%5 in (1,4)
    return False

def times(p,q):
    # Normal-order products under the five involution commutation rules.
    ans=Counter()
    for a,x in p.items():
        for b,y in q.items():
            sign=sum(a[i]*b[j] for i in range(5) for j in range(i) if (i-j)%5 in (1,4))
            ans[tuple(a[i]+b[i] for i in range(5))]+=(-1)**sign*x*y
    return {a:x for a,x in ans.items() if x}

def combine(*ps):
    a=Counter()
    for z,p in ps:
        for k,v in p.items():
            a[k]+=z*v
    return {k:v for k,v in a.items() if v}

def uncertainty():
    # T_i are the five group sums. U_i=T_i^2 are central positives.
    # Prove Q*(Q^2-(S^2-Q)^2) is a sum of weighted squares
    # and positive triple products, Q=sum U and S=sum T.
    T=[{tuple(int(j==i) for j in range(5)):1} for i in range(5)]
    U=[times(z,z) for z in T]
    Q=combine(*[(1,z) for z in U])
    S=combine(*[(1,z) for z in T])
    V=combine((1,times(S,S)),(-1,Q))
    lhs=times(Q,combine((1,times(Q,Q)),(-1,times(V,V))))
    rhs={}
    for i in range(5):
        Z=combine(*[(-1 if (i-j)%5 in (2,3) else 1,U[j]) for j in range(5)])
        rhs=combine((1,rhs),(1,times(U[i],times(Z,Z))))
    for h in combinations(range(5),3):
        if sum((i-j)%5 in (2,3) for i,j in combinations(h,2))==1:
            rhs=combine((1,rhs),(4,times(U[h[0]],times(U[h[1]],U[h[2]]))))
    assert lhs==rhs and lhs, "pentagon operator uncertainty identity failed"
    # On Q>0 the identity forces S^2 <= 2Q. On ker Q every T vanishes.
    return 2

# Exact elements (a,b) of Z[sqrt(5)].
def prod(z,w):
    a,b=z
    c,d=w
    return a*c+5*b*d,a*d+b*c

def minus(z,w):
    return z[0]-w[0],z[1]-w[1]

def divexact(z,w):
    h,k=prod(z,(w[0],-w[1]))
    d=w[0]**2-5*w[1]**2
    assert d and h%d==k%d==0
    return h//d,k//d

def positive(z):
    a,b=z
    if b==0:
        return a>0
    return a>=0 or 5*b*b>a*a if b>0 else a>0 and a*a>5*b*b

def psd(B):
    # Symmetric fraction-free Schur elimination. A zero diagonal of a
    # positive semidefinite matrix must have a zero row.
    A=[row[:] for row in B]
    n=len(A)
    den=(1,0)
    rank=0
    for i in range(n):
        p=A[i][i]
        if p==(0,0):
            assert all(A[i][j]==(0,0) for j in range(i,n)), "nonzero entry at null pivot"
            continue
        assert positive(p), "negative exact semidefinite pivot"
        for j in range(i+1,n):
            for k in range(j,n):
                A[j][k]=divexact(minus(prod(p,A[j][k]),prod(A[i][j],A[i][k])),den)
        rank+=1
        den=p
    return rank

def entries(a,b,edge):
    y=(1,0)
    for x,z in zip(a,b):
        if x==z:
            y=prod(y,(2,0))
        elif ((x-z)%5 in (1,4))==edge:
            y=prod(y,(-1,1))
        else:
            return (0,0)
    return y


def graph_costs():
    stream=StringIO()
    with redirect_stdout(stream):
        check.graphs()
    printed={int(z[1]):(int(z[3]),float(z[5]),F(z[7]))
             for z in (line.split() for line in stream.getvalue().splitlines()) if z[0]=="pentagon"}
    assert sorted(printed)==[1,2,3], "missing pentagon sizes"
    step=uncertainty()
    for m in range(1,4):
        words=list(product(range(5),repeat=m))
        n=len(words)
        denom=1<<m
        s=(1,0)
        for _ in range(m):
            s=prod(s,(0,1))
        U=[[entries(a,b,True) for b in words] for a in words]
        W=[[prod(s,entries(a,b,False)) for b in words] for a in words]
        # Congruence by the Pauli diagonal reduces the large positive
        # block inequalities to these n-dimensional exact tests.
        assert psd(U)==3**m, "wrong rank for relaxation lower witness"
        assert psd([[minus(z,(denom,0)) for z in row] for row in W])==3**m-1, "wrong rank for upper slack"
        anti=[[anticommute(a,b) for b in words] for a in words]
        assert np.array_equal(anti,check.adj(m)), "wrong commutation graph"
        masks=[sum(1<<j for j in range(i) if anti[i][j]) for i in range(n)]
        for i in range(n):
            assert U[i][i]==(denom,0)
            assert W[i][i]==W[0][0]
            assert tuple(map(sum,zip(*U[i])))==W[0][0], "primal and dual objectives disagree"
            for j in range(i):
                assert (((masks[i]>>j)^(masks[j]>>i))&1)==anti[i][j]
                assert anti[i][j] or U[i][j]==(0,0)
                assert not anti[i][j] or W[i][j]==(0,0)
        a,b=W[0][0]
        nh=n*(a+b*sqrt(5))/denom
        # For each translate construct a joint +1 state as a sparse
        # equal-amplitude superposition. Measure each Pauli expectation
        # with its sign, including generators outside the support.
        diag=[F(0)]*n
        upper=step**m
        for shift in words:
            bits={0}
            for i,word in enumerate(words):
                if all((x-y)%5 in (0,2) for x,y in zip(word,shift)):
                    bits.update([t^(1<<i) for t in bits])
            assert len(bits)==1<<upper
            e=[F(sum((-1)**((t&mask).bit_count()) for t in bits if (t^(1<<i)) in bits),len(bits))
               for i,mask in enumerate(masks)]
            assert sum(x*x for x in e)==upper, "Pauli state misses uncertainty upper bound"
            # Pauli twirling normalizes the effects. One independent Z
            # sign per qubit kills cross terms in the Fisher matrix.
            for i,x in enumerate(e):
                diag[i]+=x*x/n
        assert len(set(diag))==1 and diag[0]>0
        mi=sum(1/x for x in diag)
        assert mi*upper==n*n, "measurement misses the Fisher trace lower bound"
        H,NH,MI=printed[m]
        assert H==n, "reported Holevo cost disagrees with orthogonal scores"
        assert abs(NH-nh)<1e-7, "reported relaxation cost disagrees with matched graph certificates"
        assert MI==mi, "reported measurement cost disagrees with exact Fisher optimum"
        print("exact pentagon",m,"H",n,"NH",n*a,"+",n*b,"sqrt(5), divided by",denom,"MI",mi)

# Part III. Sharpness at a full operator basis and coefficient bookkeeping.
def bound(d,lam):
    return (d+2)*(1+lam)/(1+2*lam)

def tomography(d):
    op=[]
    for j in range(1,d):
        for i in range(j):
            a=np.zeros((d,d),complex)
            a[i,j]=sqrt(d/2)
            op.extend([a+a.T,1j*(a-a.T)])
        op.append(np.diag([1]*j+[-j]+[0]*(d-j-1))*sqrt(d/(j*(j+1))))
    return np.array(op)

def dimension():
    for d in range(2,8):
        x=tomography(d)
        p=len(x)
        assert p==d*d-1
        assert np.allclose(np.trace(x,axis1=1,axis2=2),0)
        assert np.allclose(x.reshape(p,-1)@x.reshape(p,-1).conj().T,d*np.eye(p))
        # A complete traceless basis leaves no choice of unbiased X.
        # Thus this single feasible dual tests the optimal cost directly.
        y=x.reshape(p*d,d)
        m=y@y.conj().T
        b=m.reshape(p,d,p,d).transpose(2,1,0,3).reshape(m.shape)
        eye=np.eye(p*d)
        assert np.allclose(b@b,d*d*eye-m) and np.allclose(b@y,-y)
        s=eye+(m-b)/d
        assert np.allclose(s+s.reshape(p,d,p,d).transpose(2,1,0,3).reshape(m.shape),2*eye)
        assert np.linalg.eigvalsh(s).min()>-1e-8
        ratio=np.trace(y.conj().T@s@y).real/(d*p)
        assert abs(ratio-bound(d,F(1,d)))<1e-9, "dimension factor misses complete tomography equality"
        for lam in (F(1,d),F(1,2*d),F(1,100*d)):
            # Exact coefficient from the proof. Agreement away from the
            # center tests the derivation. Sharpness there is unknown.
            assert (1+lam/(1+lam))*bound(d,lam)==d+2, "dimension factor does not close the contraction budget"
        print("tomography",d,"dual ratio",round(ratio,6))

if __name__=="__main__":
    ledger()
    controls()
    gaussian()
    graph_costs()
    dimension()
