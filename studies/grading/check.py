"""Rational checks of the joint loss, the eight widths and the final coefficient.

The large-dimension runs propagate integer intervals for the probabilities.
Only the reporting uses floating point. Run without Python's -O flag.
"""
from fractions import Fraction as Q
from math import comb, isqrt

TARGET = Q(857715902903, 430000000000)
GAIN = Q(1, 43000)
SCORE = Q("0.01108")
COST = Q("2.29")
CORNER = -1             # twice the corner value
WIDTHS = 8
JOINT = Q(2, 3)
ATOMS = Q("1.428")
FEE = Q("1.038")
FEEDBACK = Q("1.556")
LAMBDA = Q("0.435")
SCALE = 10**24


def pi_bounds():
    def arctan(a, n):
        return sum(Q((-1)**j, (2*j+1)*a**(2*j+1)) for j in range(n))
    lower = 16*arctan(5, 18) - 4*arctan(239, 7)
    upper = 16*arctan(5, 19) - 4*arctan(239, 6)
    assert Q("3.14159265358") < lower < upper < Q("3.14159265360")
    return lower, upper


def scaled_sqrt(x):
    # Lower integer bound at resolution 1/SCALE. Increment by one for an upper.
    return isqrt(x.numerator*SCALE**2 // x.denominator)


def check_claim():
    lo, hi = pi_bounds()
    assert 25 < 2*lo*(TARGET+GAIN)**2, "rational coefficient rounds below the proved estimate"
    assert 25 > 2*hi*TARGET**2, "coefficient does not beat the prior constant"
    assert SCORE**2 > GAIN*COST**2, "claimed saving exceeds the obstruction"
    smaller = scaled_sqrt(25/(2*hi))
    larger = scaled_sqrt(25/(2*lo)) + 1
    # Both endpoints are strictly between the same adjacent decimal ticks.
    assert smaller // 10**8 == larger // 10**8
    assert (TARGET-Q(39,430000000000)+GAIN)**2 * (2*lo) > 25, "rational one-tick boundary above fails"
    assert (TARGET-Q(40,430000000000)+GAIN)**2 * (2*hi) < 25, "rational one-tick boundary below fails"
    return Q(smaller, SCALE) - GAIN, Q(larger, SCALE) - GAIN


def slots():
    # Cost of a matrix entry of squared mass one, including every crossed
    # coordinate. For j=2 the paired directions need exactly one of each.
    assert Q(1,4) + 3*Q(1,6)**2 == JOINT/2, "two-step joint price"
    cases = 0
    for j in [*range(3, 120), 10**6, 10**12]:
        for c in ([0, j//2, j] if j >= 120 else range(j+1)):
            u = 3*(j-c)*(Q(1,3)-Q(1,j))**2 + c*(1-Q(1,j))**2
            budget = Q(j-3, 2) + c
            assert u <= JOINT*budget, "weighted discrepancy budget"
            assert c <= 2*budget, "joint edge and inactive loss"
            if c in (0, j):
                assert u == budget*JOINT*Q(j-(1 if c else 3),j), "endpoint ratio"
            cases += 1
    return cases


def matrix_costs():
    # Normalize Gamma to one. Use the vertices of 0 <= D_I <= M,
    # M+D_I <= 2 phi for the linear costs (here phi=1).
    h3 = Q("1.15")
    assert h3 >= 1+3*Q(1,20)
    for M, DI in ((0,0), (2,0), (1,1)):
        assert h3*(2*M+Q(2,3)*DI) + Q(4,3)*DI <= Q("4.6"), "joint linear debit"
        assert Q(4,3)*Q("1.21") + GAIN*(M+Q(1,3)*DI) <= Q("1.614")
    assert JOINT*Q("1.614") <= FEE**2, "unweighted Cauchy price"
    assert JOINT*3*Q("1.21") <= FEEDBACK**2, "feedback Cauchy price"
    # Auxiliary coefficient u in phi + u J. The u J in C1 is cancelled
    # by the deficit of tau(g E) in the main term, at exactly u=1/3.
    u = Q(1,3)
    assert 4*u >= 2*JOINT and Q(2,3)*u == Q(2,9), "uncancelled sensitivity deficit"
    assert Q(1,4)*6*2*Q(1,4)**2 <= LAMBDA**2, "adjacent-grade commutator price"
    x, y = Q("2.235"), Q("0.29")
    assert h3*FEE+Q(2,3)*FEEDBACK <= x and Q(2,3)*LAMBDA <= y
    assert Q("4.6")+Q(2,3) <= Q("5.27")
    assert x*x+y*y <= Q("2.254")**2
    assert GAIN*207**2 <= 1 and Q("2.254")+Q("5.27")/207 <= COST, "combined matrix coefficient"


def section_six():
    # Bound all estimates uniformly over the full interval of m/sqrt(n).
    a, b, r = Q(".111"), Q(".1112"), Q(1,40000)
    assert a+WIDTHS*r <= b
    assert 4*b*b <= Q(1,20)
    assert 2*a*a-b*r-r*r/2 >= Q(".02463")
    # A2-1.14 m^2 A0 has positive leading term and positive quadratic
    # term. Majorize the absolute negative contributions at m >= 1000.
    assert Q(7,3)-2*Q("1.14") >= Q(7,3000)+Q(1,6*1000**3)
    assert 200*Q(comb(100,50), 4**50)**2 > Q("1.265")
    assert Q("1.265")*(1-r*r)/2 > Q(".795")**2
    # (d+2j)^2 <= 4.04 j^2 + .000101 n by a square.
    assert Q(".0009")**2 + Q(".0001") <= Q(".000101")
    assert Q(".0036")**2 <= 4*Q(".04")*Q(".0001")
    assert 2*Q(".795")*(1-Q(".000101")/2) >= Q("1.5898")
    assert Q(".795")*Q("4.04") <= Q("3.22")
    assert Q("1.5898")-Q("3.22")*(2*b)**2 >= ATOMS, "uniform two-sided atom floor"
    assert 12*ATOMS-Q("3.22") >= Q("13.916") and 6*ATOMS*r <= Q(".0003")
    assert Q("1.5898")+Q("13.916")*Q("1.14")*a*a-Q("12.0003")*b >= Q(".45")
    assert Q(".45")*Q(".02463") >= SCORE, "lower score in the contradiction"
    # Padding after replacing 5/sqrt(2 pi) by 2. For n>=2 the first
    # worst-case gap is 2(sqrt(4)-sqrt(2)), bounded by 1.2.
    assert Q("1.4")**2 <= 2
    assert Q("1.2")+100*GAIN <= Q("1.5")
    assert Q("0.2")+40000*GAIN <= Q("1.5")
    assert Q(".9")*Q(".0009") >= Q("1.2")*r+GAIN


def slope(j, m):
    return 2 if j < m else CORNER if j == m else -2 if j < 2*m else 0


def profile(m):
    # h and F in units of 1/2, l and G in units of 1/(2n).
    h = [slope(j, m) for j in range(2*m+2)]
    f = [0]
    g = [0]
    A = B = C = 0
    for j in range(1, len(h)):
        f.append(f[-1]+h[j-1]+h[j])
        g.append(g[-1]+2*(j*f[j]+(j-1)*f[j-1]))
        assert f[j]>=0 and (j<2*m or f[j]==0), "triangle does not close"
        assert 2*j*f[j] <= 8*m*m, "primitive height"
        A += f[j]
        B += j*f[j]
        C += j*j*f[j]
    assert A == 4*m*m-2*m-1 and B == 4*m**3-3*m*m, "slope moments"
    assert 3*C == 14*m**4-14*m**3+4*m*m-m, "second moment"
    assert g[-1]==4*B and sum(g[-1]-v for v in g[1:])==4*C-2*B, "missing primitive mass"
    assert B<=m*A and (m<1000 or 100*C>=114*m*m*A)
    return h, f, g


def brackets(n, d, last):
    # Outward intervals for sqrt(n) P(U=u), over the central atom
    # and every retained positive atom. Use Wallis only to start.
    plo, phi = pi_bounds()
    r = n%2
    assert d%2==r and d+2*last<=n
    lo = scaled_sqrt(2*n/((n+r+1)*phi))
    hi = scaled_sqrt(2*n/((n+r)*plo))+1
    assert Q(lo,SCALE)>=Q(".795") and Q(hi,SCALE)<=Q(".8")
    keep = []
    cen = [0, 0]
    for u in range(r, d+2*last+1, 2):
        if u<=d:
            cen[0] += (1 if u==0 else 2)*lo
            cen[1] += (1 if u==0 else 2)*hi
        else:
            keep.append((2*lo, 2*hi))
        p, q = n-u, n+u+2
        lo = lo*p//q
        hi = (hi*p+q-1)//q
    return cen, keep


def eight(n, d):
    start = isqrt(111**2*n)//1000+1
    last = 2*(start+WIDTHS-1)+1
    cen, keep = brackets(n, d, last)
    H = [0]*(last+1)
    lo_score = hi_score = steps = 0
    for m in range(start, start+WIDTHS):
        h, f, g = profile(m)
        steps += len(h)-1
        lo = hi = 0
        for j in range(len(h)):
            H[j] += h[j]
            if j == 0:
                continue
            # Score/sqrt(n) with the constant tail g_max paid over
            # all masses. Return unused mass, including at grade zero.
            x = n*f[j]+3*(g[-1]-g[j])
            L, U = keep[j-1]
            lo += L*x
            hi += U*x
        lo += 3*g[-1]*cen[0]
        hi += 3*g[-1]*cen[1]
        sq = isqrt(n*SCALE**2)
        lo -= 3*g[-1]*(sq+1)
        hi -= 3*g[-1]*sq
        lo_score += lo
        hi_score += hi
        assert lo > 2*n*n*SCALE*SCORE, "individual binomial score"
    jump = max(abs(x-y) for x,y in zip(H,H[1:]))
    assert 4*jump <= 2*WIDTHS, "eight-width adjacent jump"
    den = WIDTHS*2*n*n*SCALE
    a, b = Q(lo_score,den), Q(hi_score,den)
    assert SCORE < a <= b and b-a < Q(1,10**10), "large-n score enclosure"
    return steps, a, b


def spectral():
    count = 0
    for n in range(1, 70):
        for d in range(1 + (n+1)%2, n+1, 2):
            # Use a different nonmonotone sequence at every pair (n,d).
            h = [Q((13*j*j + 23*n*j + 17*d)%41-20, 20) for j in range(n+1)]
            F = [Q(0)]
            for a,b in zip(h,h[1:]):
                F.append(F[-1]+a+b)
            lhs = Q(0)
            for j in range(n+1):
                k = max(0,abs(n-2*j)-d)
                lhs += comb(n,j)*(n*h[k//2] - (k+d)*F[k//2])
            S = n*sum(comb(n-1,i) for i in range(n) if abs(n-1-2*i)<d)
            assert lhs == 2*S*h[0], "exact scalar spectral identity"
            count += 1
    return count


def small_checks():
    # Direct distribution sums exercising padding and atom multiplicities.
    count = 0
    for n in range(1, 330):
        m = min(n, isqrt(n))
        for d in range(1, m+1):
            N = n + (n-d)%2
            H = 1<<N
            cut = (N-d)//2
            t = Q(sum((N-d-2*j)*comb(N,j) for j in range(cut)), H)
            beta = Q(sum((N-2*j)*comb(N,j) for j in range((N+1)//2)), H)
            S = Q(2*N*sum(comb(N-1,j) for j in range(N) if abs(N-1-2*j)<d), H)
            assert S<=2*d*beta and 3*(beta-t)>=max(Q("1.5"),Q(".9")*d)
            assert (S+3*d*t)**2 <= TARGET**2*d*d*n, "small-dimension padding fails"
            count += 1
    return count


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    low, high=check_claim()
    print("exact-coefficient enclosure", f"[{float(low):.15f}, {float(high):.15f}] (display rounded)")
    print("rational coefficient", TARGET, "margin in squared contradiction", SCORE*SCORE/GAIN-COST*COST)
    matrix_costs()
    section_six()
    print("slot checks", slots())
    for i in range(1, 130):
        profile(i)
    total = 0
    for n,d in ((40000**2, 2),(40000**2, 36),(40000**2+1,1),(40000**2+1,35),
                (40009**2-1,36),(40010**2,36),(50000**2-1,43),(12345678901,99)):
        k, l, u = eight(n,d)
        total += k
        print(n,d,"score/Gamma (rounded)",round(float(l),9), round(float(u),9))
    print("large-dimension profile steps", total)
    print("spectral laws", spectral(), "padding checks", small_checks())
