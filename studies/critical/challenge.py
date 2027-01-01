"""Independent high-dimensional obstacles to an overoptimistic query bound.

The constants used in the games and in this check come from the same
parameters() in check.py. supports.py retains the separate geometric tests.
"""
from fractions import Fraction as F
from math import ceil, log, log1p, sqrt
from check import parameters


def cube(m):
    # On the 2^m sign vectors divided by sqrt(m), squared Euclidean
    # distance is 4 times Hamming distance divided by m.
    assert m % 8 == 0
    r = 1 - F(1, 2*m)
    d, g, eta, p = parameters(m, r, F(1, 2))
    assert d == m and 0 < p < 1
    # For a query, let A and B be points strictly forced to opposite
    # replies (allowing either convention on a tie). Their distances
    # are at least 2*delta. Rounding up gives at least m/2 differing bits.
    assert ceil(m*r*r/2) == m//2
    assert 2*r*r <= 2*r*r*d/m + g
    # Let f be Hamming distance to A on the uniform cube (empty A is
    # trivial). Its coordinate oscillations are <=1. One of A and B
    # lies in a tail at distance >= m/4 from E f. The Doob increments
    # for independent signs are opposite numbers of magnitude <=1/2.
    # Their conditional exponential moments for either sign are at most
    # cosh(1/2) <= exp(1/8). Thus min(P(A),P(B)) <= exp(-m/8).
    assert 1 + 1 + F(1, 2) + F(1, 6) + F(1, 24) > F(8, 3)
    upper = F(3, 8) ** (m//8)
    # The uniform law has variance one, so the separation lemma applies.
    # Also an adversary always deletes the smaller forced set. More than
    # half the original cube contains an antipodal pair (radius >=1).
    # Thus even an adaptive sign tree requires >= 1/(2*upper) queries.
    lower = ceil(1/(2*upper))
    # A rational UPPER estimate of the paper's sufficient query budget.
    # |G| <= (1+2/eta)^m. Bound log(1+|G|) with integer bit lengths.
    lognet = 1 + m * ceil(1+2/eta).bit_length()
    budget = 1 + ceil((m+1)*lognet/p)
    assert budget >= lower, "claimed query budget contradicted by the sign cube"
    assert p <= upper, "two forced heavy sets impossible on the sign cube"
    print("cube dimension",m,"necessary sign queries >=",lower,
          "sufficient bound bit length",budget.bit_length())


def band(log2m):
    # Evaluate the actual directional-band construction in logarithms.
    # m=2^k, t=m^(-1/8), so mt^2/log(m) grows. The printed comparison
    # is finite. It does not certify the proof for a continuum of ratios.
    m = 2.0**log2m
    r = 0.75
    t = m**(-1/8)
    eta = r**4 / (4096*m*m)
    D = t*r + 2*eta
    s = (1+1/sqrt(log(m)))*t/sqrt(1-t*t)
    L = s*(r-eta) - D*sqrt(1+s*s)
    assert 0 < s and s+1/m <= 0.5
    # On this band, ||U_b-U_s|| <= 2/m. The support and the
    # data projection each incur that distance once.
    assert L/2 > 2*sqrt(2/m)+4/m
    # Factor out the 1/m correction so it cannot be lost next to s.
    halfexp = (m-3)/2
    band_top = log1p(-s*s)+log1p(-(2*s/m+1/(m*m))/(1-s*s))
    logbeta = -log(2*m) + halfexp*band_top
    # Normalizing constant <= m by integrating on [-1/m,1/m].
    # The band has length 1/m and density largest at its left end.
    assert logbeta <= halfexp*log1p(-s*s), "band probability exceeds the spherical density bound"
    logp = 2*log(r-eta) + log(L/32) + logbeta + log(eta/3)
    lognet = log(2) + m*log1p(2/eta)
    logbudget = log(3.0) + log(m+1) + log(lognet) - logp
    # Leading spherical-cap costs at t and sqrt(2)t.
    basic = -0.5*log1p(-t*t)/(t*t)
    fixed = -0.5*log1p(-2*t*t)/(t*t)
    ratio = logbudget/(m*t*t)
    assert basic < ratio < fixed, "finite band upper rate failed"
    print("log2 dimension",log2m,"scaled finite band budget",ratio,
          "leading fixed and lower rates",fixed,basic)
    return ratio


if __name__ == "__main__":
    for m in (512, 1024, 2048):
        cube(m)
    values = [band(k) for k in (32, 64, 128, 256)]
    assert all(a > b for a,b in zip(values,values[1:])) and values[-1] < 0.58
