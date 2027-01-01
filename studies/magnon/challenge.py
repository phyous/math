"""Exact heat-series comparisons of a directed hop at small volume."""
from itertools import product
from math import comb, prod


def matrix(states, fill=0):
    return [[fill for _ in states] for _ in states]


def mul(a, b):
    bt = list(zip(*b))
    return [[sum(x*y for x, y in zip(u, v)) for v in bt] for u in a]


def lin(a, b, factor):
    return [[x+factor*y for x, y in zip(u, v)] for u, v in zip(a, b)]


DELETE = 1
SIGN = -1


def check(n, s, weight):
    # Open interval, 2H in the Marshall basis, J1=1.
    # Normalize the vectors at occupation m by dividing by sqrt(C(2s,m)).
    # In integral coordinates the raising coefficient is 2s-m and lowering is m.
    d = 2*s
    states = [i for i in product(range(d+1), repeat=n) if sum(i) == s*n+weight]
    size = len(states)
    weights = [prod(comb(d, a) for a in u) for u in states]
    ident, h, v = (matrix(states) for _ in range(3))
    for i, u in enumerate(states):
        ident[i][i] = 1
        for a in range(n-1):
            h[i][i] += 2*(u[a]-s)*(u[a+1]-s)
            for x, y in ((a, a+1), (a+1, a)):
                if u[x] == d or u[y] == 0:
                    continue
                w = list(u)
                w[x] += 1
                w[y] -= 1
                j = states.index(tuple(w))
                h[j][i] += SIGN*(d-u[x])*u[y]
                if x == 0 and (u[0], u[1]) == (s, s):
                    v[j][i] = DELETE
    assert any(map(any, v)) and v != list(map(list, zip(*v))), "directed perturbation"

    for i in range(size):
        for j in range(size):
            assert weights[i]*h[j][i] == weights[j]*h[i][j], "spin basis normalization"
    shift = 2*n*s*s
    a = lin(h, ident, -shift)
    p = lin(matrix(states), a, -1)
    q = lin(p, v, -1)
    assert all(0 <= q[i][j] <= p[i][j] for i in range(size)
               for j in range(size)), "positive heat domination"
    # A common scalar shift vanishes in exp[-t(H+V)] exp[tH].
    # Compare the direct Leibniz expansion and the evolution equation
    # G' = G H - (H+V)G. Use unscaled derivatives at zero.
    left, right = [ident], [ident]
    jet, thermal = ident, ident
    hv = lin(h, v, 1)
    for r in range(1, 11):
        left.append(mul(q, left[-1]))
        right.append(mul(a, right[-1]))
        thermal = mul(p, thermal)
        assert all(0 <= x <= y for u0, u1 in zip(left[-1], thermal)
                   for x, y in zip(u0, u1)), "thermal series order"
        jet = lin(mul(jet, h), mul(hv, jet), -1)
        total = matrix(states)
        for i in range(r+1):
            total = lin(total, mul(left[i], right[r-i]), comb(r, i))
        assert jet == total, "signed heat cancellation"
        if r == 1:
            assert jet == lin(matrix(states), v, -1), "directed coefficient"
    return 10*size*size


print(sum(check(n,s,m) for n,s in ((4,1),(3,2)) for m in (0,1)),
      "integer coefficient comparisons through degree 10")
