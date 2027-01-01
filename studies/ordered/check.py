"""Finite audits of all-word repair and disjoint-copy obstructions."""
from itertools import product, combinations, groupby
from math import comb, factorial, prod, sqrt
from random import Random

rng = Random(761203)


def runs(w):
    return [len(list(g)) for _, g in groupby(w)]


def compare(a, b):
    return ''.join('+' if x > y else '-' for x, y in zip(a, b) if x != y)


def occurrences(z, w):
    d = [1] + [0]*len(w)
    for s in z:
        for k in range(len(w), 0, -1):
            if w[k-1] == s:
                d[k] += d[k-1]
    return d[-1]


def total(rows, w):
    return sum(occurrences(compare(a, b), w) for a, b in combinations(rows, 2))


def minimum_hits(z, word):
    # DP on matched-prefix length. A surviving letter can only advance
    # the greedy prefix. Suppress the terminal state.
    d = [0] + [len(z)+1]*(len(word)-1)
    for letter in z:
        nxt = [x+1 for x in d]
        for i, j in enumerate(d):
            h = i + (letter == word[i])
            if h < len(word):
                nxt[h] = min(nxt[h], j)
        d = nxt
    return min(d)


def test_family(w, t, p, cross):
    k = len(w)
    m = comb(t, 2) if cross else t
    b, c = (m*k*p, t*p) if cross else (k*p, 2*p)
    labels = t if cross else 2*t
    n = labels*b
    assert n == m*k*c
    rows = [[] for _ in range(labels)]
    fixed = [[] for _ in rows]
    order = list(reversed(range(t)))
    run = runs(w)
    shortest = min(run)
    flipcount = shortest*(c-1)+1
    begin = c*sum(run[:run.index(shortest)])
    events = []
    for r in range(m):
        if cross:
            inversions = [j for j in range(t-1) if order[j] > order[j+1]]
            d = rng.choice(inversions)
            far, near = order[d:d+2]
            ones = order[:d]
            order[d:d+2] = [near, far]
        else:
            near, far = 2*r, 2*r+1
            ones = list(range(far+1, labels))
        events.append((near, far))
        for h, letter in enumerate(w):
            for i in range(labels):
                x = int(i in ones or i == (near if letter == '+' else far))
                rows[i].extend([x]*c)
                fixed[i].extend(0 if begin <= h*c+u < begin+flipcount and i in (near, far)
                                else x for u in range(c))
    if cross:
        assert order == list(range(t))
    observed = total(rows, w)*b*b
    predicted = m*b*b*prod(comb(c*r, r) for r in runs(w))
    assert observed == predicted, "crossing count formula"
    # Every compressed cell expands into b witnesses on distinct row indices.
    used = set()
    for r, (i, j) in enumerate(events):
        for off in range(c):
            cols = range(r*k*c+off, (r+1)*k*c, c)
            z = compare([rows[i][x] for x in cols], [rows[j][x] for x in cols])
            assert z == w, "packed copies have required signs"
            for y, x in product([i, j], cols):
                assert (y, x) not in used, "packing overlaps"
                used.add((y, x))
        segment = slice(r*k*c, (r+1)*k*c)
        assert minimum_hits(compare(rows[i][segment], rows[j][segment]), w) == flipcount, "run hitting distance"
    d = m*b*flipcount
    flips = b*sum(x != y for a, z in zip(rows, fixed) for x, y in zip(a, z))
    assert total(fixed, w) == 0, "crossing repair created a copy"
    assert len(used) == 2*k*m*c and d == flips, "packed distance sandwich"
    assert d*c*(k*t if cross else 2*k*t) == n*n*flipcount, "exact edit fraction"
    if cross and w == '+-':
        assert observed*n*n*m == 2*t*d**3, "cubic deficit ratio"
        # In the transpose the rows of each group are identical.
        # Only the sign of a marker length difference is needed.
        trans = [tuple(r[x] for r in rows) for x in range(0, n, c)]
        active = 0
        for i, j in combinations(range(len(trans)), 2):
            z = compare(trans[i], trans[j])
            if occurrences(z, '+-'):
                active += 1
                assert i//2 == j//2, "short span support"
            mark = '-' if i//2 < j//2 else ''
            assert not any(occurrences(mark+z, v) for v in ('+-+', '-+-')), "triangular marker repair"
        assert active == m
        for j in range(labels):
            for x in range(0, n, c):
                count = 0
                for i in range(labels):
                    if i == j:
                        continue
                    u, v = sorted((i, j))
                    if rows[u][x] > rows[v][x]:
                        count += sum(r < s for r, s in zip(rows[u][x+1:], rows[v][x+1:]))
                    elif rows[u][x] < rows[v][x]:
                        count += sum(r > s for r, s in zip(rows[u][:x], rows[v][:x]))
                assert b*count <= b*c, "bit participation"
    return n


