"""Exact pair propagation from (14) vs its half-line reduction and (15)."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb

D = 28
ATTRACTION = 1
STEPS = 24


def walks():
    # Walk on unordered pairs with the operator 28-H. No cutoffs.
    states = {(0, 1): 1}
    for degree in range(STEPS+1):
        yield {i: w for (i, j), w in states.items() if j == i+1}
        nxt = defaultdict(int)
        for (i, j), w in states.items():
            if j == i+1:
                nxt[i, j] += w
            else:
                nxt[i+1, j] += w
                nxt[i, j-1] += w
            nxt[i-1, j] += w
            nxt[i, j+1] += w
        states = nxt


def fourier(row, a):
    y = a*a - 2  # 2 cos p where a = 2 cos(p/2)
    t, u = 2, y
    ans = row.get(0, 0)
    for j in range(1, max(map(abs, row), default=0)+1):
        assert row.get(j, 0) == row.get(-j, 0), "left-right symmetry"
        ans += row.get(j, 0)*u
        t, u = u, y*u - t
    return ans


def moments(a):
    # Excursions from distance one. A first return after 2k steps
    # has Catalan(k-1) paths, each of weight a^(2k).
    f = [F(1)]
    for n in range(1, STEPS+1):
        ans = ATTRACTION * f[-1]
        for k in range(1, n//2+1):
            count = comb(2*k-2, k-1)//k
            ans += count * a**(2*k) * f[n-2*k]
        f.append(ans)
    return f

def pole(a):
    # The decaying bulk root at candidate energy solves
    # a*z² - (28-E)*z + a = 0. Use the smaller algebraic root.
    energy = 27 - a*a
    weight = 1 - a*a
    offset = D - energy
    assert offset**2-4*a*a == (1-a*a)**2, "pair energy discriminant"
    decaying = 2*a/(offset+abs(1-a*a))
    at_edge = decaying == 1
    matched = offset == ATTRACTION + a*decaying
    present = a < 1
    assert (matched and not at_edge) == present, "normalizable root"
    if present:
        assert D-2*a-energy == (1-a)**2, "continuum clearance"
        assert weight/(1-decaying**2) == 1, "adjacent-pair residue normalization"
    return present


def main():
    nodes = [F(i, 24) for i in range(49)] + [F(10**12+j, 10**12) for j in (-1, 1)]
    rows = list(walks())
    hits = 0
    for a in nodes:
        for f, row in zip(moments(a), rows, strict=True):
            assert f == fourier(row, a), "adjacent-pair walk moments"
        hits += pole(a)
    assert hits == 25, "dimer count"
    print(f"{len(nodes)*len(rows)} exact moment comparisons, {hits}/{len(nodes)} bound roots")


if __name__ == "__main__":
    main()
