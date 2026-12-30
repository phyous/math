"""Independent exact residual and finite-spin radial connection tests.

Requires Python, sympy and mpmath. No flux-coefficient input.
"""
from math import factorial
import sympy as S
import mpmath as mp

def check_recursions():
    t, M, a, m, w, nu = S.symbols('t M a m w nu')
    h2 = M**2-a**2
    D = t*t-h2
    lamb2, lamb3, lamb4 = S.symbols('lamb2 lamb3 lamb4')
    c, b = 6-4*M*w, m*a-2*M*M*w   # m in test = i times the physical m
    def coeff(expr, d):
        return S.expand(expr).coeff(w, d)
    for ell in range(2,5):
        N=2*ell+1
        # Use w=i omega. First-order separation constant is then positive
        # 2 i m a (1+4/l(l+1)), with i m represented by m here.
        lam = ell*(ell+1)-2 + 2*m*a*(1+S.Rational(4,ell*(ell+1)))*w + lamb2*a**2*w**2 + lamb3*a**3*w**3 + lamb4*a**4*w**4
        P,Q,Nuseries = S.Integer(1),S.Integer(0),S.Integer(ell)
        def residual(P,Q,nn):
            V=(nn-2+2*M*w)*(nn+3-2*M*w)
            f=V+4-lam-10*M*w-10*w*t
            l1=D*P.diff(t,2)+(c*t+2*b)*P.diff(t)+2*V*(t*Q+D*Q.diff(t))
            l2=2*P.diff(t)+D*Q.diff(t,2)+((4-c)*t-2*b)*Q.diff(t)-(c-2)*Q
            t1=D*P.diff(t)+D*V*Q
            t2=P+D*Q.diff(t)-((c-2)*t+2*b)*Q
            return (l1-2*w*t1+f*P,l2-2*w*t2+f*Q)
        for j in range(1,5):
            u,v=[coeff(r,j) for r in residual(P,Q,Nuseries)]
            for d in range(j,0,-1):
                mat=S.Matrix([[d*(d+5),2*d*(ell-2)*(ell+3)],[2*d,d*(d-5)]])
                assert mat.det()==d*d*(d*d-N*N)
                p,q=map(S.expand,-mat.inv()*S.Matrix([u.coeff(t,d),v.coeff(t,d-1)]))
                P+=p*w**j*t**d
                Q+=q*w**j*t**(d-1)
                u=S.expand(u+2*m*a*d*p*t**(d-1))
                if d>=2:
                    u=S.expand(u-h2*(d*(d-1)*p+2*(ell-2)*(ell+3)*(d-1)*q)*t**(d-2))
                    v=S.expand(v-2*m*a*(d-1)*q*t**(d-2))
                if d>=3:
                    v=S.expand(v-h2*(d-1)*(d-2)*q*t**(d-3))
            Nuseries-=u.coeff(t,0)*w**j/N
            for series,loss in [(P,0),(Q,1),(Nuseries,0)]:
                for term in S.Add.make_args(coeff(series,j)):
                    if term==0: continue
                    powers=term.as_powers_dict()
                    assert all(powers.get(x,0)>=0 for x in (M,a,t))
                    assert sum(powers.get(x,0) for x in (M,a,t))==j-loss
            assert coeff(Nuseries,1)==0
            if ell==2:
                assert coeff(P,1)==5*t/3 and coeff(Q,1)==S.Rational(1,3)
        if ell == 2:
            sol = S.expand(coeff(Nuseries,2).subs(lamb2,-10*(9+m*m)/189))
            assert sol == S.Rational(214,105)*M**2
        for r in residual(P,Q,Nuseries):
            for j in range(5):
                assert coeff(r,j)==0, (ell,j,coeff(r,j))
        print('exact regular-horizon ODE residual, degrees, nu1 pass, ell =',ell)

def check_far():
    # Check Kummer source recurrence exactly through degree 100.
    for n in range(101):
        c=lambda k:S.Rational(5,(k+5)*factorial(k))
        d=lambda k:c(k)*S.Rational(k,9*(k+6))
        rhs=4*(n+1)*c(n+1)-10*c(n)/3
        lhs=n*(n+5)*d(n)-((n+4)*d(n-1) if n else 0)
        assert rhs==lhs
    assert (S.gamma(6)/S.gamma(1)-S.gamma(7)/S.gamma(2))/9/(S.gamma(6)/S.gamma(1))==-S.Rational(5,9)
    print('exact first-order far Kummer recurrence and incoming coefficient pass')

