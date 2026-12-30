# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["camb==2.1.0", "numpy==2.6.0", "scipy==1.18.1"]
# ///
"""Three-ruler experiment. Only CAMB backgrounds, no spectra or data fits."""
import os
os.environ['OMP_NUM_THREADS']='1'
import camb
import numpy as np
from scipy.optimize import root, brentq

h0=67.36
p=.07
target=np.array([p,2*p-p**2])

def parameters(h):
    par=camb.CAMBparams()
    par.set_cosmology(H0=h,ombh2=.02237,omch2=.1200,mnu=.06,tau=.0544,
                      YHe=.2454,nnu=3.046,omk=0.)
    return par

B=camb.get_background(parameters(h0))
base=B.get_derived_params()
z0=base['zstar']
eq=base['zeq']
D=(B.h_of_z(z0)/B.h_of_z(0))**2
L=B.get_Omega('de')
E=(B.h_of_z(eq)/B.h_of_z(z0))**2
U0=E*((1-p)**(-2)-1)

def grid(n,top):
    z=np.geomspace(1+z0,top,n+1)-1
    H=B.h_of_z(z)
    op=B.get_background_redshift_evolution(z,['opacity'])['opacity']
    R=3/4*B.get_Omega('baryon')/B.get_Omega('photon')/(1+z)
    w=1/(H*np.sqrt(3*(1+R)))
    d=(R**2/(1+R)+16/15)/(6*(1+R)*op*H)
    assert np.all(np.diff(d/w)<0)
    # Trapezoid weights. Radiation-era estimates for the two omitted tails.
    dz=np.diff(z)
    weights=(np.r_[dz,0]+np.r_[0,dz])/2
    s=w*weights
    v=d*weights
    rs=s.sum()+w[-1]*top
    rd2=v.sum()+d[-1]*top/3
    assert abs(rs/base['rstar']-1)<.0001
    assert abs(1/np.sqrt(rd2)/base['kd']-1)<.0001
    print(f"{n} intervals to 1+z={top:g}, r_s {rs:.6f}, k_D {rd2**(-.5):.8f}")
    return z,(H/H[0])**2,s/rs,v/rd2

def frozen(n,top):
    z,f,s,d=grid(n,top)
    g=((1+z)/(1+z0))**6
    h=np.minimum(1.,((1+z)/(1+eq))**6)
    def moments(rho):
        t=1-1/np.sqrt(1+rho/f)
        # The added density is bounded at high redshift in every test.
        assert t[-1]<1.e-11
        return np.array([(s*t).sum(),(d*t).sum()])
    def shape(r,C):
        return np.minimum(r*g,np.maximum(C,U0*h))
    sol=root(lambda x:moments(shape(*x))-target,[.29,1.4],tol=1.e-11)
    r,C=sol.x
    assert sol.success and max(abs(sol.fun))<1.e-9
    z1=(1+z0)*(C/r)**(1/6)-1
    z2=(1+eq)*(C/U0)**(1/6)-1
    assert z0<z1<z2<eq and .222<r/(1+r)<.224
    print("frozen r,C,U",r,C,U0,"switch redshifts",z1,z2,eq,
          "fraction at zstar",r/(1+r))
    q=r*((501)/(1+z0))**6/(B.h_of_z(500)/B.h_of_z(z0))**2
    print("minimum fraction at z=500",q/(1+q))
    # Decrease the endpoint and readjust C to match the sound integral.
    # At the same equality value this must undershoot the damping target.
    def adjust(v):
        c=brentq(lambda c:moments(shape(v,c))[0]-p,v,U0)
        diff=shape(v,c)-shape(r,C)
        idx=np.flatnonzero(abs(diff)>1e-10)
        signs=np.sign(diff[idx])
        assert np.all(np.diff(signs)>=0) and signs[0]<0<signs[-1]
        return moments(shape(v,c))[1]
    assert adjust(.85*r)<target[1] and adjust(.95*r)<target[1]
    # Independent direct inversion of the sound/diffusion length ratios.
    rho=shape(r,C)
    scale=np.sqrt(f/(f+rho))
    assert abs((s*scale).sum()+1-s.sum()-(1-p))<1.e-9
    assert abs(np.sqrt((d*scale).sum()+1-d.sum())-(1-p))<1.e-9
    return np.array([r,C,U0])

