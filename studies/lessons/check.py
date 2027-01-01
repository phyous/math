"""Local verification by direct Bayesian enumeration, with rational probabilities."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, prod

HALF = Q(1, 2)
BITS = (0, 1)


def votes(p1):
    return (1 - p1, p1)


def coin(beta, state, bit):
    return beta if bit == state else 1 - beta


def binom(p, n, ones):
    return comb(n, ones) * p**ones * (1 - p)**(n - ones)


def judge(p, m, k, visible_ones, tie):
    # State-conditional chance of voting 1, when the common observation
    # consists of two conflicting actions. k hidden votes, plus own signal.
    result = Q(0)
    for r in range(k + 2):
        diff = 2 * (visible_ones + r) - (m + k + 1)
        if diff >= 0:
            result += binom(p, k + 1, r) * (1 if diff > 0 else tie)
    return result


@lru_cache(None)
def panel(beta, d, a, b, m, k, tie):
    # A label observes early votes a,b. If equal, all actions just copy.
    if a == b:
        return {(m * a, a): Q(1)}
    p = coin(beta, d, 1)
    result = {}
    for ones in range(m + 1):
        decision = votes(judge(p, m, k, ones, tie))
        for bit in BITS:
            result[ones, bit] = binom(p, m, ones) * decision[bit]
    assert sum(result.values()) == 1
    assert min(result.values()) > 0
    return result


def histories(beta):
    # Two families share one earlier vote. Thus the labels and the messages
    # can be dependent even given the state.
    for d, a, b, c, f in product(BITS, repeat=5):
        yield (d, a, b, c, f), HALF * prod(coin(beta, d, x) for x in (a,b,c,f))


def action(beta, masses, d, tie):
    # Given unnormalized masses for the observed action vector,
    # integrate out a fresh signal in state d.
    result = Q(0)
    for x in BITS:
        q0, q1 = [masses[t] * coin(beta, t, x) for t in BITS]
        result += coin(beta, d, x) * (tie if q1 == q0 else int(q1 > q0))
    return result


def strict(beta, likelihood, desired):
    return likelihood[desired] * (1-beta) > likelihood[1-desired] * beta


def forcing(beta, g, m, tie):
    # Find all mixed gate reports forcing their judge verdict on their own
    # and in combination with EVERY possible report from another family.
    joint = defaultdict(lambda: [Q(0), Q(0)])
    marginal = defaultdict(lambda: [Q(0), Q(0)])
    for (d, a, b, c, _), mass in histories(beta):
        for w, q in panel(beta, d, a, b, g, g+3, tie).items():
            marginal[w][d] += mass * q
            for s, r in panel(beta, d, b, c, m, m+3, tie).items():
                joint[w, s][d] += mass * q * r
    kept = set()
    for w, dist in marginal.items():
        if 0 < w[0] < g and strict(beta, dist, w[1]):
            if all(strict(beta, joint[w, s], w[1])
                   for s in product(range(m+1), BITS)):
                kept.add(w)
    return kept, len(joint)


def update(beta, m, tie, law, forced):
    # law over state, full early history and current estimate, jointly with
    # ONE fixed gate report. Recompute every leaf and root policy by Bayes.
    likelihoods = [defaultdict(lambda: [Q(0), Q(0)]) for _ in BITS]
    for ((d, a, b, c, f), old), mass in law.items():
        for i, h in enumerate([c, f]):
            for s, p in panel(beta, d, b, h, m, m+3, tie).items():
                likelihoods[i][old, s][d] += mass*p
    parents = defaultdict(Q)
    root_law = defaultdict(lambda: [Q(0), Q(0)])
    for (hist, old), mass in law.items():
        d, a, b, c, f = hist
        probs = []
        for i, h in enumerate([c,f]):
            p1 = sum(p * action(beta, likelihoods[i][old, s], d, tie)
                     for s, p in panel(beta, d, b, h, m, m+3, tie).items())
            if forced is not None:
                assert p1 == forced
            probs.append(votes(p1))
        for u, v in product(BITS, repeat=2):
            z = mass * probs[0][u] * probs[1][v]
            if z:
                parents[hist, u, v] += z
                root_law[u,v][d] += z
    result = defaultdict(Q)
    for (hist, u, v), mass in parents.items():
        p1 = action(beta, root_law[u,v], hist[0], tie)
        if forced is not None:
            assert p1 == forced
        for x, p in enumerate(votes(p1)):
            if p:
                result[hist, x] += mass*p
    assert sum(law.values()) == sum(result.values())
    return result


def tournament(beta, g, m, tie, rounds):
    forced, n = forcing(beta, g, m, tie)
    assert {w[1] for w in forced} == set(BITS)
    gates = defaultdict(dict)
    for hist, mass in histories(beta):
        d, a, b, _, _ = hist
        for w, q in panel(beta, d, a, b, g, g+3, tie).items():
            # Begin with the gate judge, also a function of the gate.
            gates[w][hist, w[1]] = mass*q

    def risk():
        return sum(p for law in gates.values() for (hist, bit), p in law.items()
                   if bit != hist[0])

    initial = risk()
    series = [float(initial)]
    for _ in range(rounds):
        before = risk()
        for w, law in gates.items():
            gates[w] = update(beta, m, tie, law, w[1] if w in forced else None)
        assert risk() <= before
        series.append(float(risk()))
    assert risk() < initial
    if tie == HALF:
        print("error by round", g, series)
    for hist, base in histories(beta):
        d, a, b, _, _ = hist
        if a != b:
            for bit in BITS:
                mass = sum(law.get((hist,bit), 0) for law in gates.values())
                lower = sum(panel(beta, d, a, b, g, g+3, tie)[w]
                            for w in forced if w[1] == bit)
                assert mass >= base * lower > 0
    return n, float(initial), float(risk())

def mesh(beta):
    # Log base r. We use eta = (log r)/2 and verify the confirmation
    # contribution in (0, eta/8) without evaluating logarithms.
    r = beta / (1-beta)
    tested = 0
    for short in (24, 36, 48):
        long = 2 * short + 1
        k = 3 * short + 2
        for ones in range(k+1):
            visible = 2*ones - k
            if abs(visible) <= short+2:
                assert long > abs(visible)+2
            else:
                assert abs(visible) > short+2
            tested += 1
        for hidden in (short, long):
            for tie in (Q(0), HALF, Q(1)):
                flips = next(x for x in range(k+1) if k-2*x < hidden-2)
                a = flips//2
                b = flips-a
                F = []
                for n in (0, a, b, flips):
                    probs = [binom(coin(beta, d, 1), k, k-n)
                             * judge(coin(beta, d, 1), k, hidden, k-n, tie)
                             for d in BITS]
                    # Binomial multiplicity cancels in the likelihood ratio.
                    F.append(probs[1]/probs[0])
                curvature = (F[0]*F[3])/(F[1]*F[2])
                assert 1 < curvature and curvature**16 < r
                tested += 1
    return tested


def figure(beta):
    # Wrong state d=0. Earlier votes are split. The visible list has length
    # g and the judge has g+3 hidden votes in addition to her own signal.
    print("size    judge-error    floor via forced wrong reports")
    for g in (6, 8, 10, 12, 16, 20, 24, 32):
        kept, _ = forcing(beta, g, 3, HALF)
        items = panel(beta, 0, 0, 1, g, g+3, HALF)
        wrong = sum(p for w, p in items.items() if w[1])
        floor = sum(p for w, p in items.items() if w[1] and w in kept)
        print(g, f"{float(wrong):.8f} {float(floor):.8f}")




# Exact asymmetric signals with a common probability denominator.
# Each triple is (denominator, false positives, false negatives).
# Signal 1 has probabilities 5/20 and 16/20 under states 0 and 1.
def base_tree(n, odds):
    # n first movers, plus the Bayesian judge's own signal
    fp = fn = 0
    a, b = odds
    for k in range(n+1):
        weights = (comb(n,k) * 5**k * 15**(n-k),
                   comb(n,k) * 16**k * 4**(n-k))
        for signal in BITS:
            w0 = weights[0] * (5 if signal else 15)
            w1 = weights[1] * (16 if signal else 4)
            choice = a*w1 > b*w0 or (a*w1 == b*w0 and signal)
            if choice:
                fp += w0
            else:
                fn += w1
    return 20**(n+1), fp, fn


def tree_node(triple, odds):
    a, b = odds
    fp = fn = 0
    # Enumerate every profile. Test the implied decisions using both
    # possible private signals, before accumulating the parent errors.
    for obs in product(BITS, repeat=3):
        x = prod(u if z else den-u for (den,u,v), z in zip(triple,obs))
        y = prod(den-v if z else v for (den,u,v), z in zip(triple,obs))
        if sum(obs) >= 2:
            assert 4*a*y > 15*b*x
            fp += x
        else:
            assert 16*a*y < 5*b*x
            fn += y
    return prod(x[0] for x in triple), fp, fn


def precision_sweep(n, odds, last):
    u = base_tree(n, odds)
    v = base_tree((7*n+4)//5, odds)
    w = tree_node((u,u,u),odds)
    tests = 1
    for low, high in ((u,v),(v,w)):
        level = [low,high]
        # Largest ratio tests the log-error variation without logarithms.
        previous = [None,None]
        for k in range(last+1):
            for d in BITS:
                ratios = []
                for left, right in zip(level, level[1:]):
                    num = left[1+d]*right[0]
                    den = right[1+d]*left[0]
                    assert num > den > 0
                    if k:
                        a,b = previous[d]
                        assert num*b < den*a
                    if not ratios or num*ratios[1] > den*ratios[0]:
                        ratios = [num,den]
                previous[d] = ratios
            if k < last:
                new = []
                for j in range(3**(k+1)+1):
                    subs = tuple(level[(j+i)//3] for i in range(3))
                    new.append(tree_node(subs, odds))
                    tests += 1
                level = new
    return tests


def interpolation():
    cases = 0
    for odds in ((5,16), (1,1), (15,4)):
        cases += precision_sweep(100, odds, 3)
    return cases


if __name__ == "__main__":
    beta = Q(2,3)
    figure(beta)
    count = 0
    for g in (8, 12):
        for tie in (Q(0), HALF, Q(1)):
            pairs, start, end = tournament(beta,g,3,tie,3)
            count += pairs
            print("gate", g, "tie", tie, "start", start, "final", end)
    print(count, "joint gate and report tests")
    print(sum(mesh(b) for b in (Q(3,5), beta, Q(3,4))), "mesh tests")
    print(interpolation(), "asymmetric majority nodes")