def paired_check(ell,m,q,omega,delta,r,K=45):
    a=mp.mpf(q)
    h=mp.sqrt(1-a*a)
    w=1j*mp.mpf(omega)
    nu=ell+delta/2
    A=2-nu-2*w
    B=3+nu-2*w
    b=1j*m*a-2*w
    C=3-2*w+b/h
    d=B-A
    u=C-A
    z=1+b/h
    X=(r-1-h)/(2*h)
    x=1/X
    # Relative to (t-h)^(-A).
    direct=mp.hyp2f1(A,B,C,-X)*mp.gamma(B)*mp.gamma(u)*X**A/(mp.gamma(C)*mp.gamma(d))
    N=2*ell+1
    ans=mp.mpc(0)
    for k in range(K):
        if k<N:
            ans+=(-x)**k*mp.rf(A,k)*mp.rf(1-u,k)/(mp.factorial(k)*mp.rf(1-d,k))
        else:
            s=k-N
            F1=mp.rf(u-k,k)/(mp.factorial(k)*mp.gamma(1+s-delta))
            F2=x**delta*mp.gamma(B+s)/(mp.gamma(A+k)*mp.factorial(s)*mp.gamma(1+k+delta))
            F2*=mp.rf(z+delta/2,ell)*mp.rf(z-delta/2-k+ell,k-ell)*mp.gamma(z+delta/2)/mp.gamma(z-delta/2)
            ans+=(-1)**(k+s)*mp.pi*x**k*mp.rf(A,k)/(mp.sinpi(delta)*mp.gamma(d))*(F1-F2)
    return abs(ans-direct)/abs(direct)


def check_integral(q,m):
    # Independent quadrature of the horizon solution (2), using
    # y=(r-r+)/(r-r-). Reconstruct the finite part of the incomplete beta
    # function by subtracting only its local endpoint powers and logarithm.
    a=mp.mpf(q)
    h=mp.sqrt(1-a*a)
    eta=1j*m*a/h
    W=mp.mpf('0.001')
    Y=1-W
    r=1+h*(1+Y)/W
    D=(r-1)**2-h*h
    ii=mp.quad(lambda y:y**(2+eta)/(1-y)**6,[0,mp.mpf('.5'),mp.mpf('.9'),mp.mpf('.99'),Y])
    horizon=10j*D**(-3)*Y**(-eta)*(2*h)**5*ii
    seed=5j/(h*(3+eta))*mp.hyp2f1(1,6,4+eta,-Y/W)
    error=abs(seed-horizon)/abs(seed)
    cj=lambda j:(-1)**j*mp.binomial(2+eta,j)
    finite=ii+cj(5)*mp.log(W)+sum(cj(j)*W**(j-5)/(j-5) for j in range(32) if j!=5)
    analytic=cj(5)*(mp.digamma(6)-mp.digamma(1+eta)+sum(1/(eta-j) for j in range(3)))
    error_finite=abs(finite-analytic)/abs(analytic)
    # The psi coefficient in H1' must be integrated once, giving -1/5.
    u_coeff=2j*(2*h)**5*cj(5)
    expected=(mp.mpf(8)/15)*m*a*(m*m*a*a+h*h)*(m*m*a*a+4*h*h)
    print(f'horizon quadrature q={q} m={m}, relative derivative and finite-part errors',mp.nstr(error,4),mp.nstr(error_finite,4))
    assert error<mp.mpf('1e-60')
    assert error_finite<mp.mpf('1e-55')
    assert abs(u_coeff-expected)<mp.mpf('1e-75')

if __name__=='__main__':
    check_recursions()
    check_far()
    mp.mp.dps=95
    for q,m in [('0.6',2),('-0.8',1),('0.98',2)]:
        check_integral(q,m)
    for ell,m,q in [(2,2,'0.6'),(2,1,'-0.8'),(3,3,'0.98'),(4,2,'0.999999')]:
        for delta in [mp.mpf('0.002'),mp.mpf('-1e-26')]:
            rel=paired_check(ell,m,q,'0.013',delta,60)
            print(f'ell={ell} m={m} q={q} delta={mp.nstr(delta,4)}', 'relative paired-vs-hyp2f1 error',mp.nstr(rel,4))
            assert rel<mp.mpf('1e-48')
