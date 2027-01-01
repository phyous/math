"""Generate the extremal games and test the deadline by minimax."""
from functools import cache


def demand(condition):
    if not condition:
        raise AssertionError


def bound(d):
    n = 1
    for _ in range(1, d):
        n = 1 + (n + 2)**2 // 4
    return n


def extremal(d):
    n = bound(d)
    if d < 4:
        def path(x):
            while x >= 0:
                yield x
                x = (x - 1) // 2
        return [frozenset(path(q)) for q in range(2**(d-1) - 1, n)], list(range(3, 6)) if d == 3 else []
    earlier, shared = extremal(d - 1)
    k = (bound(d - 1) + 1) // 2
    labels = list(range(1, k + 1))
    private = [v for v in range(bound(d - 1)) if v not in shared]
    demand(len(private) == k and len(shared) == k - 1)
    goals, usable = [], []
    for i in labels:
        here = list(range(1 + i*k, 1 + (i+1)*k))
        rename = dict(zip(private, here))
        rename.update(zip(shared, (j for j in labels if j != i)))
        goals.extend(frozenset([0] + [rename[v] for v in e]) for e in earlier)
        usable.extend(here[1:])
    demand(len(usable) >= (n - 1) // 2)
    return goals, usable[:(n - 1) // 2]


def erase(family, site):
    return frozenset(e for e in family if not e & site)


def touches(family):
    union = 0
    for e in family:
        union |= e
    while union:
        yield union & -union
        union &= union - 1


@cache
def maker(family):
    # All edges have size equal to the number of remaining claims.
    if not family:
        return False
    if 0 in family:
        return True
    for v in touches(family):
        if breaker(frozenset(e ^ v for e in family if e & v)):
            return True
    return False


@cache
def breaker(family):
    if not family:
        return False
    if 0 in family:
        return True
    common = -1
    for e in family:
        common &= e
    if common:
        return False
    sites = list(touches(family))
    sites.sort(key=lambda x: -sum(bool(e & x) for e in family))
    return all(maker(erase(family, v)) for v in sites)


for d in range(1, 7):
    n = bound(d)
    goals, designated = extremal(d)
    demand(set.union(*map(set, goals)) == set(range(n)))
    demand(all(0 in e and len(e) == d for e in goals))
    fixed = set(range(n)) - set(designated)
    for x in designated:
        footprint = fixed.intersection(*(e for e in goals if x in e))
        demand(len(footprint) >= 2)
    if d <= 5:
        after_root = frozenset(sum(1 << x for x in e if x) for e in goals)
        demand(breaker(after_root))
        for v in range(1, n):
            demand(not breaker(erase(after_root, 1 << v)))
        # The opening is forced since every goal contains the root.
        print(d, n, len(goals), 'deadline and all single deletions verified')
    else:
        print(d, n, len(goals), 'structural checks only')


@cache
def find_search(budgets):
    # Exhaust all possible first *splitting* pivots. An unsplit
    # comparison never helps and would only consume budget.
    if any(t < 0 for t in budgets):
        return False
    n = len(budgets)
    if n <= 1:
        return True
    for p in sorted(range(1, n), key=lambda t: abs(2*t-n)):
        x = tuple(t - int(i not in (p-1, p)) for i, t in enumerate(budgets))
        if find_search(x[:p]) and find_search(x[p:]):
            return True
    return False


for h in range(5):
    span = 2**(h+2) - 2
    for extra in (0, 1):
        want = extra == 0
        demand(find_search((h,)*(span+extra)) == want)
        demand(find_search((h,) + (h-1,)*(span//2-1+extra)) == want)
print('Cut search exhausted, slack 0 through 4, diameter and radius thresholds')


def fork_tree(m):
    # m main edges, with two pendant edges at each end.
    edges = [(i, i+1) for i in range(m)]
    edges += [(0, m+1), (0, m+2), (m, m+3), (m, m+4)]
    adj = [[] for _ in range(m+5)]
    for j, (u, v) in enumerate(edges):
        adj[u].append((v, j))
        adj[v].append((u, j))
    paths = set()

    def walk(prev, x, mask, n):
        if n == 0:
            paths.add(mask)
            return
        for y, j in adj[x]:
            if y != prev:
                walk(x, y, mask | (1 << j), n-1)
    for x in range(m+5):
        walk(-1, x, 0, 3)
    return edges, adj, frozenset(paths)


def check_ball(edges, adj):
    # Graph distance from each endpoint, without using the diameter formula.
    eccentricities = []
    for x in range(len(adj)):
        dist = {x: 0}
        queue = [x]
        for u in queue:
            for v, _ in adj[u]:
                if v not in dist:
                    dist[v] = dist[u]+1
                    queue.append(v)
        demand(len(queue) == len(adj))
        eccentricities.append(max(dist.values()))
    return min(max(eccentricities[x], eccentricities[y]) for x, y in edges)


def test_pairs(m, goals):
    for hole in range(m+4):
        if hole < m:
            chains = [range(hole), range(m-1, hole, -1)]
        elif hole < m+2:
            chains = [list(reversed(range(m)))+[2*m+1-hole]]
        else:
            chains = [list(range(m))+[2*m+5-hole]]
        partners = {}
        for chain in chains:
            for x, y in zip(chain[::2], chain[1::2]):
                demand(x != y and hole not in (x, y))
                demand(x not in partners and y not in partners)
                partners[x], partners[y] = y, x
        for mask in goals:
            if mask & (1 << hole):
                continue
            demand(any((v.bit_length()-1 in partners and
                        mask >> partners[v.bit_length()-1] & 1)
                       for v in touches((mask,))))
    return m+4


@cache
def direct(rows, turns, maker_next):
    # Independent minimax. No assumption that all remaining claims
    # belong to the final goal. A pass is dominated by a live move.
    if 0 in rows:
        return True
    if turns == 0 or not rows:
        return False
    sites = list(touches(rows))
    sites.sort(key=lambda v: -sum(8**(3-e.bit_count()) for e in rows if e & v))
    for v in sites:
        if maker_next:
            updated = frozenset(e & ~v for e in rows
                                if (e & ~v).bit_count() < turns)
            result = direct(updated, turns-1, False)
        else:
            result = direct(erase(rows, v), turns, True)
        if result == maker_next:
            return result
    return not maker_next


for d in range(3, 10):
    L = 2**(d-1)-2
    m = 2*L-1
    edges, adj, goals = fork_tree(m)
    demand(check_ball(edges, adj) == 2**(d-1)-1)
    deletions = test_pairs(m, goals)
    if d <= 5:
        for turns in (d-1, d):
            demand(direct(goals, turns, True) == (turns == d))
            direct.cache_clear()
    print('P4 deadline', d, len(goals), 'paths,', deletions,
          'deletion pairings and radius verified',
          '+ exact minimax' if d <= 5 else '')


# Enumerate connected simple graphs up to relabeling. Every connected
# graph on at least two vertices has a vertex whose deletion preserves
# connectivity (take a leaf of any spanning tree).
from itertools import product, permutations
from collections import Counter


def canonical(adj):
    # Two isomorphic graphs have the same multiset of degrees.
    blocks = {}
    for i, row in enumerate(adj):
        blocks.setdefault(len(row), []).append(i)
    choices = [permutations(blocks[k]) for k in sorted(blocks)]
    best = None
    for groups in product(*choices):
        order = [x for g in groups for x in g]
        key = tuple(sum((1 << j) for j, u in enumerate(order) if u in adj[v])
                    for v in order)
        if best is None or key < best:
            best = key
    return best


def graph(code):
    return [{v for v in range(len(code)) if s >> v & 1} for s in code]


def connected():
    current = {(0,)}
    for n, expected in enumerate((1, 1, 2, 6, 21, 112, 853), start=1):
        demand(len(current) == expected)
        for code in sorted(current):
            yield graph(code)
        if n == 7:
            break
        new = set()
        for code in current:
            adj = graph(code)
            for mask in range(1, 1 << n):
                near = {i for i in range(n) if mask >> i & 1}
                child = [row | ({n} if i in near else set())
                         for i, row in enumerate(adj)] + [near]
                new.add(canonical(child))
        current = new


def predicted(adj):
    # None means Breaker wins.
    n = len(adj)
    edges = sum(map(len, adj)) // 2
    branches = [i for i, row in enumerate(adj) if len(row) >= 3]
    triangle = any(row & adj[v] for row in adj for v in row)
    if triangle:
        if n <= 4 or (n == 5 and edges == 5 and len(branches) == 2):
            return None
        return 3
    seen = {(u, 0) for u in branches}
    queue = list(seen)
    for u, d in queue:
        if d % 2 and u in branches:
            if n == 6 and edges == 6 and d == 5:
                return None
            return (d+4).bit_length()
        for v in adj[u]:
            pair = (v, (d+1) % 2)
            if pair not in seen:
                seen.add(pair)
                queue.append((v, d+1))
    return None


def check_graph(adj):
    tau = predicted(adj)
    ids = {(u, v): j for j, (u, v) in enumerate(
        (u, v) for u, row in enumerate(adj) for v in row if u < v)}

    def edge(x, y):
        return 1 << ids[min(x, y), max(x, y)]

    goals = frozenset(edge(a, b) | edge(b, c) | edge(c, d)
                      for b, c in ids for a in adj[b] for d in adj[c]
                      if len({a, b, c, d}) == 4)
    if tau is None:
        demand(not direct(goals, (len(ids)+1)//2, True))
    else:
        demand(direct(goals, tau, True))
        demand(not direct(goals, tau-1, True))
    direct.cache_clear()
    return tau


outcomes = Counter(check_graph(adj) for adj in connected())
demand(outcomes == Counter({3: 942, 4: 2, None: 52}))
print('Exact minimax on', sum(outcomes.values()), 'connected graphs:', outcomes)
for n in [7, 9, 11, 13, 15, 23, 25, 27, 29, 31]:
    adj = [{(v-1) % n, (v+1) % n} for v in range(n)]
    adj[0].add(n)
    adj.append({0})
    demand(check_graph(adj) == (n+4).bit_length())
print('Ten cycles with a pendant checked by exact minimax')

def four(h, length):
    labels = set(range(h))
    fresh = iter(range(h, 1000000)).__next__
    joint = fresh()
    goals, skeleton, private = [], [], {}
    for c in range(2):
        cycle = [joint] + [fresh() for _ in range(length-1)] + [joint]
        for i, (u, v) in enumerate(zip(cycle, cycle[1:])):
            p = fresh()
            if i < h:
                q = i
            else:
                q = fresh()
                y = fresh()
                private[q] = c, p, y
                goals.append({u, v, p, y})
            goals.append({u, v, p, q})
            skeleton.append((u, v, c, p, q))
    all_sites = set.union(*goals)
    vertices = {u for u, *_ in skeleton}
    distinguished = labels | private.keys()
    demand(len(all_sites) == 4*length-1 + h + 4*(length-h))
    demand(all(len(e) == 4 for e in goals))

    def pair_test(gone, extra=None):
        pairs, roots, skip = [], [], set()
        if gone in private:
            c, p, y = private[gone]
            pairs.append({p, y})
            for u, v, color, gate, x in skeleton:
                if color != c:
                    pairs.append({v, gate})
                    roots.append(v)
                    skip.add(gate)
        else:
            for u, v, color, gate, x in skeleton:
                if x != gone and gate == extra:
                    pairs.append({u, v})
                    roots = [u, v]
                    skip.add(gate)
            if not roots:
                roots = [extra if extra in vertices else joint]
        seen = set(roots)
        for a in roots:
            for u, v, color, gate, x in skeleton:
                if x == gone or gate in skip or a not in (u, v):
                    continue
                w = v if a == u else u
                if w not in seen:
                    pairs.append({gate, w})
                    roots.append(w)
                    seen.add(w)
        demand(len(seen) == len(vertices))
        used = set.union(*pairs)
        demand(len(used) == 2*len(pairs) and not used & distinguished and extra not in used)
        for goal in goals:
            if gone not in goal:
                demand(any(pair <= goal for pair in pairs))

    for x in private:
        pair_test(x)
    for t in labels:
        pair_test(t)
        for extra in all_sites - distinguished:
            pair_test(t, extra)
    if h <= 2:
        residual = frozenset(sum(1 << v for v in goal-labels) for goal in goals)
        demand(direct(residual, 3 + (length-1).bit_length(), True))
        direct.cache_clear()
    return len(private) + h*(1 + len(all_sites-distinguished))


tested = sum(four(h, max(3, 2*h)) for h in range(1, 11))
print('Four-site base defenses, including every extra mark:', tested)
for h in range(4, 14):
    n = 2*h
    # The private distinguished sites grow quadratically at each step.
    for j in range(h):
        s = n//2
        old = n
        n = s*(n-s+1)
        demand(n*4 >= old**2)
        demand((4**(2**(j+1)-1))*n >= (2*h)**(2**(j+1)))
print('Four-site label growth through thirteen stages')
