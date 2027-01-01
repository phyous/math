"""Small direct-enumeration controls for common-period event scheduling."""

from itertools import combinations, pairwise, product
from random import Random


def score(T, arcs, phase):
    result = 0
    for i, j, l, u, w in arcs:
        r = l + (phase[j] - phase[i] - l) % T
        if r > u:
            return None
        result += w * r
    return result


def brute(n, T, edges):
    return min(
        (
            q
            for seq in product(range(T), repeat=n - 1)
            if (q := score(T, edges, (0,) + seq)) is not None
        ),
        default=None,
    )


def labels(T, arcs, chain, budgets):
    # Enumerate actual signed endpoint paths. Their interiors must avoid the chain.
    # Grow the induced tree on chain vertices in any rooted order.
    adj = {}
    for i, j, l, u, w in arcs:
        for h in {l % T, u % T}:
            adj.setdefault(i, set()).add((j, h))
            adj.setdefault(j, set()).add((i, (-h) % T))
    end = set(chain)
    deltas = {v: set() for v in chain}

    def extend(origin, node, seen, s):
        for w, h in adj.get(node, ()):
            if w in seen:
                continue
            if w in end:
                if len(seen) <= budgets[w]:
                    deltas[origin].add((w, (s + h) % T))
            elif len(seen) < max(budgets.values()):
                extend(origin, w, seen | {w}, (s + h) % T)

    for v in chain:
        extend(v, v, {v}, 0)
    partial = {((chain[0], 0),)}
    for _ in chain[1:]:
        more = set()
        for s in partial:
            assigned = dict(s)
            for v, value in s:
                for w, h in deltas[v]:
                    if w not in assigned:
                        more.add(tuple(sorted((*s, (w, (value + h) % T)))))
        partial = more
    for s in partial:
        assignment = dict(s)
        yield tuple(assignment[v] for v in chain)


def cover_solve(n, T, arcs, k):
    # Vertices numbered 0,...,k-1 form a cover. Test graphs are connected.
    c = tuple(range(k))
    assert all(i < k or j < k for i, j, *_ in arcs)
    inside = [e for e in arcs if max(e[:2]) < k]
    leaves = {v: [e for e in arcs if v in e[:2]] for v in range(k, n)}
    best = None
    for phase in labels(T, arcs, c, {v: 2 for v in c}):
        value = score(T, inside, phase)
        if value is None:
            continue
        x = dict(enumerate(phase))
        for v, items in leaves.items():
            choices = {
                (x[i] + bound if v == j else x[j] - bound) % T
                for i, j, l, u, _ in items
                for bound in (l, u)
            }
            scores = [z for t in choices if (z := score(T, items, {**x, v: t})) is not None]
            if not scores:
                break
            value += min(scores)
        else:
            best = value if best is None else min(best, value)
    return best


def tree_solve(T, arcs, parent):
    # parent[v] < v, with -1 marking the root at 0.
    chains = []
    for v, p in enumerate(parent):
        chains.append((0,) if p == -1 else (*chains[p], v))
    d = max(map(len, chains))
    assert all(min(i, j) in chains[max(i, j)] for i, j, *_ in arcs)
    tables = {}
    for v in reversed(range(len(parent))):
        chain = chains[v]
        items = [e for e in arcs if max(e[:2]) == v]
        children = [w for w, p in enumerate(parent) if p == v]
        table = {}
        budgets = {w: 2 ** (d - j) for j, w in enumerate(chain, 1)}
        for values in labels(T, arcs, chain, budgets):
            phase = dict(zip(chain, values))
            z = score(T, items, phase)
            if z is None or any(values not in tables[w] for w in children):
                continue
            z += sum(tables[w][values] for w in children)
            a = values[:-1]
            table[a] = min(table.get(a, z), z)
        tables[v] = table
    return tables[0].get(())


def graph_checks():
    rng = Random(417)
    count = feasible = 0
    for n in range(2, 6):
        for _ in range(120):
            k = rng.randrange(1, n)
            T = rng.randrange(2, 8)
            parent = [-1] + [min(k - 1, i - 1) for i in range(1, n)]
            if count % 3 == 0:
                parent = [-1] + [rng.randrange(i) for i in range(1, n)]
                k = n - 1
            pairs = [(i, parent[i]) for i in range(1, n)]
            for i in range(1, n):
                j = parent[i]
                while j != -1:
                    if rng.random() < 0.32:
                        pairs.append((i, j))
                    j = parent[j]
            arcs = []
            for i, j in pairs:
                if rng.randrange(2):
                    i, j = j, i
                l = rng.randrange(T)
                arcs.append((i, j, l, l + rng.randrange(T + 2), rng.randrange(5)))
            opt = brute(n, T, arcs)
            assert cover_solve(n, T, arcs, k) == opt
            assert tree_solve(T, arcs, parent) == opt
            feasible += opt is not None
            count += 1
    print(
        count,
        "direct period-grid comparisons for both algorithms.",
        feasible,
        "feasible.",
        count - feasible,
        "infeasible.",
    )


