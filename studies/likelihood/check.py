"""Finite tests and negative controls for the Gaussian likelihood proof."""
from fractions import Fraction as F
from math import exp, log, log1p, sqrt, pi, fsum
from random import Random

def step(p, a, b):
    # (d/dt + a t + b)p, with coefficients ascending
    out = [F(0)] * (len(p) + 1)
    for j, c in enumerate(p):
        if j:
            out[j-1] += j*c
        out[j] += b*c
        out[j+1] += a*c
    while out and not out[-1]:
        out.pop()
    return out

def annihilator():
    # Exact signed kernels exp(a*t^2+b*t), including repetitions,
    # collision scales and coefficients much larger than the function.
    for sep in [F(0), F(1,10**7), F(1,20)]:
        ab = [(-F(1,2)+i*sep, sep*(i-2)) for i in range(6)]
        p = [[F((-1)**i*10**18)] for i in range(6)]
        for j,(a,b) in enumerate(ab):
            for _ in range(2**j):
                p = [step(q,2*(aa-a),bb-b) for q,(aa,bb) in zip(p,ab)]
            assert all(not q for q in p[:j+1])
        assert not any(p)
    # Tempting incorrect first-order product.
    q=step([F(1)], F(1,3), F(-5,7))
    assert step(q,F(0),F(0))==[F(1,3)]
    print("exact annihilators, including repeated positions, passed")

def A_log(m,d):
    return (1+d)*m*m/(2*d) - log(2/(1+d)) -.5*log(d)
def r_log(x,m,d):
    v=2/(1+d)
    return -.5*log(v) + .5*x*x - .5*(x-m)**2/v
def corr(m,j,d):
    a,b=A_log(m,d),A_log(j,d)
    u=(1+d)**2*(m-j)**2/(8*d)
    return (exp(-u)-exp(-.5*(a+b)))/sqrt((1-exp(-a))*(1-exp(-b)))
def numerical(m,j,d):
    # Directly integrate centered normalized ratios against the
    # standard normal. Incorporate half of the density in each factor.
    def scaled(x,z):
        q=A_log(z,d)
        return (exp(r_log(x,z,d)-x*x/4-q/2)-exp(-x*x/4-q/2))/sqrt(1-exp(-q))
    R=(1+d)*max(abs(m),abs(j))/d+13/sqrt(d)
    count=12000
    return fsum(scaled(x,m)*scaled(x,j)
                for x in ((2*(i+.5)/count-1)*R for i in range(count))
                )*2*R/count/sqrt(2*pi)

def overlaps():
    checks=0
    for d in (1/2,1/5,1/20,1/100):
        for m,j in ((.5,1),(.6,.6),(1.1,1.12),(-.3,.7)):
            assert abs(numerical(m,j,d)-corr(m,j,d))<1e-10
            checks+=1
    print("independent centered Gaussian integrals", checks)
    # Score Gram effective rank, fixed mean grid and changing variance.
    M=64
    grid=[.5+i/(M-1) for i in range(M)]
    ranks=[]
    for d in (1/4,1/16,1/64,1/256,1/1024):
        rank=M**2/fsum(corr(m,j,d)**2 for m in grid for j in grid)
        ranks.append(rank)
        print(f"variance {2/(1+d):.8f}  effective rank {rank:.6f}")
    assert all(b>a for a,b in zip(ranks,ranks[1:]))
    # Actual proof spacing as the formal log sample size increases.
    # At fixed subcritical variance the neighboring correlation tends
    # to one. For the moving bank it tends to zero.
    pair=[]
    for M in (4,8,16,32,64,128):
        d=20/M**4
        pair.append((corr(.5,.5+1/(M-1),d),corr(.5,.5+1/(M-1),.25)))
    assert pair[-1][0]<1e-30 and pair[-1][1]>.999
    # At the boundary, log integrand of r_m^2 phi_0 increases linearly.
    vals=[2*r_log(x,.7,0)-x*x/2 for x in (-40,0,40)]
    assert abs(vals[0]+vals[2]-2*vals[1])<1e-10 and vals[2]>vals[1]

def gain():
    # Independent finite weight optimization on simulated samples.
    # No asymptotic inference is based on these sample counts.
    rng=Random(493821)
    n=240
    successes=0
    tested=0
    for _ in range(60):
        xs=[rng.gauss(0,1) for i in range(n)]
        for m,d in ((.6,.25),(-.6,.25),(.8,.1),(-.8,.1)):
            u=[exp(r_log(x,m,d))-1 for x in xs]
            a=sqrt(exp(A_log(m,d))-1)
            z=.4
            w=z/(4*a*sqrt(n))
            if (sum(u)<z*a*sqrt(n) or sum(t*t for t in u)>2*n*a*a
                 or max(abs(w*t) for t in u)>.5):
                continue
            tested+=1
            val=fsum(log1p(w*t) for t in u)
            assert val>=z*z/8-1e-14
            lo,hi=0.,1.
            for _ in range(45):
                eta=(lo+hi)/2
                if fsum(t/(1+eta*t) for t in u)>0:
                    lo=eta
                else:
                    hi=eta
            assert fsum(log1p(lo*t) for t in u)>=val-1e-10
            successes+=1
    assert successes==tested and successes>=10
    print("finite gain conditions held and checked",successes,"of 240")

if __name__=="__main__":
    annihilator()
    overlaps()
    gain()
