# /// script
# requires-python = ">=3.12"
# dependencies = ["sympy==1.14.0"]
# ///
"""A different costing, only X or Y quarter-turns charged. Exact moments."""
from sympy import Matrix,Rational as Q,sqrt,zeros,eye,simplify

X=Matrix([[1,0,0],[0,0,-1],[0,1,0]])
Y=Matrix([[0,0,1],[0,1,0],[-1,0,0]])
def Z(c,s):
    return Matrix([[c,-s,0],[s,c,0],[0,0,1]])
Z90=Z(0,1)
generators=[R-R.T for R in (X,Y,Z90)]
def check(free_angle):
    # alternatives in the two-pulse branch, unconditional probabilities
    cases=[(Q(3,8),Z(Q(1,3),sgn*2*sqrt(2)/3)) for sgn in (-1,1)] if free_angle else [
            (Q(1,6),eye(3)), (Q(1,3),Z90), (Q(1,3),Z90.T)]
    p0=1-sum(p for p,r in cases)
    mu=zeros(9,1); cov=zeros(9)
    dm=[zeros(9,1) for _ in range(6)]
    dC=[zeros(9) for _ in range(6)]
    for i in range(4):
        for j in range(4):
            left=Z90**i
            right=Z90**j
            v=(left*right).reshape(9,1)
            mu+=p0*v/16
            cov+=p0*v*v.T/16
            for p,A in cases:
                M=left*X*A*X*right
                v=M.reshape(9,1)
                mu+=p*v/16
                cov+=p*v*v.T/16
                for g,G in enumerate(generators):
                    for s,D in enumerate([left*X*A*G*X*right,left*G*X*A*X*right]):
                        d=D.reshape(9,1)
                        dm[3*s+g]+=p*d/16
                        dC[3*s+g]+=p*(d*v.T+v*d.T)/16
    assert all(simplify(x).is_zero_matrix for x in [mu,cov-eye(9)/3,*dm,*dC])
    print('arbitrary virtual phases',free_angle,'worst physical count 2, average',2*(1-p0),
          'moments and derivatives verified')
for a in (False,True):check(a)
