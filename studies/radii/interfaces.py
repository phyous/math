# /// script
# requires-python = ">=3.12"
# dependencies = ["scipy==1.18.1"]
# ///
"""Attempt to violate the local slope bound, with rapid phase conversion.

Numerical only. Use pressure events in the radial TOV equations, and a
second-order zero-frequency pulsation equation, independently compared
with central pressure differences. Units set 4*pi=1 by rescaling r and m.
"""

from math import exp, log, sqrt

from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from challenge import star


def profile(pc, pt, jump, left, right, width):
    # Constant slope pieces meet at pt. The density offset 'jump' is
    # either instantaneous or a C² quintic ramp on [pt,pt+width].
    def eos(p, stage):
        if stage==0:
            return 1+left*p,left
        rho=1+left*pt+right*(p-pt)
        if stage==2:
            return rho+jump,right
        x=min(1,max(0,(p-pt)/width))
        return (rho+jump*x**3*(10-15*x+6*x*x),
                right+30*jump*x*x*(1-x)**2/width)

    pieces=[]
    if pc>pt+width:
        pieces.append((2,pt+width))
    if width and pc>pt:
        pieces.append((1,pt))
    pieces.append((0,0.0))
    rho,slope=eos(pc,pieces[0][0])
    Wc=rho+pc
    r=1e-5
    nu0=(rho/3+pc)*r*r/2
    state=[rho*r**3/3,pc-Wc*nu0,nu0,slope*r**3/(3*Wc),1.]
    least=1.
    for stage,stop in pieces:
        def rhs(r,y):
            m,p,nu,eta,J=y
            rho,slope=eos(p,stage)
            D=1-2*m/r
            g=(m+p*r**3)/(D*r*r)
            L=(rho+p)*exp(3*nu)/(r*r*sqrt(D))
            Q=L*(g*g+4*g/r-2*p/D)
            return r*r*rho,-g*(rho+p),g,slope*J/L,-Q*eta

        def end(r,y):
            return y[1]-stop
        end.terminal=True
        out=solve_ivp(rhs,(r,1.5),state,method='DOP853',atol=3e-14,rtol=2e-11,
                      events=end,max_step=0.025)
        assert out.success and out.status==1
        least=min(least,min(out.y[4]))
        r=out.t[-1]
        state=out.y[:,-1].copy()
        if stage==2 and not width:
            m,p,nu,eta,J=state
            D=1-2*m/r
            g=(m+p*r**3)/(D*r*r)
            Wo=eos(pt,0)[0]+pt
            Wi=eos(pt,2)[0]+pt
            beta=r*r*sqrt(D)*exp(-3*nu)*(1/Wo-1/Wi)/g
            state[3] += beta*J

    # With the center normalization J(0)=1 the solution equals the
    # enthalpy tangent divided by Wc, i.e. the tangent per unit pc.
    m,p,nu,eta,J=state
    C=m/r
    D=1-2*C
    g=C/(D*r)
    u=eta*exp(nu)                   # surface W=1
    y=J*sqrt(D)*exp(-2*nu)-g*u/(r*r)
    dr=y/g
    dM=u+r*r*dr
    dC=(dM-C*dr)/r
    return m,C,dM,dC,least


def reference(C):
    # Independent enthalpy integration with a matched compactness.
    h=brentq(lambda a: star(a,1)[1]-C,.0001,.812)
    points=[star(h+i*1e-5,1) for i in [-1,1]]
    return log(points[1][0]/points[0][0])/log(points[1][1]/points[0][1])


def verify(pc,params):
    m,C,dm,dc,minJ=profile(pc,*params)
    step=pc*2e-5
    lo=profile(pc-step,*params)
    hi=profile(pc+step,*params)
    E=max(abs((hi[i]-lo[i])/(2*step)-expected)
          for i,expected in enumerate([dm,dc]))
    assert E<3e-6, "pulsation and finite-difference responses disagree"
    return m,C,dm,dc,minJ,E


def sweep():
    good=[]
    errors=[]
    # Very weak phase transition, large density step, slope corner,
    # thin smooth layers and a layer with a slope change at its foot.
    for params in [(.055,.003,1.,1.,0.),(.07,.5,1.,1.,0.),
                   (.061,.16,1.2,2.,0.),(.035,0.,1.,2.,0.),
                   (.071,.31,1.,1.,.002),(.075,.34,1.,1.4,.035)]:
        pt=params[0]
        # At central onset take the lower-pressure trace.
        m,C,_,_,_=profile(pt,*params)
        h=log(1+(1+params[2])*pt)/(1+params[2])
        a,b=star(h,params[2])
        assert max(abs(m-a),abs(C-b))<1e-8
        for pc in [pt*1.01,.09,.123,.23,.5,.85,1.26]:
            m,C,dm,dc,minJ,E=verify(pc,params)
            errors.append(E)
            if minJ<=1e-5:
                continue
            assert dc>0 and dm>0
            slope=C*dm/(m*dc)
            gap=reference(C)-slope
            assert gap>1e-7, "phase-transition slope exceeds the stiff envelope"
            good.append(gap)
    assert len(good)>=36
    print("positive sampled flux",len(good),"of",len(errors),
          "max derivative error",max(errors),"least slope gap",min(good))
    m,C,dm,dc,minJ,_=verify(.071,(.07,1.6,1.,1.,0.))
    assert minJ<0 and dm<0, "missed unstable onset"
    # The same calculation must see violations if rho_p>=1 is dropped.
    m,C,dm,dc,minJ,_=verify(.2,(.07,0.,.8,.8,0.))
    excess=C*dm/(m*dc)-reference(C)
    assert minJ>0 and excess>.001, "acausal control did not exceed envelope"
    print("acausal control overshoot",excess)


if __name__=="__main__":
    sweep()