def families():
    count = largest = 0
    for k in range(1, 6):
        for rest in product('+-', repeat=k-1):
            w = '+' + ''.join(rest)
            for cross in (False, True):
                if cross and w[-1] != '-':
                    continue
                for t, p in ((2, 1), (4, 2), (7, 1)):
                    largest = max(largest, test_family(w, t, p, cross))
                    count += 1
    print("constructed families", count, "largest n", largest)


def words():
    # Saturate (4) and force all one-run scales by complete binary columns.
    cases = scales = 0
    for size in range(1, 10):
        for z in map(''.join, product('+-', repeat=size)):
            f = 0
            for symbol in z:
                f += symbol == '+-'[f % 2]
            greedy = 0
            for h in range(1, size+1):
                count = sum(all(z[j] == '+-'[u % 2] for u, j in enumerate(c))
                            for c in combinations(range(size), h))
                if count:
                    greedy = h
                assert f <= h-1 + 2*count, "flip-to-copy count"
                cases += 1
            assert f == greedy, "greedy alternating length"
    for n in range(1, 14):
        for bits in product(range(2), repeat=n):
            d = min(sum(bits[:i]) + n-i-sum(bits[i:]) for i in range(n+1))
            for r in range(1, d//4+1):
                close = sum(bits[i] > bits[j] and j-i < 2*r
                            for i, j in combinations(range(n), 2))
                assert close*4 >= r*r, "short comparison lemma"
                scales += 1
    assert occurrences('++----', '++--') == 6, "too-short erasure must fail"
    assert minimum_hits('++++----', '++--') == 3, "repeated-sign hitting test"
    print("alternating count checks", cases, "stripe scales", scales)


def cut(bits):
    n = len(bits)
    return min(range(n+1), key=lambda i: i-sum(bits[:i])+sum(bits[i:]))


def clear_count(g, w, columns, danger):
    cnt = 0
    for i, j in combinations(range(len(g)), 2):
        cols = sorted(c for c in columns if (i, c) not in danger and (j, c) not in danger)
        z = compare([g[i][c] for c in cols], [g[j][c] for c in cols])
        cnt += occurrences(z, w)
    return cnt


def exposure(g, danger, sample):
    n = len(g)
    allowed = [r for r in reversed(range(n))
               if all((r, c) not in danger for c in sample)]
    count = 0
    for x in sorted(sample):
        count += sum(g[a][x] < g[b][x] for a, b in combinations(allowed, 2))
        allowed.sort(key=lambda a: -g[a][x])
    return count


def insertion(g, w, danger, sample):
    n = len(g)
    v = sorted(sample)
    kept = [r for r in range(n) if not any((r, c) in danger for c in v)]
    for loc in combinations(v, len(w)):
        a = tuple(int(s == '+') for s in w)
        b = tuple(1-x for x in a)
        labels = [(i, tuple(g[i][j] for j in loc)) for i in kept]
        layer = [(i, int(t == b)) for i, t in labels if t in (a, b)]
        p = cut([x for i, x in layer])
        discard = {i for j, (i, x) in enumerate(layer) if x != (j < p)}
        kept = [i for i in kept if i not in discard]
    order = kept[::-1]
    out = [r.copy() for r in g]
    for x in range(n):
        if x not in sample:
            active = [r for r in order if (r, x) not in danger]
            d = cut([g[r][x] for r in active])
            p = order.index(active[d]) if d < len(active) else len(order)
            for j, r in enumerate(order):
                out[r][x] = int(j < p)
        order.sort(key=lambda a: -out[a][x])
    for r in range(n):
        if r not in kept:
            out[r] = (out[max((s for s in kept if s < r), default=kept[0])]
                      if kept else [0]*n)
    assert not total(out, w), "inserted a forbidden alternating copy"
    return sum(a != b for x, y in zip(out, g) for a, b in zip(x, y))/n**2


def sampling():
    cases = 0
    for n in (5, 6):
        for _ in range(15):
            g = [[rng.randrange(2) for x in range(n)] for y in range(n)]
            danger = {(rng.randrange(n), rng.randrange(n)) for j in range(rng.randrange(5))}
            for w in ('+-', '+-+', '+-+-'):
                h = len(w)
                density = clear_count(g, w, range(n), danger)/n**(h+2)
                for m in range(n+1):
                    upper = (m+1)*len(danger)/n**2 + sqrt(2*density/factorial(h))*m**h
                    if m < n:
                        upper += sqrt((h-1)/(m+1) + 4*(m+1)**(h-1)*density)
                    payments = []
                    for s in combinations(range(n), m):
                        flips = exposure(g, danger, s)
                        upper_flips = (h-1)*comb(n, 2)+2*clear_count(g, w, s, danger)
                        assert flips <= upper_flips, "leave-one-out flip count"
                        payments.append(insertion(g, w, danger, s))
                        cases += 1
                    assert sum(payments) <= len(payments)*(upper+1e-12), "mean insertion cost"
    print("sampled column sets repaired", cases)


def nest(g, blocks, radius):
    h = len(g)
    out = [x.copy() for x in g]
    marked, minority = set(), 0
    for block in blocks:
        sizes = [sum(row[x] for x in block) for row in g]
        order = sorted(range(h), key=lambda i: -sizes[i])
        levels = {x: cut([g[i][x] for i in order]) for x in block}
        columns = sorted(block, key=lambda x: -levels[x])
        for a, b in combinations(range(h), 2):
            s = compare([g[a][x] for x in block], [g[b][x] for x in block])
            minority += min(s.count('+'), s.count('-'))
        for i, size in enumerate(sizes):
            for r, x in enumerate(columns, 1):
                out[i][x] = int(r <= size)
                if size-radius < r <= size+radius:
                    marked.add((i, x))
    paid = sum(a != b for row, y in zip(g, out) for a, b in zip(row, y))
    assert paid*paid <= 8*len(g[0])*minority, "nested-block cost"
    return out, marked


def lifting():
    short = dense = positive = 0
    patterns = [''.join(w) for k in (2, 3, 4) for w in product('+-', repeat=k)]
    for mask in range(1 << 12):
        g = [[(mask >> (4*i+j)) & 1 for j in range(4)] for i in range(3)]
        block = 1 + mask % 3
        out, _ = nest(g, [range(block), range(block, 4)], 0)
        for a, b in combinations(range(3), 2):
            u, v = compare(g[a], g[b]), compare(out[a], out[b])
            if len(v) < 2:
                continue
            for w in patterns:
                assert occurrences(v, w) <= occurrences(u, w), "nesting created copies"
                short += 1
    for w in ('++-', '+--', '++--', '++-+', '++---', '+-++-', '++-++-'):
        k, h = len(w), len(runs(w))
        alt = ('+-'*h)[:h]
        for _ in range(15):
            n, b = 10, h+1
            l = 5*k
            g = []
            for i in range(n):
                row = []
                for j in range(b):
                    density = rng.choice((.15, .85))
                    row.extend(int(rng.random() < density) for x in range(l))
                g.append(row)
            blocks = [range(j*l, j*l+l) for j in range(b)]
            out, marked = nest(g, blocks, k)
            count = clear_count(out, alt, range(b*l), marked)
            nw = total(out, w)
            assert nw <= total(g, w), "nested dense host copy count"
            assert count*k**(k-h) <= factorial(k)*nw, "lifting disagreement to repeated run"
            positive += bool(count)
            dense += 1
    assert positive > 0
    print("nested pair-word checks", short, "lifting hosts", dense, "positive", positive)


if __name__ == '__main__':
    families()
    words()
    sampling()
    lifting()
