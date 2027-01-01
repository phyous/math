"""Checks of the optical estimates, not an Einstein evolution.
Python 3.10 or later. No third-party dependencies.
"""
from math import exp, expm1, sin, cos, hypot, pi, asin
from random import Random


def model(t,H):
    return H/(1+H)*(1-H*expm1(-t/H))


def jac(t,H):
    return exp(-t/H)/(1-H*expm1(-t/H))**2


def quadrature():
    # Direct composite Gauss integration over logarithmically growing panels.
    # After an interval 45 H the omitted relative contribution is tiny.
    nodes = ((0.1834346424956498,0.3626837833783620),
             (0.5255324099163290,0.3137066458778873),
             (0.7966664774136267,0.2223810344533745),
             (0.9602898564975363,0.1012285362903763))
    count = 0
    worst = 0
    print("Exact continuous comparison at x = 0,1,2,4,8,16,32")
    for H in (1,2,5,10,100,1000):
        vals = []
        for x in (0,1,2,4,8,16,32):
            val = 0.
            t = x
            while t < x+45*H:
                h = min((1+t)/8, H)
                val += h*sum(w*jac(t+h*(1+sgn*z),H)
                             for z,w in nodes for sgn in (-1,1))
                t += 2*h
            ans = val / jac(x,H)
            worst = max(worst,abs(ans/model(x,H)-1))
            count += 1
            vals.append(f"{ans:.5f}")
        print(H,*vals)
    print("Integral comparisons",count,"largest relative error",worst)
    assert worst < 1e-11


def cubic():
    # Perturb by a signed cubic and a changing quadratic term.
    # D is the displacement derivative with respect to initial y.
    # Integrate by summing D, counting the terminal geometric tail outwards.
    # Also run two nearby initial conditions for a finite-difference check.
    min_freq,min_len,max_freq,max_len = 1.,1.,1.,1.
    comparisons = 0
    for H in (4,8,16,32,64,128,256,512,1024):
        r = exp(-1/H)
        for mode in (-1,0,1):
            y = 0.12
            delta = 1.e-5
            lo,hi = y-delta,y+delta
            D = [1.]
            for i in range(40*H):
                b = 1.+.12*sin(.53*i)
                c = mode*(1.+.1*cos(.31*i))
                def step(z):
                    return z*(r-b*z+c*z*z)
                derivative = r-2*b*y+3*c*y*y
                assert 0 < derivative <= r
                D.append(D[-1]*derivative)
                y,lo,hi = step(y),step(lo),step(hi)
                if i in (0,H//2,H,3*H):
                    assert abs((hi-lo)/(2*delta*D[-1])-1) < 2.e-6
            total = 0.
            for i in reversed(range(len(D))):
                total += D[i]
                if i > 4*H:
                    continue
                tail = D[-1]*r/(1-r)
                assert tail < 1.e-12*total
                B = 1+min(H,i)
                freq = exp(-i/H)/(D[i]*B*B)
                length = total/(D[i]*B)
                min_freq = min(min_freq,freq)
                max_freq = max(max_freq,freq)
                min_len = min(min_len,length)
                max_len = max(max_len,length)
                comparisons += 1
        # The quadratic term distinguishes the origin from saturation.
        # Without it every starting index has this same ratio.
        assert H < 1./(1-r) < H+1
    print("Discrete samples",comparisons)
    print("Normalized extra frequency",min_freq,max_freq)
    print("Normalized affine product",min_len,max_len)
    assert .002 < min_freq <= max_freq < 2.
    assert .1 < min_len <= max_len < 20.


def rotation():
    # A nonlinear chart on the unit sphere near its north pole.
    # Inverted sheared ellipses have semiaxes r and t, with r² <= t.
    rng = Random(12679)
    worst = 0
    def sphere(x,y):
        y += 0.7*x*x
        return x,y,(1-x*x-y*y)**.5

    def inside(z,r,t):
        x,y,_ = z
        return hypot(x/r,(y-0.7*x*x)/t)

    def shift(z,x,sign):
        # Rotate toward chart image of (x,0), i.e. (x,.7*x²).
        sy = .7*x*x
        length = hypot(x,sy)
        nx,ny = -sy/length,x/length
        angle = sign*asin(length)
        height = z[2]
        q = nx*z[0]+ny*z[1]
        return (cos(angle)*z[0]+sin(angle)*ny*height+(1-cos(angle))*q*nx,
                cos(angle)*z[1]-sin(angle)*nx*height+(1-cos(angle))*q*ny,
                cos(angle)*height+sin(angle)*(nx*z[1]-ny*z[0]))

    count = 0
    for m in range(3,55):
        displacement = .05*(.8**m)
        for i in range(m+1):
            r,t = .05*(.8**i),.05*(.67**i)
            for _ in range(15):
                theta = rng.uniform(0,2*pi)
                z = sphere(r*cos(theta),t*sin(theta))
                for sign in (-1,1):
                    ratio = inside(shift(z,displacement,sign),r,t)
                    worst = max(worst,ratio)
                    count += 1
    print("Rotated disk samples",count,"largest enlarged radius",worst)
    assert 1.98 < worst < 2.2
    # Lose pinching. At angular contraction .4 this same chart curvature
    # can now overwhelm a thin radius after a rotation.
    m = 25
    r,t = .05*.8**m,.05*.4**m
    bad = inside(shift(sphere(r,0),r,1),r,t)
    print("Unpinched control",bad)
    assert bad > 1000


if __name__ == "__main__":
    quadrature()
    cubic()
    rotation()
