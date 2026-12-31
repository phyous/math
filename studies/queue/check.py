"""Exact forecast-prefix policy against exhaustive offline schedules."""

from functools import cache
from itertools import combinations, product


def indexed(stream):
    return tuple(tuple((v, t, j) for j, v in enumerate(batch)) for t, batch in enumerate(stream))


@cache
def optimum(capacity, packets, prior=()):
    """Independent transition DP. Try every legal ordered subqueue."""
    if not packets:
        return 0, ()
    candidates = prior + packets[0]
    best = (0, ())
    for k in range(1, min(capacity, len(candidates)) + 1):
        for keep in combinations(candidates, k):
            reward, rest = optimum(capacity, packets[1:], keep[1:])
            best = max(best, (keep[0][0] + reward, (keep[0],) + rest))
    return best if candidates else optimum(capacity, packets[1:])


def schedule(capacity, stream):
    return optimum(capacity, indexed(stream))


@cache
def phase(c, buf, batch, plan, trust):
    """Only one packet at a time is considered. Protect a plan at ties."""
    for p in batch:
        buf += (p,)
        if len(buf) > c:
            weakest = min(range(len(buf)), key=lambda j: (buf[j][0], buf[j] in plan, j))
            buf = buf[:weakest] + buf[weakest + 1 :]
    if trust:
        buf = tuple(p for p in buf if p in plan)
    if not buf:
        return 0, ()
    return buf[0][0], buf[1:]


def run(cap, actual, forecast, flush):
    """At the first mismatch we keep the top packets from the entire slot."""
    value = 0
    plan = forecast[1]
    predicted = forecast[0]
    keep = ()
    matching = True
    for t, arr in enumerate(actual):
        matching = matching and arr == predicted[t]
        c = cap if flush else min(cap, len(actual) - t)
        # Prioritize plan ties even after mismatch. This can be computed from packet indices.
        reward, keep = phase(c, keep, arr, plan, matching)
        value += reward
    return value


def sweep(B, flush):
    alphabet = ((), (1,), (3,), (1, 3), (3, 1), (1, 1, 3), (3, 3, 3), (3, 1, 3))
    cases = []
    for core in product(alphabet, repeat=3):
        packets = indexed(core + ((),) * B if flush else core)
        o, s = optimum(B, packets)
        cases.append((packets, s, o))
    worst = (0, 1)
    tests = 0
    for packets, s, o in cases:
        for forecast in cases:
            a = run(B, packets, forecast, flush)
            if forecast[0] == packets:
                assert a == o
            assert o <= B * a
            r = 2 * B - 1 if flush else 2 * B
            assert B * o <= r * a + (B * B - r) * 3
            if o * worst[1] > a * worst[0]:
                worst = o, a
            tests += 1
    print("B", B, "flushed" if flush else "deadline", tests, "forecast/actual pairs, worst", worst)
    phase.cache_clear()
    optimum.cache_clear()


def witness(B, M):
    """Batch 1 is identical, including packet count, in both futures."""
    head = (M - 2,) * (B - 1) + (M - 1,)
    forecast = (head, (M,) * B) + ((),) * (B - 1)
    actual = (head, (1,) * B) + ((),) * (B - 1)
    opt, s = schedule(B, forecast)
    assert opt == M - 1 + B * M
    # A lower first transmission cannot be repaired in B remaining slots.
    assert (M - 2) + B * M < opt
    opt_actual, _ = schedule(B, actual)
    assert B * M - (2 * B - 1) <= opt_actual
    a = run(B, indexed(actual), (indexed(forecast), s), False)
    assert M - 1 <= a <= M - 1 + B
    assert (B * a - opt_actual) <= B * B + B - 1
    print("Forced first packet, B", B, "actual OPT / earned", opt_actual, "/", a)
    optimum.cache_clear()
    phase.cache_clear()


if __name__ == "__main__":
    for b in (2, 3):
        for f in (True, False):
            sweep(b, f)
    for b in range(2, 8):
        witness(b, 10**6)
