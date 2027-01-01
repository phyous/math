"""Independent finite algebra for the null tidal-array problem. Python 3.10+.

All rank calculations are exact over Q, including the derivative-word systems.
Square roots for normalized detector axes are removed by row rescaling.
"""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import cos, sin, pi
from random import Random


def rank(rows):
    """Sparse row reduction without knowing the shape of the matrix."""
    pivots = {}
    for row in rows:
        row = {i: Q(a) for i, a in row.items() if a}
        while row:
            i = min(row)
            if i not in pivots:
                pivots[i] = {j: a / row[i] for j, a in row.items()}
                break
            f = row[i]
            for j, a in pivots[i].items():
                r = row.get(j, 0) - f * a
                if r:
                    row[j] = r
                else:
                    row.pop(j, None)
    return len(pivots)


def reading(x, y, z):
    # Trace-free entries in order 11,22,12,13,23.
    return (x*x-z*z, y*y-z*z, 2*x*y, 2*x*z, 2*y*z)


def axis_test():
    sets = [[(1, 1, 1), (1, -1, 1), (-1, 1, 1), (7, 1, 5)]]
    for m in range(4, 13):
        # Rotate (1,1,1) about the third axis by twice atan(i/(4m)).
        axes = []
        for i in range(m):
            p, q = i, 4*m
            axes.append((q*q-p*p-2*q*p, q*q-p*p+2*q*p, q*q+p*p))
        sets.extend(combinations(axes, 4))
    for axes in sets:
        rows = [reading(*a) for a in axes]
        assert all(w[0] == -w[1] for w in rows)
        assert rank(dict(enumerate(w)) for w in rows) == 4
    # Four conforming axes spaced one quadrant apart fail despite their count.
    bad = [(1,1,1), (-1,1,1), (-1,-1,1), (1,-1,1)]
    assert rank(dict(enumerate(reading(*a))) for a in bad) == 3
    print("Exact four-axis lists passing:", len(sets), "and one rank-three control")


def rot3(p, q, r, s):
    """Quaternion rotation, returning integer columns with common denominator."""
    return [(p*p+q*q-r*r-s*s, 2*(q*r+p*s), 2*(q*s-p*r)),
            (2*(q*r-p*s), p*p-q*q+r*r-s*s, 2*(r*s+p*q)),
            (2*(q*s+p*r), 2*(r*s-p*q), p*p-q*q-r*r+s*s)]


def exact_gain():
    # M = sqrt(2)/75 times the integer core.
    core = [[0,25,25,25],[0,-25,25,-25],[0,-25,-25,25],[24,7,35,5]]
    gram = mm(transpose(core), core)
    aug = [[Q(a*2,75**2) for a in row]+[Q(j == i) for j in range(4)]
           for i,row in enumerate(gram)]
    for j in range(4):
        aug[j] = [v/aug[j][j] for v in aug[j]]
        for i in range(4):
            if i != j:
                aug[i] = [a-aug[i][j]*b for a,b in zip(aug[i], aug[j])]
    assert sum(row[i+4] for i,row in enumerate(aug)) == Q(1043,64)
    print("Inverse Gram trace:", Q(1043,64))


def geometry_test(rng):
    axes = [(2**.5*cos(2*pi*i/5), 2**.5*sin(2*pi*i/5), 1.) for i in range(5)]
    worst = 1.
    for _ in range(1200):
        pars = [rng.randint(-11,11) for _ in range(4)]
        pars[0] = 1
        u, v, n = rot3(*pars)
        d = sum(x*x for x in pars)
        # T = u u^T - v v^T with eigenvalues 1,-1,0 after division by d².
        assert sum(x*x for x in n) == d*d
        vals = [((sum(x*y for x,y in zip(a,u))/d)**2-
                 (sum(x*y for x,y in zip(a,v))/d)**2)/3 for a in axes]
        assert abs(sum(vals)) < 1e-13
        frac = (sum(x*x for x in vals)-max(x*x for x in vals))/2
        assert frac >= 1/36-1e-13
        worst = min(worst, frac)
    print(f"Pentagon worst retained response over 1200 orientations: {worst:.8f} (bound 1/36)")


def jet_rank(k, axes, wave=True):
    """Kernel of the two fluxes for symmetric words, without using TT reduction.

    Rotate the conormal to (1,0,0,-1). At each word impose the raw
    Maxwell null equations on three 3-vector columns. Add the raw wave
    square equations per component and the selected all-time readouts.
    """
    words = list(combinations_with_replacement(range(4), k))
    base = {w: 10*i for i,w in enumerate(words)}
    rows = []
    for w in words:
        # E and B each encoded as 11,22,12,13,23.
        b = base[w]
        for i,j,l in ((0,2,3), (2,1,4), (3,4,None)):
            # One column of B = e3 cross E.
            rows.append({b+5+i:1, b+j:1})
            rows.append({b+5+j:1, b+i:-1})
            rows.append({b+5+l:1} if l is not None else {b+5:1, b+6:1})
            # One column of E = -e3 cross B.
            rows.append({b+i:1, b+5+j:-1})
            rows.append({b+j:1, b+5+i:1})
            rows.append({b+l:1} if l is not None else {b:1, b+1:1})
    if wave:
        for w in combinations_with_replacement(range(4), k-1):
            b = [base[tuple(sorted(w+(i,)))] for i in range(4)]
            for l in range(10):
                rows.extend([{b[1]+l:1}, {b[2]+l:1}, {b[0]+l:1, b[3]+l:1}])
    for a in axes:
        rows.append(dict(enumerate(reading(*a))))
    return 10*len(words)-rank(rows)


