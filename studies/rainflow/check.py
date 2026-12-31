"""Independent four-point, finite-state and knot partition checks."""

from collections import deque
from itertools import pairwise, product
from math import prod
from random import Random


def damage(trace, phi):
    """Reduce actual turning points by the four-point rule."""
    path = []
    for z in trace:
        if path and path[-1] == z:
            continue
        if len(path) > 1 and (path[-1] - path[-2]) * (z - path[-1]) > 0:
            path.pop()
        path.append(z)
    loss = 0
    i = 0
    while i + 3 < len(path):
        a, b, c, d = path[i : i + 4]
        if abs(c - b) <= min(abs(b - a), abs(d - c)):
            loss += 2 * phi[abs(c - b)]
            del path[i + 1 : i + 3]
            i = max(0, i - 2)
        else:
            i += 1
    return loss + sum(phi[abs(a - b)] for a, b in pairwise(path))


def relays(M, steps):
    return [(a, a + d, w) for d, w in steps for a in range(M + 1 - d)]


def flip(q, s, x):
    t = s
    loss = 0
    for j, (a, b, w) in enumerate(q):
        on = bool(s & (1 << j))
        if (on and x <= a) or (not on and x >= b):
            t ^= 1 << j
            loss += w
    return t, loss


def compressed(trace, steps):
    current = [0] * len(steps)
    loss = 0
    for x in trace:
        for i, (d, w) in enumerate(steps):
            y = min(x, max(x - d + 1, current[i]))
            loss += w * abs(y - current[i])
            current[i] = y
    return loss


def packed_step(state, x, M, steps):
    # Decode one digit at a time from the large-range end.
    # No earlier readings or output values are needed.
    next_d = M + 1
    old_h = new_h = 0
    new_state = loss = 0
    scale = 1
    for d, w in reversed(steps):
        base = next_d - d + 1
        state, gap = divmod(state, base)
        old_h += gap
        h = min(x, max(x - d + 1, old_h))
        loss += w * abs(h - old_h)
        assert 0 <= h - new_h < base
        new_state += scale * (h - new_h)
        new_h = h
        next_d = d
        scale *= base
    assert state == 0 and 0 <= new_state < scale
    return new_state, loss


def packed(trace, M, steps):
    state = loss = 0
    for x in trace:
        state, delta = packed_step(state, x, M, steps)
        loss += delta
    return loss


def weights(phi):
    slopes = [0] + [y - x for x, y in pairwise(phi)]
    return [(d, b - a) for d, (a, b) in enumerate(pairwise(slopes), 1) if b != a]


def states(M, steps):
    """Enumerate independent binary relays, strip labels and see if scalar outputs distinguish."""
    q = relays(M, steps)
    todo = deque([0])
    allstates = {0}
    vectors = set()
    while todo:
        s = todo.popleft()
        output = []
        for x in range(M + 1):
            t, y = flip(q, s, x)
            output.append(y)
            if t not in allstates:
                allstates.add(t)
                todo.append(t)
        vectors.add(tuple(output))
    assert len(vectors) == len(allstates)
    return len(vectors)


def runs(M, steps):
    k = [d - 1 for d, _ in steps] + [M]
    return prod(1 + b - a for a, b in pairwise(k))


def check_finite():
    total = 0
    for M in range(1, 9):
        for mask in range(1 << (M - 1)):
            steps = [(1, 1)] + [(d, 1) for d in range(2, M + 1) if mask >> (d - 2) & 1]
            assert states(M, steps) == runs(M, steps)
            total += 1
    print(total, "slope patterns passed reachable-state and one-step separation tests")
    M = 4
    phi = [0, 2, 4, 7, 12]
    steps = weights(phi)
    for t in product(range(M + 1), repeat=7):
        x = (0,) + t
        assert damage(x, phi) == compressed(x, steps)
    print((M + 1) ** 7, "four-point fatigue histories passed including ties and partial cycles")


def passes(a, b, q):
    # q*(x-a)*(b-x) <= x^2 for all integers between a and b.
    # Check the integer maximizer of a concave quadratic.
    x = min(b, max(a, (q * (a + b) + q + 1) // (2 * q + 2)))
    return q * (x - a) * (b - x) <= x * x


def best(M, q):
    count = [1] + [0] * M
    path = [0] * (M + 1)
    for a in range(M):
        start = count[a]
        for b in range(a + 1, M + 1):
            if not passes(a, b, q):
                break
            cost = start * (b - a + 1)
            if not count[b] or count[b] > cost:
                count[b] = cost
                path[b] = a
    points = [M]
    while points[-1]:
        points.append(path[points[-1]])
    return count[M], points[::-1]


def brute(M, q):
    ans = None
    for mask in range(1 << (M - 1)):
        points = [0] + [i for i in range(1, M) if mask >> (i - 1) & 1] + [M]
        valid = True
        cost = 1
        for a, b in pairwise(points):
            for x in range(a, b + 1):
                if q * (x - a) * (b - x) > x * x:
                    valid = False
            cost *= b - a + 1
        if valid and (ans is None or cost < ans):
            ans = cost
    return ans


def test_knot_design():
    for q in (2, 4, 10, 25, 100):
        assert best(13, q)[0] == brute(13, q)
    rng = Random(227)
    for M in (255, 1023, 4095):
        cost, knots = best(M, 100)
        fit = [0] * (M + 1)
        for a, b in pairwise(knots):
            for x in range(a, b + 1):
                fit[x] = (a + b) * x - a * b
                assert 100 * x * x <= 100 * fit[x] <= 101 * x * x
        steps = weights(fit)
        assert runs(M, steps) == cost and len(steps) == len(knots) - 1
        exact = [x * x for x in range(M + 1)]
        assert runs(M, weights(exact)) == 2**M
        for _ in range(60):
            x = [0] + [rng.randrange(M + 1) for _ in range(400)]
            loss = damage(x, fit)
            true = damage(x, exact)
            assert (
                loss == compressed(x, steps) == packed(x, M, steps)
                and 100 * true <= 100 * loss <= 101 * true
            )
        print(
            f"0..{M}: {len(steps)} slope runs, {(cost - 1).bit_length()} persistent bits vs {M} exact"
        )
        if M == 4095:
            print("states", cost)
            print("knots", *knots)


if __name__ == "__main__":
    check_finite()
    test_knot_design()
