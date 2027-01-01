"""Exact arithmetic behind the disorder bounds. Run with python3 check.py.

Input (3) is imported as stated. No trial or thermal traces are regenerated
here. Every inequality uses rational arithmetic. Decimals printed at the end
are diagnostics and are never read back into the checks.
"""

from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

A = F("1e-5")
FIELD = F("4e-5")
GAP = F(".10")
BETA = F("134.4")
T = F("1e-6")
X = F(".01") * T
D = F(".88") / F(".99")
CLEAN = F("9.2e-16")
TAIL = F("5.5e-10")
BOND_N = 14
FIELD_N = 162


def exp_hi(x):
    assert 0 <= x <= 20
    t = s = F(1)
    for i in range(1, 112):
        t *= x / i
        s += t
    # All following ratios are < 1/2.
    return F(int((s + t)*10**24)+1, 10**24)


def doubled(y):
    return y*y/(2*(1-y)**2)


def relative(y):
    return y/(2*(1-y)**2)


def rounded(x, center, unit):
    return abs(x-F(center)) < F(unit)/2


def clean():
    p, q = F(".00338"), F(".0000501")
    data = [
        (".00002343", "7.6431e-9"),
        ("1.099e-9", "1.343e-16"),
        ("2.412e-18", "3.669e-32"),
    ]
    for j, (pmax, qmax) in enumerate(data):
        oldq = q
        p = doubled(1-(1-p)**2*(1-q))
        q = doubled(1-(1-q)**2*(1-p))
        assert p < F(pmax) and q < F(qmax), "coupled clean recurrence"
        alpha = F(3510,528)

# Recurrence checks continued.
        if j == 1:
            assert relative(p) < TAIL
            h = 2*oldq + 3*p
            assert h < F("1.86e-8") and doubled(h) < CLEAN
        if j == 2:
            assert alpha*oldq + (1+alpha)*p < CLEAN
    assert 4*F("33.6") == BETA
    assert TAIL < F("1e-9")
    assert 264 <= 2*BOND_N*12 <= 18*BOND_N*13 <= 3510
    assert 264 <= 2*FIELD_N <= 18*FIELD_N <= 3510
    h = 2*relative(CLEAN)
    loss = 2*BETA*18*BOND_N*22*A
    assert h*exp_hi(loss) < F("2.73e-9") < X, "bond purity at maximal length"
    assert F(".48")*exp_hi(0) < F(".004")*exp_lo_66()
    fieldloss = F("1.004")*BETA*18*FIELD_N*FIELD
    assert h*exp_hi(fieldloss) < F("6.30e-9") < X, "field purity at maximal length"
    assert F(".266")-2*FIELD*336 > GAP
    return h*exp_hi(loss), h*exp_hi(fieldloss)


def exp_lo_66():
    s = t = F(1)
    for i in range(1, 60):
        t *= F(".074")*66/i
        s += t
    return s


def abs_trace_22(a, b, c):
    """Trace of the even power of a real symmetric 2-by-2 matrix."""
    old, now = F(2), a+c
    for i in range(2,23):
        old, now = now, (a+c)*now-(a*c-b*b)*old
    return now

def products(n, u, v, a, b, w, theta, g, radius):
    p = 2*n
    assert n % 2 == 0, "all new lengths split into three old lengths"
    assert (u*v)**p + v**(2*p)/2 < w**p, "exterior product norm"
    assert a-b*theta > g and b+v*theta < theta*g, "invariant cone"
    tail = (w/g**2)**n
    assert tail < radius and radius**2 < X
    assert theta+radius < F(".231")
    assert 1-2*F(".231")**2 > F(".89") > D
    return tail


def spatial():
    e = F(1)+F("1e-9")
    u = exp_hi(13*A*BETA)
    v = exp_hi(9*A*BETA)-1
    h, b, c = map(F, (".018",".113",".013"))
    assert (u-1)**22*e < h**22 and (u*v)**22*e < c**22
    assert u**22*v**11*e < b**22, "off-diagonal insertion count"
    assert TAIL < F(".38")**22
    bound = F("1.031")
    assert bound > 1+h and (bound-1-h)*(bound-c)>b*b
    assert abs_trace_22(h+F(".38"),b,c) < F(".429")**22
    assert h*h + b*b < F(".115")**2
    r = products(BOND_N,bound,F(".429"),1-h,F(".115"),F(".443"),
                 F(".23"),F(".955"),F("4.1e-5"))
    assert rounded(r,".000040696566","1e-12"), "rounded 14-cell tail"
    h = F(".0055")
    assert (exp_hi(BETA*FIELD)-1)**264*e < h**264
    assert TAIL < F(".9225")**264 and F(".9225")+h == F(".928")

# Single-spin product. Keep the cone gain separate from the diagonal bound.
    s = products(FIELD_N,1+h,F(".928"),1-h,h,F(".9332"),
                 F(".09"),F(".994"),F("9.7e-5"))
    assert rounded(s,".000096098749","1e-12"), "rounded 162-cell tail"
    return r, s


def induction():
    # All monotone ratios are largest at t=1 by (14).
    assert F(".001")**2 == T and F(".001") < F(".88")**12
    x, d, y = X, D, F(".0001")
    assert y*y == x and y*y*100*x == F(".01")*T*T
    assert D == F(8,9)
    assert relative(5*x) < 4*x
    assert 13*x < (1-F(".999")**2)*d**4
    assert (1+2*y)**3-1 < (F(".999")**2-F(".99"))*d**4
    assert 2**6*(1+2*x)**3 < (10*F(".99")**2)**2
    assert y/d**8 < 1
    assert 6*y/F(".99") < F(".009")*d**6
    ratio = 10*y/d**12  # s/(x d^4)
    z = ratio*x/F(".99")**2
    assert 18*z < F("1e-6")
    # Relative error (1+z)^k-1 <= kz/(1-kz), then -log(1-u)<=u/(1-u).
    assert 1/(1-36*z) < 2
    assert 2*z < F(".5") and 2/(1-2*z) < F("2.001")
    assert (2+3*ratio*x) < 3*F(".99")**2
    assert 1/(2*(1-x)) < F(".501")
    assert 18*(F(".501")+9*ratio)<11, "whole cyclic log cost"
    assert doubled(11*x) < 100*x*x

# Gap from the second-largest weight.
    assert relative(x) < T
    assert exp_hi(BETA*GAP) * T < 1, "gap versus scale exponent"


def split():
    # Exact Weyl basis, including the dimension D=729 six-spin cut.
    # Every phase is an exponent modulo d. Only one split value of d
    # is needed for checking the algebra, but verify all exponents.
    for k in range(1,7):
        d=3**k
        assert len({(2*r)%d for r in range(d)}) == d
        # Set j-r = x by translation. Pair exponents cancel on reflection.
        for x in range(d):
            assert (-(-x % d))%d == x
            for s in range(d):
                assert (s*x+s*(-x%d))%d == 0
    for r in range(2,14):
        cost = sum(9**min(i,r-i) for i in range(1,r))
        a = min(A,9*A/cost)
        assert a*cost <= 9*A and 13*a <= 13*A


if __name__ == "__main__":
    split()
    induction()
    x,y = clean()
    r,s = spatial()
    print("Clean update, corner norms, reflection exponents and scale arithmetic pass.")
    print("Physical upper estimates",float(x),float(y))
    print("Tail expressions at 14 and 162",float(r),float(s))
