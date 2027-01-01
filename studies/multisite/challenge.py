"""Independent stress of moving coordinates in a separated NS tracking chart.

Fraction arithmetic for the Piola operation on compact cutoff regions. A
Gaussian curl example illustrates the distinction between strong and
operator norm continuity as the time step of the dilation changes.
"""
from fractions import Fraction as F
from itertools import product
from math import exp
import random

class Jet:
    """First jets over three space variables and a scalar setting parameter."""
    def __init__(self, val, d=(0,0,0,0)):
        self.v = val
        self.d = d

    def __add__(self, y):
        if not isinstance(y, Jet):
            return Jet(self.v+y, self.d)
        return Jet(self.v+y.v, tuple(a+b for a,b in zip(self.d, y.d)))
    __radd__ = __add__

    def __neg__(self):
        return self*(-1)

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return -self+y

    def __mul__(self, y):
        if not isinstance(y, Jet):
            return Jet(self.v*y,tuple(a*y for a in self.d))
        return Jet(self.v*y.v,tuple(a*y.v+self.v*b for a,b in zip(self.d,y.d)))
    __rmul__=__mul__


def exact_test():
    # One moving site in a transition annulus, displacement d = h w.
    rng = random.Random(52)
    r0 = F(64)
    w = (F(3,5), F(-4,5), 0)
    tests = 0
    peaks = []
    I = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))

    def state(x):
        a,b,c=x
        return (a+b*b*c, b+c*c*a, -2*c+a*a*b)  # divergence free

    def pull(x, h, scale, arg=F(1)):
        # phi(x)=x+scale*h*w*chi(x/scale).
        # Smooth on each open band. chi=(1-((r/R)^2))^4 on inner band.
        norm = 1-sum(v*v for v in x)*F(1,(scale*r0)**2)
        assert norm.v > 0
        g = tuple(-8*v*norm*norm*norm * F(1,(scale*r0)**2)
                  for v in x)
        chi = norm*norm*norm*norm
        dx = [scale*h*wi for wi in w]
        phi = [v+dv*chi for v,dv in zip(x,dx)]
        det = 1+sum(a*b for a,b in zip(g,dx))
        assert F(1,2) < det.v < F(3,2)
        v = state([u*arg for u in phi])
        # adjugate for I+dx tensor g
        k=sum(a*b for a,b in zip(g,v))
        return tuple((det*b-a*k)*arg for a,b in zip(dx,v)),phi

    for scale in [1,4,16,256,65536]:
        peak = F(0)
        for _ in range(48):
            x = [Jet(F(scale*rng.randint(-47,47),2),I[i]) for i in range(3)]
            y = [Jet(v.v+F(rng.randint(-7,7), 8),I[i]) for i,v in enumerate(x)]
            h = Jet(F(rng.randint(-10,10),10),I[3])
            J,phix=pull(x,h,scale)
            V,phiy=pull(y,h,scale)
            assert sum(a.d[i] for i,a in enumerate(J)) == 0
            assert sum(a.d[i] for i,a in enumerate(V)) == 0
            # Full value and first jet of J_{k+1}D_lam = D_lam J_k.
            lhs,_=pull(x,h,4*scale,F(1,4))
            rhs,_=pull([v*F(1,4) for v in x],h,scale)
            for a,b in zip(lhs,rhs):
                assert a.v==b.v*F(1,4) and all(d==e*F(1,4) for d,e in zip(a.d,b.d))
            # The differentiated argument difference stays small even
            # though each differentiated kernel argument can diverge.
            amp=sum((a.d[3]-b.d[3])**2 for a,b in zip(phix,phiy))
            assert amp*r0**2 <= 64*sum((a.v-b.v)**2 for a,b in zip(x,y))
            peak=max(peak,abs(phix[0].d[3]))
            tests += 1
        peaks.append(float(peak))
    assert peaks[-1] > 10000
    print('Exact Piola and displacement cases:', tests)
    print('Max raw translation derivatives:', [round(x,4) for x in peaks])


def separated_heat_test():
    # f_a=(-(y-a_y),x-a_x,0)*exp(-|x-a|^2/2), divergence free.
    # heat(t) f_a=(1+2t)^(-5/2) (-(y-a_y),x-a_x,0) exp(-r²/(2+4t)).
    # The initial norm is independent of a. For h' close to h choose a
    # to place the two transformed centers far apart. Test on a fixed box
    # near one center with y in [1,1.25], x,z relative in [-.1,.1].
    h=.5
    def amp(H,x,y,z):
        beta=exp(-H)
        v=2-beta*beta
        return beta*beta*y*v**(-2.5)*exp(-beta*beta*(x*x+y*y+z*z)/(2*v))
    for i in range(2,10):
        step=10.**(-i)
        a=100/step
        shift=a*(exp(h+step)-exp(h))
        assert shift > 100
        for x,y,z in product((-.1,0,.1),(1,1.125,1.25),(-.1,0,.1)):
            assert amp(h,x,y,z)-amp(h+step,x-shift,y,z)>.05
    print('Translation-separated heat probes:', 8*27)


if __name__=='__main__':
    exact_test()
    separated_heat_test()
