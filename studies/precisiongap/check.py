# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.6.0"]
# ///
"""Combinatorial pentagon controls, both matrix certificates and contractions."""
import os
for key in ("VECLIB_MAXIMUM_THREADS","OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
from itertools import combinations,product
from math import sqrt
from fractions import Fraction
import numpy as np
from numpy.linalg import eigvalsh, norm
rng=np.random.default_rng(31371)
def adj(m):
    words=list(product(range(5),repeat=m))
    return np.array([[int(next(((x-y)%5 in (1,4) for x,y in zip(u,v) if x!=y),False))
                      for v in words] for u in words],dtype=int)
def graphs():
    A=adj(1)
    I=np.eye(5,dtype=int)
    J=np.ones((5,5),int)
    assert np.array_equal(A@A,J+I-A)
    # Products from all five complementary edges pairwise anticommute.
    pairs=[(j,(j+2)%5) for j in range(5)]
    for left,right in combinations(pairs,2):
        assert sum(A[a,b] for a in left for b in right)%2
    s=sqrt(5);t=(s-1)/2
    D=I+t*A
    Dbar=I+t*(J-I-A)
    for M in (D,Dbar):
        assert np.allclose(M@M,(2-t)*M+t*t*J)
    U=V=np.array([[1.]])
    for m in range(1,4):
        G=adj(m)
        n=5**m
        U=np.kron(U,D)
        V=np.kron(V,Dbar)
        assert eigvalsh(U).min()>-1e-10
        assert eigvalsh(s**m*V-np.ones((n,n))).min()>-1e-9
        assert not U[(G+np.eye(n))==0].any() and not V[G==1].any()
        assert np.allclose(U.sum(axis=1),s**m)
        # Every translate of {0,2}^m is commuting, with equal inclusion counts.
        words=list(product(range(5),repeat=m))
        counts=np.zeros(n,int)
        for z in words:
            st=[j for j,w in enumerate(words)
                if all((x-y)%5 in (0,2) for x,y in zip(w,z))]
            assert len(st)==2**m and not G[np.ix_(st,st)].any()
            counts[st]+=1
        assert np.all(counts==2**m)
        print("pentagon",m,"H",n,"NH",round(n*s**m,8),"MI",n*n/2**m)
    # Five independent qubits, check actual 32 x 32 Pauli signs and
    # build the 160 x 160 semidefinite primal and dual witnesses.
    P=np.zeros((5,32,32))
    for i in range(5):
        for c in range(32):
            P[i,c^(1<<i),c]=(-1)**sum(int(A[i,j])*(c>>j&1) for j in range(i))
    assert np.allclose(P.reshape(5,-1)@P.reshape(5,-1).T,32*I)
    for i,j in combinations(range(5),2):
        assert np.allclose(P[i]@P[j],(-1)**int(A[i,j])*P[j]@P[i])
    Y=P.reshape(160,32)
    L=np.block([[s*Dbar[i,j]*P[i]@P[j] for j in range(5)] for i in range(5)])
    S=np.block([[D[i,j]*P[i]@P[j] for j in range(5)] for i in range(5)])
    assert eigvalsh(L-Y@Y.T).min()>-1e-10 and eigvalsh(S).min()>-1e-10
    assert np.allclose(np.trace(Y.T@S@Y)/32,np.trace(L)/32)
    # Swapping support patterns violates block symmetry.
    bad=np.block([[s*D[i,j]*P[i]@P[j] for j in range(5)] for i in range(5)])
    assert norm(bad[:32,32:64]-bad[32:64,:32])>1
    assert Fraction(5,4)>Fraction(6,5)

def normal(n,d):
    t=rng.normal(size=(n,d,d))+1j*rng.normal(size=(n,d,d))
    return (t+t.conj().transpose(0,2,1))/(2*sqrt(d))

def contraction():
    # Build isometries satisfying the dual constraints from (w* v,w wedge v).
    count=0
    for d in range(2,7):
        for n in range(2,2*d+1):
            for _ in range(4):
                r=rng.dirichlet(np.ones(d)*.5)
                X=normal(n,d)
                X-=np.einsum('iaa,a->i',X,r)[:,None,None]*np.eye(d)
                q=np.linalg.qr(rng.normal(size=(2*d,n)))[0]
                w=(q[:d]+1j*q[d:]).T
                eye=np.eye(d)
                U=np.stack([np.array([z.conj()]+[z[a]*eye[b]-z[b]*eye[a]
                                 for a,b in combinations(range(d),2)]) for z in w])
                UA=U.transpose(1,0,2).reshape(U.shape[1],n*d)
                S=UA.conj().T@UA
                assert np.allclose(S+S.reshape(n,d,n,d).transpose(2,1,0,3).reshape(n*d,n*d),
                                   2*np.eye(n*d))
                A=np.sqrt(r)[None,:,None]*X
                V=UA@A.reshape(n*d,d)
                Q=norm(V)**2
                Z=A.reshape(n,-1)@A.reshape(n,-1).conj().T
                T=np.trace(Z).real
                R=np.einsum("iat,ikb->abtk",A.conj(),U)
                R+=R.swapaxes(0,1).copy()
                assert np.allclose(np.einsum('abbk,b->ka',R,np.sqrt(r)),V*np.sqrt(r))
                B=norm(R)**2/2
                assert abs(B-(2*T+np.trace(S@np.kron(Z.conj(),np.eye(d)))-Q))<1e-8
                assert B>=np.sum(r/(1+r)*np.sum(abs(V)**2,axis=0))-1e-8
                assert Q<=(1+r.min())/(1+2*r.min())*((d+2)*T+d*norm(Z.imag,ord='nuc'))+1e-8
                count+=1
    print("complex nonuniform contractions",count)

def randomcert():
    for d in (4,8,12,16,24):
        G=normal(d,d)
        G-=np.trace(G,axis1=1,axis2=2)[:,None,None]*np.eye(d)/d
        H=(G.reshape(d,-1)@G.reshape(d,-1).conj().T/d).real
        val,U=np.linalg.eigh(H)
        P=np.einsum('ij,jab->iab',(U/np.sqrt(val))@U.T,G)
        assert np.allclose(P.reshape(d,-1)@P.reshape(d,-1).conj().T,d*np.eye(d))
        X=P.reshape(d*d,d)
        M=X@X.conj().T
        B=M.reshape(d,d,d,d).transpose(2,1,0,3).reshape(M.shape)
        b=max(abs(eigvalsh(B)))
        L=M+B+b*np.eye(d*d)
        S=np.eye(d*d)+(M-B)/b
        assert eigvalsh(L-M).min()>-1e-8
        assert eigvalsh(S-M/b).min()>-1e-8
        assert abs(np.trace(L).real/d-d*(2+b))<1e-8
        assert d*d/b<=d*(2+b)
        print("Gaussian d",d,"partial transpose norm / sqrt(d)",round(b/sqrt(d),6))
    # Conditional variance exact sum over an orthonormal basis after
    # removing traces. Use a redundant projected complete basis.
    d=4
    X=normal(2,d)
    basis=[]
    for i in range(d):
        for j in range(i+1):
            e=np.zeros((d,d),complex)
            e[i,j]=1
            if i==j:basis.append(e)
            else:basis.extend([(e+e.T)/sqrt(2),1j*(e-e.T)/sqrt(2)])
    def stack(Y):
        D=(Y-np.eye(d)*np.trace(Y)/d)/sqrt(d)
        return np.vstack([D@A for A in X])
    C=[stack(Y) for Y in basis]
    R=sum(Q@Q.conj().T for Q in C)
    H=X.reshape(2,-1)@X.reshape(2,-1).conj().T/d
    M=X.reshape(2*d,d)
    assert np.allclose(R,np.kron(H,np.eye(d))-M@M.conj().T/d**2)
    T=sum(A@A for A in X)
    assert np.allclose(sum(Q.conj().T@Q for Q in C),(1-1/d**2)*T)
    C=np.array(C).reshape(d*d,-1)
    assert norm(C,2)**2<=norm(T,2)/d+1e-10
    print("conditional covariances verified")

if __name__=="__main__":
    graphs()
    contraction()
    randomcert()
