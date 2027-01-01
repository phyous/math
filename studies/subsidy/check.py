"""Finite checks for welfare with limited subsidies. Only the standard library."""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations, product
from math import log, prod


def welfare(profile, blocks):
    return max(sum(v for i, v in enumerate(profile) if b >> i & 1) for b in blocks)


@lru_cache(None)
def opt(n, blocks, V, P):
    return sum(prod(P[i] for i in ids)*welfare([V[k] for k in ids], blocks)
               for ids in product(range(len(V)), repeat=n))


@lru_cache(None)
def clock(n, blocks, V, P):
    """Every adaptive ascending policy is covered.

    Index k denotes a bidder known to have value at least V[k].
    Testing in increasing adjacent steps loses no information or bidder
    relative to a larger price jump.  An exited bidder has index h.
    """
    h = len(V)
    means = [sum(x*p for x, p in zip(V[k:], P[k:]))/sum(P[k:])
             for k in range(h)] + [Q(0)]
    @lru_cache(None)
    def solve(state):
        best = welfare([means[j] for j in state], blocks)
        for i, k in enumerate(state):
            if k+1 >= h:
                continue
            pr = P[k] / sum(P[k:])
            lose = solve(state[:i]+(h,)+state[i+1:])
            keep = solve(state[:i]+(k+1,)+state[i+1:])
            best = max(best, pr*lose + (1-pr)*keep)
        return best
    return solve((0,)*n)


def discrete():
    V = (1, 3)
    family = (3, 4)
    for k in range(1, 100):
        p = Q(k, 100)
        P = (1-p, p)
        f = opt(3, family, V, P)
        w = clock(3, family, V, P)
        assert f-w == p*(1-p)*min(p, 1-p)
        if k % 10 == 0:
            print("three bidders", p, "opt", f, "clock", w, "gap", f-w)
    for x, y, z in product(V, repeat=3):
        choice = x > 1 or y > 1 or z <= 1
        assert (x+y if choice else z) == max(x+y, z)


def antichains():
    """All nontrivial maximal-set descriptions on three labeled bidders."""
    for count in range(1, 4):
        for blocks in combinations(range(1, 8), count):
            if all((x & y) not in (x, y) for x, y in combinations(blocks, 2)):
                yield blocks


def projection():
    V = (1, 4)
    P = (Q(4, 5), Q(1, 5))
    p = Q(1, 4)
    jitter = Q(1, 8)
    V1 = (0, 1, 1+jitter, 4, 4*(1+jitter))
    P1 = (1-p,) + tuple(p*v/2 for v in P for _ in range(2))
    count = 0
    for blocks in antichains():
        f = opt(3, blocks, V, P)
        w = clock(3, blocks, V, P)
        agg = [Q(0), Q(0)]
        for s in range(8):
            projected = tuple(sorted(set(b & s for b in blocks)))
            size = s.bit_count()
            prob = p**size*(1-p)**(3-size)
            f1 = opt(3, projected, V, P)
            w1 = clock(3, projected, V, P)
            assert w1 <= w and w1 <= f1 <= f
            agg[0] += prob*f1
            agg[1] += prob*w1
            count += 1
        assert agg[0] >= p*f
        f1 = opt(3, blocks, V1, P1)
        w1 = clock(3, blocks, V1, P1)
        assert agg[0] <= f1 <= (1+jitter)*agg[0]
        assert agg[1] <= w1 <= (1+jitter)*agg[1]
    return count


def splits():
    """All thresholds against fixed opponents, including thresholds above support.

    The winner price s and minimal common loser transfer are the least
    favorable schedule for the subsidy charge at an informative split.
    """
    checked = [0, 0, 0]
    for q, L, J, epsilon in product((8, 11), (2, 4), (2, 17, 43), (Q(1, 4),)):
        a = Q(1, q)
        M = L*q**4
        rho = a/M
        tier = [(Q(1, M**j), rho**(L-j)*(1-rho if j else 1))
                for j in range(L, -1, -1)]
        theta = Q(1, 10**6)
        eta = max(epsilon, (1+epsilon)/(a*J))
        C = 2*J*(1+epsilon)/(epsilon*(1-a))
        xs = [(Q(0), 1-theta)]
        for x, mass in tier:
            xs.extend((x*(1+epsilon*k/J), mass*theta/J) for k in range(J))
        v, p = zip(*xs)
        n = len(v)
        assert sum(p) == 1 and list(v) == sorted(v)
        probability = [Q(0)]*(n+1)
        gain = [Q(0)]*(n+1)
        for k in reversed(range(n)):
            probability[k] = probability[k+1]+p[k]
            gain[k] = gain[k+1]+p[k]*v[k]
        for start in range(n):
            s = v[start]
            ask = start if s >= 1 else start+1
            for win in range(start, n+1):
                actual = gain[ask]*probability[max(ask, win)]/probability[ask]
                virtual = gain[win]
                compensation = max(Q(0), v[win-1]-s) if win else Q(0)
                if s >= 1:
                    assert virtual <= (1+epsilon)*actual
                    checked[0] += 1
                elif win <= ask:
                    assert virtual <= (1+eta)*actual
                    checked[1] += 1
                else:
                    assert virtual <= C*theta*(1-theta)*compensation
                    checked[2] += 1
                assert virtual <= (1+eta)*actual + C*theta*compensation*(1-probability[win])
    return checked



def interval():
    """Numerically check strict and weak score thresholds on both sides of a tie."""
    count = 0
    for R in (1, 2, 11, 100, 10**20, 10**100):
        p = min(.5, log(2+log(R))**(-.5))
        lo, hi = 1., 1e6
        for _ in range(90):
            beta = (lo+hi)/2
            if beta*log(beta)-beta+1 < p/(1-p)*log(R*beta):
                lo = beta
            else:
                hi = beta
        for v in (1, R**.5, R):
            for t in (0, 1/beta, v/beta, .99*v/beta, 1.01*v/beta, v, 1.01*v):
                for strict in (True, False):
                    lower = min(v, max(t, 1/beta))
                    surplus = (1-p)*(v*log(v/lower)-(v-lower))/log(R*beta)
                    loss = p*v/beta if (t < v/beta if strict else t <= v/beta) else 0
                    assert surplus >= loss-1e-11*v
                    count += 1
    return count


if __name__ == "__main__":
    discrete()
    print("family/subset pairs", projection())
    print("split checks by case", splits())
    print("window checks", interval())