def smooth(z,x,eps):
    # A,B,C switches are the three soft corners in log(1+z).
    r,C,U=x
    g=np.log1p(z)
    ge=np.log1p(eq)
    gs=np.log1p(z0)
    A=gs+np.log(C/r)/6
    J=ge-np.log(U/C)/6
    assert gs<A<J<ge
    def ramp(y):return eps*np.logaddexp(0.,y/eps)
    def step(y):return np.exp(-np.logaddexp(0.,-y/eps))
    rho=r*np.exp(6*(g-gs-ramp(g-A)+ramp(g-J)-ramp(g-ge)))
    slope=6*(1-step(g-A)+step(g-J)-step(g-ge))
    return rho,slope,[A,J,ge]

def live(x,n=6400,eps=.002,h=h0):
    switches=smooth(z0,x,eps)[-1]
    detail=[np.exp(np.linspace(-20*eps,20*eps,80)-u) for u in switches]
    a=np.unique(np.append(np.geomspace(1.e-9,1,n),np.hstack(detail)))
    rho,slope,_=smooth(1/a-1,x,eps)
    assert min(slope)>-1.e-12 and max(slope)<6+1.e-12
    rho*=D
    # CAMB's tabulated w describes the combined Lambda and extra density.
    extra=(h/h0)**2-1
    w=-1+slope/3*rho/(rho+L+extra)
    Q=parameters(h0*np.sqrt((h/h0)**2+rho[-1]))
    Q.set_dark_energy_w_a(a,w,dark_energy_model='ppf')
    H=camb.get_background(Q)
    obs=H.get_derived_params()
    out=np.array([1-obs['rstar']/base['rstar'], 1-base['kd']/obs['kd'],
                  1-B.h_of_z(eq)/H.h_of_z(eq)])
    assert abs(1-base['keq']/obs['keq']-out[2])<1.e-7
    assert abs(obs['zeq']-eq)<1.e-5
    z=np.geomspace(1.,1.e6,1200)-1
    model=np.sqrt(1+(smooth(z,x,eps)[0]*D+extra)/(B.h_of_z(z)/B.h_of_z(0))**2)
    err=np.max(abs(H.h_of_z(z)/B.h_of_z(z)/model-1))
    assert err<3.e-6
    return out,obs['thetastar']/base['thetastar']-1,obs['zstar'],err

def run():
    print("CAMB",camb.__version__,"reference zstar, zeq",z0,eq)
    coarse=frozen(20000,2.e7)
    fine=frozen(80000,1.e8)
    assert np.max(np.abs(coarse-fine))<.00005
    shifts=live(fine)
    print("moving recombination on smoothed frozen solution",shifts[0])
    assert shifts[0][1]>.095
    sol=root(lambda x:live(x)[0]-p,fine,tol=1.e-9)
    assert sol.success and max(abs(sol.fun))<1.e-7
    x=sol.x
    print("tuned r, C, U",x,"switches",np.expm1(smooth(z0,x,.002)[2]))
    print("tuned fraction at old zstar",x[0]/(1+x[0]))
    for z in (500.,z0,1200.,1400.,1689.,eq):
        q=smooth(z,x,.002)[0]*(B.h_of_z(z0)/B.h_of_z(z))**2
        print("z, fluid fraction, H increase",z,q/(1+q),np.sqrt(1+q)-1)
    for n in (6400,12800,25600):
        out,theta,star,err=live(x,n=n)
        print("live mesh",n,"shifts",out,"angular shift",theta,
              "zstar",star,"H error",err)
        assert max(abs(out-p))<1.e-6 and -.071<theta<-.068
    trial=live(x,h=73.04)
    print("H0 trial 73.04, acoustic-angle shift",trial[1])
    assert trial[1]<-.05
    needed=brentq(lambda h:live(x,h=h)[1],90.,100.,xtol=.001)
    print("H0 trial required to restore angle via Lambda alone",needed)
    assert 95<needed<96

if __name__=="__main__":
    run()
