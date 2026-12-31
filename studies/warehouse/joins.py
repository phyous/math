"""Enumerate triple joins on three hubs, with idle selected hubs permitted."""

from itertools import product
from collections import defaultdict


# Four-vertex bags meeting at hubs 0,1,2. A child has one private leaf
# t attached to all three hubs. At the top join, all remaining hubs
# must merge to the depot, and all degree parities must vanish.
def label(M, selection, T):
    if sum(M[:3]) % 2:
        return
    values = list(M[:3])
    values[T] += M[3]
    values[(T + 1) % 3] += M[3]
    touched = sum(1 << i for i, v in enumerate(values) if v)
    if touched & ~selection:
        return
    par = sum(1 << i for i, v in enumerate(values) if v % 2)
    # Child must forget its leaf if used. Partition among hubs is
    # singleton except for one possible nontrivial class on three hubs.
    star = sum(1 << i for i, v in enumerate(M[:3]) if v)
    merge = star if star.bit_count() > 1 else 0
    if M[3]:
        merge |= (1 << T) | (1 << ((T + 1) % 3))
    return par, merge


def join(selection, labels):
    conn = 1
    for _ in range(3):
        for par, t in labels:
            if t & conn:
                conn |= t
    return conn == selection and labels[0][0] ^ labels[1][0] ^ labels[2][0] == 0


def euler(P):
    degree = [0] * 6
    adj = [set() for _ in degree]
    for t, M in enumerate(P, 3):
        i = t - 3
        j = (i + 1) % 3
        degree[i] += M[3]
        degree[j] += M[3]
        if M[3]:
            adj[i].add(j)
            adj[j].add(i)
        for i, v in enumerate(M[:3]):
            degree[i] += v
            degree[t] += v
            if v:
                adj[i].add(t)
                adj[t].add(i)
    if any(x % 2 for x in degree):
        return
    seen = {0}
    queue = [0]
    for i in queue:
        for j in adj[i]:
            if j not in seen:
                seen.add(j)
                queue.append(j)
    if any(v and i not in seen for i, v in enumerate(degree)):
        return
    return sum(1 << i for i in seen)


def add(P, j, M, k):
    Q = list(P)
    Q[j] = tuple(a + k * b for a, b in zip(P[j], M))
    return Q


expected = {r: euler(r) for r in product(product(range(3), repeat=4), repeat=3)}
expected = {r: z for r, z in expected.items() if z}
found = {}
total = idle = extra = fail = double = 0
for chosen in [1, 3, 5, 7]:
    variants = [defaultdict(list) for i in range(3)]
    for i in range(3):
        for M in product(range(3), repeat=4):
            k = label(M, chosen, i)
            if k is not None:
                variants[i][k].append(M)
    for ls in product(*variants):
        if not join(chosen, ls):
            continue
        poly = [variants[i][z] for i, z in enumerate(ls)]
        for P in product(*poly):
            used = chosen + sum(1 << (i + 3) for i, M in enumerate(P) if sum(M[:3]))
            assert euler(P) == used, (P, chosen, ls)
            assert P not in found
            found[P] = used
            total += 1
            if any(
                chosen & (1 << h) and not M[h] and (not M[3] or h not in (idx, (idx + 1) % 3))
                for idx, M in enumerate(P)
                for h in (1, 2)
            ):
                idle += 1
            for j, possible in enumerate(poly):
                for M in possible:
                    if M == P[j]:
                        continue
                    extra += 1
                    sub = list(P)
                    sub[j] = M
                    u = euler(sub)
                    assert u
                    assert euler(add(P, j, M, 2)) == used | u
                    if not euler(add(P, j, M, 1)):
                        fail += 1
                    for j2 in range(j + 1, 3):
                        for M2 in poly[j2]:
                            if M2 == P[j2]:
                                continue
                            sub[j2] = M2
                            assert euler(add(add(P, j, M, 2), j2, M2, 2)) == used | euler(sub)
                            double += 1
                            sub[j2] = P[j2]
assert expected == found
print(
    "K33 + triangle exact routes, idle, single substitutions, parity failures, double substitutions:",
    total,
    idle,
    extra,
    fail,
    double,
)
