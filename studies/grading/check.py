"""Exact checks for the quantitative proof. Use standard Python 3."""
from fractions import Fraction as Q
from math import comb, isqrt

LEAN_GAIN = Q(1, 10**7)
SMOOTH_GAIN = Q(1, 10**6)
ATOMIC = Q(65, 100)
SMOOTH_ATOMIC = Q(74, 100)
SLOPE = Q(-1, 2)
TARGET = Q(19947104021, 10**10)


def slope(j, m):
    return 1 if j < m else SLOPE if j == m else -1 if j < 2*m else 0


def primitive(j, m):
    return 2*j if j < m else 2*m-Q(3,2) if j == m else 4*m-2*j-1 if j < 2*m else 0


def profiles():
    count = 0
    for m in [*range(2, 124), 833, 834, 1701, 4096]:
        f = Q(0)
        s = t = Q(0)
        for j in range(1, 2*m+3):
            f += slope(j, m) + slope(j-1, m)
            assert f == primitive(j, m), "trapezoid primitive disagrees at transition"
            assert 0 <= f <= 2*m and abs(slope(j, m)) <= 1
            s += f
            t += j*f
            count += 1
        assert s == 2*m*m - m - Q(1, 2), "triangular mass"
        assert t == m*s-m*(m-1)//2, "triangular first moment"
        if m < 22:
            continue
        # Average the translates by accumulating the actual differences.
        h = [sum(slope(abs(j-k), m) for k in range(-10, 11))/Q(21)
             for j in range(2*m+13)]
        f = a = b = Q(0)
        for j in range(1, len(h)):
            f += h[j-1] + h[j]
            assert f >= 0 and abs(h[j]-h[j-1]) <= Q(2,21), "smooth profile"
            a += f
            b += j*f
        assert f == 0 and t == b, "smoothing moment retention"
        assert s-a == Q(110,3), "smoothing mass"
    return count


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


def sqrt_up(x):
    return Q(isqrt(x.numerator*10**32//x.denominator)+1,10**16)


def check_constants(smooth):
    gain = SMOOTH_GAIN if smooth else LEAN_GAIN
    error = sqrt_up(gain)
    a = Q(5,2)
    global_error = (sqrt_up(Q(2,3)*(Q(3,2)+4*gain))
                    + sqrt_up(Q(2,9)*a) + Q(14,3)*error)
    lip = Q(1,21) if smooth else Q(3,4)
    local_error = sqrt_up(6*a) + Q(1,2)*sqrt_up(9*a*16)*lip + 2*error
    den = Q(39,10)*global_error + 2*local_error + 6*error
    assert global_error < Q(176,100), "average error coefficient"
    assert local_error < (Q(434,100) if smooth else Q(111,10)), "localized error coefficient"
    assert den < (16 if smooth else 30), "combined error coefficient"
    # Area, location and slope support for every n >= 10000^2.
    r = Q(1,10000)
    assert 2*(Q(1,12)-r)**2 - r/12 - Q(201,2)*r*r >= Q(13,1000)
    assert Q(1,100)+Q(1,3)+20*r <= Q(35,100)
    assert (Q(1,3)+20*r)/6 < Q(1,10)
    assert 1+100*r*r/Q(13,1000) <= Q(1001,1000)
    # Wallis lower at even dimension, or next even in the odd case.
    pi_upper = Q(22,7)
    assert Q(796,1000)**2 * pi_upper * (1+2*r*r) <= 2
    center = Q(796,1000) if smooth else Q(70,100)
    base = SMOOTH_ATOMIC if smooth else ATOMIC
    assert center*(1-Q(35,100)**2/2) >= base, "central atom floor"
    area = (2*base-(Q(1001,1000) if smooth else 1))*Q(13,1000)
    assert area >= (Q(62,10000) if smooth else Q(39,10000)), "spectral test area"
    assert (3*area)**2 > gain*den*den, "claimed subtraction exceeds spectral obstruction"
    return den


def machin():
    def atan(a,n):
        return sum(Q((-1)**j,(2*j+1)*a**(2*j+1)) for j in range(n))
    plo = 16*atan(5,14)-4*atan(239,5)
    phi = 16*atan(5,15)-4*atan(239,4)
    assert Q(314159265358,10**11) < plo < phi < Q(22,7)
    assert 25 < 2*plo*(TARGET+SMOOTH_GAIN)**2, "rational race bound"
    assert 25 > 2*phi*TARGET**2, "no improvement over prior"


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    machin()
    print("profile steps", profiles(), "spectral laws", spectral())
    for smooth in (False, True):
        print("smooth" if smooth else "triangle", "denominator upper", float(check_constants(smooth)))