def packed(clauses, blocks):
    # Two variable groups and two clause groups in the tests.
    T = 7 ** len(clauses)
    target = (T - 1) // 2
    choices = []
    for group in blocks:
        vs = set()
        for vals in product([False, True], repeat=len(group)):
            true_literals = {i if x else -i for i, x in zip(group, vals)}
            vs.add(sum(7**j * sum(a in true_literals for a in c) for j, c in enumerate(clauses)))
        choices.append(vs)
    for offset in range(len(blocks)):
        indices = range(offset, len(clauses), len(blocks))
        choices.append(
            {
                sum(7**j * a for j, a in zip(indices, values))
                for values in product(range(3), repeat=len(indices))
            }
        )
    sums = {0}
    for allowed in choices:
        v = sorted(allowed)
        windows = [(v[0], v[-1])] + [(b, a + T) for a, b in pairwise(v)]
        # Test the endpoints and their immediate neighbors, including the wrap.
        for x in {(r + d) % T for r in v for d in [-1, 0, 1]}:
            assert all(l + (x - l) % T <= u for l, u in windows) == (x in allowed)
        sums = {a + b for a in sums for b in allowed if a + b <= target}
    return target in sums


def clauses_check():
    rng = Random(112)
    examples = [[(1, 1, 1), (-1, -1, -1)]]
    for _ in range(100):
        examples.append(
            [tuple(rng.choice((-1, 1)) * rng.randrange(1, 5) for _ in range(3)) for _ in range(6)]
        )
    for j in range(1, 5):
        for k in range(1, 5):
            examples.append([(j, j, j), (-j, k, k), (-k, -k, -k)])
    for plus in (1, -1):
        examples.append([(plus * a, b, c) for a, b, c in product((1, -1), (2, -2), (3, -3))])
    sat = 0
    for clauses in examples:
        yes = any(
            all(any((x > 0) == values[abs(x) - 1] for x in c) for c in clauses)
            for values in product([False, True], repeat=4)
        )
        assert packed(clauses, [(1, 2), (3, 4)]) == yes
        sat += yes
    print(
        "Packed Boolean cases",
        len(examples),
        "satisfiable",
        sat,
        "unsatisfiable",
        len(examples) - sat,
    )
    for T in range(2, 9):
        for k in range(1, T + 1):
            for subset in combinations(range(T), k):
                windows = [(subset[0], subset[-1])] + [(b, a + T) for a, b in pairwise(subset)]
                assert (
                    tuple(x for x in range(T) if all(l + (x - l) % T <= u for l, u in windows))
                    == subset
                )


def tightness():
    # The unique optimum has phase difference 4. Only the upper endpoint
    # of the first interval realizes it, the other interval is slack.
    arcs = [(0,1,0,4,1),(1,0,1,6,2)]
    assert brute(2,7,arcs) == 10
    assert cover_solve(2,7,arcs,2) == 10, "upper-tight cover arc"
    assert tree_solve(7,arcs,[-1,0]) == 10, "upper-tight chain arc"

    # Test the minimal subtree counts by pruning leaves in every
    # increasing rooted tree through seven vertices and every vertex cover.
    cases = 0
    sharp = set()
    for n in range(2,8):
        for parent in product(*(range(i) for i in range(1,n))):
            edges = list(enumerate(parent,1))
            for bits in range(1,2**n):
                cover = {i for i in range(n) if bits >> i & 1}
                if any(u not in cover and v not in cover for u,v in edges):
                    continue
                active = set(range(n))
                while True:
                    degree = dict.fromkeys(active,0)
                    for u,v in edges:
                        if u in active and v in active:
                            degree[u] += 1
                            degree[v] += 1
                    prune = {u for u in active - cover if degree[u] == 1}
                    if not prune:
                        break
                    active -= prune
                k = len(cover)
                size = sum(degree.values())//2
                assert len(active-cover) <= k-1 and size <= 2*k-2, "cover subtree budget"
                if size == 2*k-2:
                    sharp.add(k)
                cases += 1
    assert sharp == {1,2,3,4}
    print(cases,"pruned trees and covers, sharp at", sorted(sharp))


def huge():
    n, T = 102, 10**15 + 37
    arcs = [(0, j, 100 + j, 101 + j, j) for j in range(2, n)]
    arcs += [(j, 1, 1000 - j, 1002 - j, 2) for j in range(2, n)]
    assert cover_solve(n, T, arcs, 2) == sum(l * w for _, _, l, _, w in arcs)
    print("Large-period case attained all 200 lower bounds. Period", T)


if __name__ == "__main__":
    tightness()
    graph_checks()
    clauses_check()
    huge()