def jet_test():
    e = (1,0,0)
    f = (1,1,0)
    universal = [(1,1,1),(1,-1,1),(-1,1,1),(7,1,5)]
    for k in range(1,6):
        defect = [jet_rank(k, a) for a in ([], [e], [e,f], universal)]
        assert defect == [2,1,0,0], (k, defect)
        assert jet_rank(k, [e,f], False) > 0
    # Source-free static transverse first jet evades Bianchi flux alone.
    # E_xy=-y, E_xx=x, E_yy=-x, B=e3 cross E.
    def quarter(m):
        return [[-x for x in m[1]],m[0],[0]*3]
    dx = [[1,0,0],[0,-1,0],[0,0,0]]
    dy = [[0,-1,0],[-1,0,0],[0,0,0]]
    for u,v in ((dx,dy), (quarter(dx),quarter(dy))):
        for j in range(3):
            assert u[0][j]+v[1][j] == u[1][j]-v[0][j] == 0
            assert u[2][j] == v[2][j] == 0
    assert sum(x*x for m in (dx,dy) for row in m for x in row) > 0
    print("25 exact word tests through k=5 plus one transverse first-jet control")


def transpose(a):
    return list(zip(*a))


def mm(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in transpose(b)] for row in a]


def quadratic(a, v):
    return sum(x*y for x,y in zip(v,(row[0] for row in mm(a,[[z] for z in v]))))


def cap_and_wave(rng):
    def rn():
        return Q(rng.randint(-16,16), rng.randint(1,7))
    for _ in range(150):
        c = Q(1,11) + abs(rn())
        u,v,x,y = [rn() for i in range(4)]
        S = [[c,u,v],[u,1+u*u/c,u*v/c],[v,u*v/c,1+v*v/c]]
        A = [[0,-x,-y],[-c*x,-x*u,-x*v],[-c*y,-y*u,-y*v]]
        B = mm(S,A)
        assert all(B[i][j] == B[j][i] for i,j in product(range(3), repeat=2))
        h,i,j = [rn() for _ in range(3)]
        assert c*quadratic(S,(h,i,j)) == (c*h+u*i+v*j)**2+c*(i*i+j*j)
        # Check the complete coordinate change in a transverse eigenbasis
        # with arbitrary P, P', scalar profile b and opposite eigenvalues.
        p,q,dp,dq,b,w,z = [rn() for _ in range(7)]
        phi = b*((p*w)**2-(q*z)**2)
        g = [[phi,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]]
        # columns are s,V,w,z. P''=diag(b,-b)P.
        dshift = ((dp*dp+b*p*p)*w*w+(dq*dq-b*q*q)*z*z)/2
        J = [[1,0,0,0],[dshift,1,p*dp*w,q*dq*z],
             [dp*w,0,p,0],[dq*z,0,0,q]]
        assert mm(transpose(J),mm(g,J)) == [
            [0,-1,0,0],[-1,0,0,0],[0,0,p*p,0],[0,0,0,q*q]]
    print("150 exact constraint symmetries and 150 exact Rosen pullbacks")


def reports(n, true, s):
    # Binary errors suffice for collisions of the two test records.
    return {true ^ mask for mask in range(1<<n) if mask.bit_count() <= s}


def report_test():
    trials = 0
    for q in (2,4):
        for s in (0,1,2):
            for r in (0,1,2):
                for good in (False,True):
                    # Two different ideal lists agree on q-1 positions.
                    m = q+r+2*s-(not good)
                    same = set(range(q-1))
                    ambiguity = False
                    for absent in combinations(range(m), r):
                        n = m-r
                        agree = len(same.difference(absent))
                        first = reports(n, 0, s)
                        last = reports(n, (1 << (n-agree))-1, s)
                        ambiguity |= bool(first & last)
                        if good:
                            # Every trimming leaves a sufficient exact subset
                            # even for arbitrary ties and damaged positions.
                            for corrupt in first:
                                for trim in first:
                                    assert n-(corrupt|trim).bit_count() >= q
                        trials += 1
                    assert ambiguity == (not good)
    print("Erasure masks at and one below the threshold:", trials)


if __name__ == "__main__":
    rng = Random(835714)
    axis_test()
    exact_gain()
    geometry_test(rng)
    jet_test()
    cap_and_wave(rng)
    report_test()
