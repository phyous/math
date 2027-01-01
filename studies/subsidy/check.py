"""Finite checks for welfare with limited subsidies. Only the standard library."""
from decimal import Decimal as D, localcontext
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



def sampling(b):
    # b = log(2+log R), shared by the finite and asymptotic tests.
    one = b**0
    return min(one/2, b**(-one/2))


def interval():
    """Numerically check strict and weak score thresholds on both sides of a tie."""
    count = 0
    for R in (1, 2, 11, 100, 10**20, 10**100):
        p = sampling(log(2+log(R)))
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


def price_ratio(z):
    """Return A(exp(z)) without forming exp(z). Decimal equation (3)."""
    b = (2+z).ln()
    p = sampling(b)
    # y = beta*b/(z*p). This root check works far beyond float range.
    def balance(y):
        beta = y*z*p/b
        r = beta.ln()
        return (beta*(r-1)+1)*(1-p) - p*(z+r)
    lo, hi = D("0.01"), D(10)
    assert balance(lo) < 0 < balance(hi), "coefficient bracket for the price window"
    for _ in range(80):
        mid = (lo+hi)/2
        if balance(mid) < 0:
            lo = mid
        else:
            hi = mid
    return hi*z/b


def g_from_log(y):
    """Input log(1+x)."""
    return 1 + y/(2+y).ln()


def upper(n_log, r_log, R_log, cap_constant):
    U = g_from_log((1+n_log).ln())
    V = g_from_log(r_log)  # log(1+r) - log r < 1/r
    t = min(D(1)/4, (U/V).sqrt()+1/V.sqrt().sqrt())
    high = price_ratio(R_log)/(1-2*t)
    low = cap_constant*U/t
    return (max(high, low)+4*(1+1/t)/t)/(1-t), V


def lower_terms(q, r_log):
    # Leading terms of (5),(7),(8),(10), omitting the source's o(1).
    # Each row has its own fixed q,epsilon,J,nu. The clock input
    # is not known uniformly when these parameters vary.
    a = epsilon = nu = 1/q
    J = q*(q+1)
    eta = max(epsilon, (1+epsilon)/(J*a))
    C0 = 2*J*(1+epsilon)/(epsilon*(1-a))
    Rq = (a.exp()-1+a*a)/(a*(1-a))
    # Omitting floor changes L by < 1, negligible at these scales.
    L = (1-nu)*r_log/r_log.ln()
    m_log = 3*L.ln()+L*(L.ln()+5*q.ln())
    # log of C0*L*theta*(1+Lambda), which must be small even
    # after accounting for large fixed q and many positive tiers.
    penalty_log = (C0*(L-1)).ln()+m_log-r_log
    assert penalty_log < -10*q.ln(), "projection did not suppress the transfer term"
    return L/((1+epsilon)*(1+eta)*Rq+q**-10)


def rates():
    """Finite diagnostics, not an effective threshold or a proof of a limit.

    n=2^(2^k), 1+Lambda=n^alpha. At these scales log(1+r) and log r
    agree to the displayed precision, as do log R and log r + log 8
    for alpha>0. The logarithm of n is retained, not rounded to infinity.
    Compare the two constructions with the claimed leading term. Varying
    the unspecified fixed constant C tests its effect on (4).
    """
    with localcontext() as ctx:
        ctx.prec = 65
        ctx.Emax = 999999999
        ctx.Emin = -ctx.Emax
        leading = D(1)
        count = 0
        for j in (128, 512, 2048, 8192):
            q = D(j)
            n_log = D(2)**(12*j*j)*D(2).ln()
            norm = n_log/n_log.ln()
            smallest, largest = D(2), D(0)
            for alpha in map(D, ("0", ".25", ".5", ".75", ".9375")):
                r_log = n_log-alpha*n_log
                R_log = r_log+D(8 if alpha else 1).ln()
                target = leading*(1-alpha)
                low = lower_terms(q, r_log)/norm
                for C in (1, 10**4):
                    factor, V = upper(n_log, r_log, R_log, C)
                    high = factor/norm
                    assert abs(V/norm/(1-alpha)-1) < 1/q, "funding exponent and the reported leading term disagree"
                    assert high/target < 1+5/q, "price or sample schedule loses the leading constant"
                    assert low/target > 1-10/q, "clock reduction fails to approach the claimed coefficient"
                    assert low <= high, "reversed leading terms at test scale"
                    smallest = min(smallest, low/target)
                    largest = max(largest, high/target)
                    count += 1
            print("fixed q", j, "normalized leading expressions", f"{smallest:.7f}", f"{largest:.7f}")
        return count


def balance():
    """Test the omitted bidder reduction for every three-person down-set.

    Maximal sets suffice. For each profile remove each bidder independently
    of its report. Pay that bidder all receipts of an illustrative feasible
    clipped-price allocation. The fund identity is independent of allocation.
    """
    count = 0
    for blocks in antichains():
        for profile in product((0, 1, 4), repeat=3):
            kept = 0
            for omitted in range(3):
                masks = [b & ~(1 << omitted) for b in blocks]
                kept += welfare(profile, masks)
                served = max(masks, key=lambda b: sum(v for i,v in enumerate(profile) if b >> i & 1))
                pays = [min(v, 2) if served >> i & 1 else 0 for i,v in enumerate(profile)]
                pays[omitted] = -sum(pays)
                assert sum(pays) == 0, "exact redistribution on every seed"
                count += 1
            assert kept >= 2*welfare(profile, blocks), "uniform removal retains the claimed optimum share"
    return count


if __name__ == "__main__":
    print("rate comparisons", rates())
    print("removal and balance checks", balance())
    discrete()
    print("family/subset pairs", projection())
    print("split checks by case", splits())
    print("window checks", interval())
