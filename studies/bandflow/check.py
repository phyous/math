# /// script
# requires-python = ">=3.12"
# dependencies = ["mpmath==1.4.1"]
# ///
"""Grid reconstruction with both momentum and coupling derivatives.
No double precision inputs except loop counters. Numerical, not interval.
"""
import mpmath as mp

mp.mp.dps = 78
p0 = mp.mpf('1.372451')
lam = mp.mpf('0.79')
z0 = mp.mpc('12.5', '0.33')
b = mp.mpf('0.61')
sign = 1

def infinite(p, v, z):
    y = (15-z)**2 - 4*(1+b*b+2*b*mp.cos(p))
    return 1/(mp.sqrt(y) + sign*v)

from functools import lru_cache

@lru_cache(None)
def frequencies(n):
    return [mp.cos(2*mp.pi*i/n) for i in range(n)]

def ring(n, j, v=lam, z=z0):
    # Two distinguishable excitations. One of each color.
    cosines = frequencies(n)
    vals = [1/(15-z-2*cosines[i]-2*b*cosines[(j-i)%n]) for i in range(n)]
    g = mp.fsum(vals)/n
    gz = mp.fsum(t*t for t in vals)/n
    g0 = g/(1+v*g)
    return g0, -2*g0*gz/(1+v*g)**2

def direct(n, j):
    # All n^2 ordered pairs, solved at once without projection reduction.
    size = n*n
    mat = mp.eye(size)*(15-z0)
    src = mp.matrix(size,1)
    for a in range(n):
        for c in range(n):
            t = a*n+c
            if a == c:
                mat[t,t] += lam
                src[t] = mp.exp(-2j*mp.pi*j*a/n)/mp.sqrt(n)
            for direction in (-1,1):
                mat[t,((a+direction)%n)*n+c] = -1
                mat[t,a*n+(c+direction)%n] = -b
    out = mp.lu_solve(mat,src)
    return mp.fdot(out,src,conjugate=True)

def interpolate(n):
    k, h = n//10, 2*mp.pi/n
    start = int(mp.floor(p0/h - (k-1)/2 + mp.mpf('0.5')))
    points = list(range(start,start+k))
    data = [ring(n,t) for t in points]
    values = []
    slopes = []
    weights = []
    for j,(x,y) in zip(points,data):
        others = [t for t in points if t != j]
        w = mp.fprod((p0-t*h)/((j-t)*h) for t in others)
        weights.append(w)
        values.append(w*x)
        slopes.append(w*y*mp.fsum(1/(p0-t*h) for t in others))
    assert abs(mp.fsum(weights)-1) < mp.mpf('1e-69'), "partition of unity"
    return mp.fsum(values), mp.fsum(slopes)

def twist(n):
    # Both species with charge +1, total probe charge two.
    h = 2*mp.pi/n
    p = h*mp.nint(p0/h)
    phi = (p-p0)*n/2
    assert abs(phi) <= mp.pi/2, "nearest twist"
    t = phi/n
    data = []
    slopes = []
    for j in range(n):
        q = h*j
        first, second = q-t, p-q-t
        x = 15-z0-2*mp.cos(first)-2*b*mp.cos(second)
        data.append(1/x)
        slopes.append((2*mp.sin(first)+2*b*mp.sin(second))/x**2)
    f0 = mp.fsum(data)/n
    fluxder = mp.fsum(slopes)/(n*n)/(1+lam*f0)**2
    return -n*fluxder/2

def main():
    for n,j in [(5,1),(6,2)]:
        assert abs(direct(n,j)-ring(n,j)[0]) < mp.mpf('1e-68'), "physical pair resolvent"
    g = infinite(p0,lam,z0)
    mixed = mp.diff(infinite,(p0,lam,z0),(1,1,1))
    assert abs(g.real-mp.mpf("0.44804071818731214765098")) < mp.mpf('1e-22'), "line Green function"
    assert abs(mixed.real-mp.mpf("-1.698048100561668390624")) < mp.mpf('1e-20'), "line mixed derivative"
    print("G", mp.nstr(g,34), "mixed", mp.nstr(mixed,34))
    exact_d = mp.diff(lambda p: infinite(p,lam,z0),p0)
    for n in [40,60,80,100,120,140,160,180,200,220,240,260,280,300]:
        val, slope = interpolate(n)
        e0, e1 = abs(val-g),abs(slope-mixed)
        assert e0 < mp.mpf('.1')*mp.exp(-mp.mpf('.10')*n), "sampled value tolerance"
        assert e1 < 20*mp.exp(-mp.mpf('.08')*n), "sampled derivative tolerance"
        et = abs(twist(n)-exact_d)
        assert et < mp.exp(-mp.mpf(".25")*n), "flux derivative tolerance"
        print(n,n//10,mp.nstr(e0,12),mp.nstr(e1,12),mp.nstr(et,12),flush=True)
    assert abs(et-mp.mpf("1.09043861497e-43"))<mp.mpf("1e-53"), "flux derivative discrepancy"
    assert abs(e0-mp.mpf("2.64302409033e-18")) < mp.mpf("1e-28"), "ring value discrepancy"
    assert abs(e1-mp.mpf("6.19780883379e-15")) < mp.mpf("1e-25"), "ring derivative discrepancy"

if __name__ == '__main__':
    main()
