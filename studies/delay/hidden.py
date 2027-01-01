# /// script
# requires-python = ">=3.12"
# dependencies = ["mpmath==1.4.1"]
# ///
"""Sample (15)-(16) on all five image branches of (13) with p=2.

The local preparation here uses exact level depths and first derivatives
in each ray, a constant second coefficient across each small patch and a
compensating bump in an unused band. The compensation can have opposite
column integral to the preparation on each ray, leaving the sky potential
unchanged. Only terms needed on the bands below enter this calculation.
It checks transport and delay arithmetic. It does not certify a global
positive density or a numerical lower bound on the admissible eta.
"""
from check import analyze_images, U, C3, C5, a, D, mp

mp.mp.dps = 70
# Re-evaluate constants used for the independent crossing calculation.
beta = mp.beta(D(1)/2, D(1)/4)
h = D("0.00001")
levels = [D(502 + 3*j)/1000 for j in range(5)]
# Bump h_j(v) = B((v-v_j)/h)/h. R_j is half its third derivative.
norm = mp.beta(D(1)/2, 11)
nodes, weights = mp.gauss_quadrature(15, "legendre")
grid = list(zip(nodes, weights))


def B(x):
    return (1-x*x)**10/norm


def R(x):
    # Half the third derivative in the scaled coordinate.
    return (540*x*(1-x*x)**8 - 2880*x**3*(1-x*x)**7)/norm


def depth(x, y, u):
    # The compact term of (13) vanishes on the high-energy bands
    # sampled here. Solve for q = (1+x^2+y^2+z^2)^(-1/4).
    q = D("0.80")
    c = a*(x*x-y*y)/C5
    for _ in range(8):
        q -= (q*q-q**3/beta-c*q**10-u)/(2*q-3*q*q/beta-10*c*q**9)
    return 2*mp.sqrt(q**-4-1-x*x-y*y)


def transfer(F):
    # F(x) is the prepared D(theta, t+v_j+h*x) on -1<=x<=1.
    # Compare both profile terms directly. On (u > t+v_j+h)
    # the inner primitive is quadratic in v and its pairing with
    # R vanishes. Only the following short integrals are needed.
    area = shape = depth_signal = hidden = D(0)
    for x, weight in grid:
        shape += weight*B(x)*F(x)
        hidden += weight*R(x)*F(x)/h**3
        span = (1-x)/2
        for y, w in grid:
            r = span*(y+1)
            base = weight*w*R(x)*span*F(x+r)
            area += base/h**2
            depth_signal += base*r*r
    return area, shape, depth_signal, hidden


def experiment():
    x, y, arrival = analyze_images()
    centers = [(D(0), D(0)), (x,D(0)), (-x,D(0)), (D(0),y), (D(0),-y)]
    Q = mp.matrix(5)
    # Keep the same second coefficient on the whole polynomial core.
    for i,(X,Y) in enumerate(centers):
        for j,u in enumerate(levels):
            second = mp.diff(lambda v: depth(X,Y,v), u, 2)/2
            Q[i,j] = second + (D("1e-6") if i == j else 0)
            assert abs(U(X,Y,depth(X,Y,u)/2)-u) < D("1e-35")
    w = mp.lu_solve(Q, mp.matrix(arrival))
    assert mp.norm(Q*w-mp.matrix(arrival)) < D("1e-60")
    # H is in arbitrary units. Testing scaled differences avoids
    # accepting the unchanged lens by a small absolute tolerance.
    H = D(70)
    eta = D("1e-40")
    changes = []
    tested = 0
    mx = D(0)
    for i,(X,Y) in enumerate(centers):
        for ds in (D(0), D("1e-7")):
            v0,v1=X+ds,Y-2*ds
            jet = [(depth(v0,v1,c),mp.diff(lambda u: depth(v0,v1,u), c))
                   for c in levels]
            for t in (D(0), h/2, D(".019")):
                changes_at_t=[]
                for j,c in enumerate(levels):
                    value,slope = jet[j]
                    def F(x):
                        if t > h:
                            # Farther up the baseline ray, outside all
                            # preparation and compensation bands.
                            return depth(v0,v1,c+t+h*x)
                        z = t+h*x
                        return value+slope*z+Q[i,j]*z*z
                    vals = transfer(F)
                    if t == 0:
                        assert abs(vals[0]-Q[i,j]) < D("1e-48"), "translated column primitive"
                    changes_at_t.append(vals)
                area,shape,signal,hidden = [
                    mp.fsum(w[j]*changes_at_t[j][k] for j in range(5)) for k in range(4)
                ]
                if t == 0:
                    assert abs(area-arrival[i]) < D("1e-43"), "constant sky step on a branch"
                    changes.append(area)
                if t <= h:
                    assert abs(hidden) < D("1e-39"), "unchanged zero-binding tail"
                else:
                    assert abs(hidden) > D("1e-6"), "nonzero change of column depth"
                # F_eta=F_0-eta sum w_j h_j and D_eta=D+eta T_R D.
                # The mixed term vanishes since twice the lowest
                # occupied energy exceeds the maximum potential.
                assert 2*(levels[0]-h)>1
                assert abs(shape)>D("1e-6")
                for eps in (-eta,eta):
                    law_effect = -eps*shape
                    ray_effect = eps*signal
                    defect = abs((law_effect+ray_effect)/eps)
                    mx = max(mx,defect)
                    assert defect < D("1e-40"), "nonzero spectral shift in a five-image aperture"
                    tested += 1
    chosen = []
    for eps in (-eta, D(0), eta):
        Hnew = H*(1+eps)
        chosen.append(Hnew)
        shifted = [arrival[i]+eps*changes[2*i] for i in range(5)]
        for i in range(1,5):
            original = (arrival[i]-arrival[0])/H
            actual = (shifted[i]-shifted[0])/Hnew
            assert abs(actual/original-1)<D("1e-60"), "relative delays in seconds differ"
    assert chosen[0]<chosen[1]<chosen[2], "distinct distance scales required"
    print("Sample H values for the transfer identities",mp.nstr(chosen,48))
    print("Paired profiles",tested,"largest defect per unit eta",mp.nstr(mx,7))


if __name__ == "__main__":
    experiment()
