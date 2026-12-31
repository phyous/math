"""Finite checks for the designated-start threshold theorem. Standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import ceil, log2
from random import Random

random = Random(3048572)


def bits(i, d):
    return format(i, '0%db' % d)


def machine(d, t, hidden, deletion):
    """Explicit command table. Include internal states absent from successful paths."""
    S = 4*d + 3
    L = S*t
    owners = {a: (s, bits(j, d)) for j, pair in hidden.items()
              for a, s in zip(pair, (1, -1))}
    assert len(owners) == 2 * len(hidden)
    F, G = ('F',), ('G',)
    table = {}

    def register(state, rule):
        assert state not in table
        table[state] = tuple(rule(b) for b in range(2))

    register(G, lambda b: (G,))
    register(F, lambda b: (F, G))
    if deletion:
        register(('X',), lambda b: (('X',),) if b else ())

    def tick(b):
        slot, r = divmod(q, S)
        child = [('C', q+1) if q+1 < L else G]
        if r == 0:
            child.append(('A', str(b)))
        elif r == d-1 and slot+1 < t:
            child.append(('R', d, 0, -1))
        elif d <= r < 3*d and (r-d) % 2 and slot+1 < t:
            child.append(('E', S-2, b))
        elif 3*d <= r <= 4*d and b != int(r == 4*d):
            child.append(F)
        return tuple(child)

    for q in range(L):
        register(('C', q), tick)
    for save in range(2):
        register(('E', 0, save), lambda b: (G if b == save else F,))
        for r in range(1, S-1):
            register(('E', r, save), lambda b: (('E', r-1, save),))

    def compare(b):
        if old < 0:
            return (('R', left, cmp, b),)
        new = cmp if cmp else old-b
        if left == 1:
            return (G if new < 0 else F,)
        return (('R', left-1, new, -1),)

    for left, cmp, old in product(range(1, d+1), (-1, 0, 1), (-1, 0, 1)):
        register(('R', left, cmp, old), compare)

    def check(b, sign, suffix):
        if int(suffix[0]) != b:
            return (('N', 2*len(suffix)-1),)
        return (('Y', sign, suffix[1:], 1),)

    def address(b):
        if length < d:
            return (('A', a+str(b)),)
        if i not in owners:
            return (('N', 2*d-1),)
        return check(b, *owners[i])

    for length in range(1, d+1):
        for i in range(2**length):
            a = bits(i, length)
            register(('A', a), address)
    for sign in (-1, 1):
        register(('Y', sign, '', 1), lambda b: (('D', sign, 0),))
        for length in range(1, d):
            for i in range(2**length):
                suffix = bits(i, length)
                register(('Y', sign, suffix, 1), lambda b: (('Y', sign, suffix, 0),))
                register(('Y', sign, suffix, 0), lambda b: check(b, sign, suffix))
    for r in range(1, 2*d):
        register(('N', r), lambda b: (('N', r-1) if r > 1 else ('D', 0, 0),))
    for sign in (-1, 0, 1):
        for pos in range(d):
            register(('D', sign, pos), lambda b: (('D', 0 if b else sign, pos+1),))
        register(('D', sign, d), lambda b: (('Z', sign if b else 0),))
        register(('Z', sign), lambda b: (('K', sign, 0), ('K', sign, 1)))
        for copy in (0, 1):
            register(('K', sign, copy), lambda b: (F if copy < 1-sign else G,))
    columns = [col for pair in table.values() for col in pair]
    assert all(len(set(c)) == len(c) <= 2 and all(s in table for s in c) for c in columns)
    assert sum(not c for c in columns) == deletion
    return table


def bounded(table, L):
    """Search the support tree, merging identical supports after every bit."""
    layer = {frozenset({('C', 0)})}
    seen = 0
    for _ in range(L):
        next_layer = set()
        seen += len(layer)
        for support in layer:
            for b in (0, 1):
                out = frozenset(v for u in support for v in table[u][b])
                if ('F',) not in out:
                    next_layer.add(out)
        layer = next_layer
    assert all(x == {('G',)} for x in layer)
    return bool(layer), seen


def trace(table, start, word):
    x = Counter(start)
    out = [sum(x.values())]
    for b in map(int, word):
        y = Counter()
        for u, count in x.items():
            for v in table[u][b]:
                y[v] += count
        x = y
        out.append(sum(x.values()))
    return out


def simulate(empty, start, word, d, t, hidden, stats):
    actual = trace(empty, start, word)
    S = 4*d+3
    probes = defaultdict(Counter)
    clock = defaultdict(int)
    p = sum(start.values())
    for state, copies in start.items():
        if state[0] == 'A':
            pos = d-len(state[1])
            if pos <= len(word):
                a = int(state[1]+word[:pos], 2)
                probes[pos][a] += copies
        if state[0] == 'C':
            q = state[1]
            for h in range((-q) % S, t*S-q, S):
                clock[h] += copies
    assert len(clock) <= min(p*t, S*t)
    for h, copies in clock.items():
        if h+d <= len(word):
            probes[h+d][int(word[h:h+d], 2)] += copies
    shared = 0
    for pos, c in probes.items():
        end = pos+3*d+3
        if end > len(word) or word[pos+2*d:end-2] != '0'*d+'1':
            continue
        if pos <= d and any(k[0] == 'A' and d-len(k[1]) == pos for k in start):
            shared += 1
        j = int(word[pos:pos+2*d:2], 2)
        if j not in hidden:
            continue
        u, v = hidden[j]
        slope = c[v]-c[u]
        if not slope and c[u]:
            stats['balanced'] += 1
        if slope:
            stats['nonzero'] += 1
        for s in range(end, len(actual)):
            actual[s] += slope*(s-end)
    assert shared <= 1
    stats['traces'] += 1
    return actual


def slot(a, j, nxt, d):
    jj = ''.join(b+c for b,c in zip(bits(j,d), bits(nxt,d)))
    return bits(a,d)+jj+'0'*d+'100'


def instances():
    for s in range(3):
        for targets in combinations(range(4), s):
            for addr in permutations(range(4), 2*s):
                yield {j: addr[2*i:2*i+2] for i,j in enumerate(targets)}


def check_tables():
    stats = Counter()
    for d, t in ((2,1), (2,2), (4,2), (5,3)):
        for deletion in (0,1):
            empty = machine(d, t, {}, deletion)
            tests = instances() if d == 2 else [{0:(1,4), 6:(3,5), 10:(9,8)}]
            for hidden in tests:
                table = machine(d, t, hidden, deletion)
                assert table.keys() == empty.keys()
                yes, states = bounded(table, t*(4*d+3))
                assert yes == (len(hidden) >= t)
                stats['tables'] += 1
                stats['supports'] += states
                if yes:
                    stats['yes'] += 1
                targets = sorted(hidden) or [1]
                pairs = [hidden.get(j,(0,3)) for j in targets]
                word = ''.join(slot(pairs[i % len(pairs)][0],
                                    targets[i % len(targets)],
                                    targets[(i+1) % len(targets)],d)
                               for i in range(t)) + '110000111'
                # Compare every prefix of a long word from a mix of all internal states.
                mixed = Counter({u:random.randint(1,3) for u in table})
                starts = [(mixed,word), (mixed,word[:-11]), (mixed,word[1:]),
                          (mixed,word[:4*d]+'0'+word[4*d+1:])]
                for j,(u,v) in hidden.items():
                    for val in (1,2):
                        starts.append(({('A',bits(u,d)):val, ('A',bits(v,d)):1},
                                      slot(u,j,j,d)[d:]+'1010'))
                for _ in range(3):
                    w = ''.join(random.choice('01') for _ in range(len(word)))
                    starts.append((Counter(random.choices(list(table),k=21)),w))
                for x,w in starts:
                    assert simulate(empty,x,w,d,t,hidden,stats) == trace(table,x,w)
    assert stats['yes'] and stats['balanced'] > 500 and stats['nonzero'] > 500
    print('Machines',dict(stats))


def posterior_checks():
    """Enumerate even the invalid tables as required by the product-law proof."""
    choices = [None] + list(permutations(range(4),2))
    counts = defaultdict(Counter)
    for hidden in product(choices, repeat=4):
        history = []
        j = 0
        for r in range(5):
            c = tuple(int((i+r+j)%4 == 0 or (r%2 and i == j)) for i in range(4))
            pair = hidden[j]
            ans = pair if pair and c[pair[0]] != c[pair[1]] else None
            history.append((j,c,ans))
            j = (j + (1 if ans is None else ans[1]+2))%4
        z = sum(x is not None for x in hidden)
        # Each ordered pair has mass 1/48 and empty has mass 36/48.
        counts[tuple(history)][z] += 36**(4-z)
    assert sum(sum(c.values()) for c in counts.values()) == 48**4
    one, two = (sum(c[z] for c in counts.values()) for z in (1,2))
    tv = Q(0)
    adjacent = Q(0)
    for history, values in counts.items():
        distribution = [Q(1)]
        var = Q(0)
        for j in range(4):
            events = [(c,a) for index,c,a in history if index == j]
            if any(a for c,a in events):
                prob = Q(1)
            else:
                sig = [tuple(c[i] for c,a in events) for i in range(4)]
                hits = sum(sig[u]==sig[v] for u,v in choices[1:])
                prob = Q(hits,36+hits)
            var += prob*(1-prob)
            distribution = [x*(1-prob)+y*prob for x,y in
                            zip(distribution+[0],[0]+distribution)]
        weight = sum(values.values())
        assert all(x*weight == values[z] for z,x in enumerate(distribution))
        assert all(abs(x-y)*var <= Q(79,100) for x,y in
                   zip(distribution+[0],[0]+distribution))
        tv += abs(Q(values[1],one)-Q(values[2],two))/2
        adjacent += weight*abs(distribution[1]-distribution[2])
    assert 0 < tv < 1 and tv <= (adjacent+abs(one-two))/(2*two)
    print('Adaptive transcript checks',len(counts),'from',len(choices)**4,
          'tables. Fixed count TV',tv)


def row(tab, w):
    x = (1,1)
    for b in reversed(w):
        x = tuple(sum(x[i] for i in col) for col in tab[b])
    return x


def recover(tab, candidates, p, threshold, stats):
    """Learn all rows for two types via class sizes and fresh random tests."""
    fallback = candidates[0]
    queue, basis = [()], [()]
    masks = [(1,0),(0,1)]
    R = 5 if p <= 2 else ceil(5/log2(1+p//2))
    cap = ceil(log2(len(candidates)))+4*(3*R+1)
    rounds = 0
    while queue:
        w = queue.pop()
        for b in (0,1):
            u = (b,)+w
            actual = row(tab,u)
            cache = {z:row(z,u) for z in candidates}
            while True:
                guess = Counter(cache[z] for z in candidates).most_common(1)[0][0]
                for _ in range(R):
                    rounds += 1
                    if rounds > cap:
                        stats['overruns'] += 1
                        return fallback
                    if p == 1:
                        tests = masks
                    else:
                        tests = [(random.randrange(1+p//2),random.randrange(1+p//2))]
                    for x in tests:
                        source = lambda y: x[0]*y[0]+x[1]*y[1]
                        measured = source(actual)
                        if threshold:
                            while True:
                                yy = sorted(source(cache[z]) for z in candidates)
                                med = yy[len(yy)//2]
                                result = tuple(measured >= h for h in (med,med+1) if h)
                                stats['bits'] += len(result)
                                candidates = [z for z in candidates if
                                              tuple(source(cache[z]) >= h for h in
                                                   (med,med+1) if h) == result]
                                if not candidates:
                                    stats['inconsistent'] += 1
                                    return fallback
                                if med == measured:
                                    break
                        else:
                            candidates = [z for z in candidates if source(cache[z]) == measured]
                            stats['exact'] += 1
                            if not candidates:
                                stats['inconsistent'] += 1
                                return fallback
                if any(cache[z] == guess for z in candidates):
                    candidates = [z for z in candidates if cache[z] == guess]
                    break
                stats['rejections'] += 1
            if len(basis)==1 and guess[0]!=guess[1]:
                basis.append(u)
                queue.append(u)
    return candidates[0]


def recovery_checks():
    stats = Counter()
    for deletion in (0,1):
        pairs = [(z[:2],z[2:]) for z in product([(),(0,),(1,),(0,1)],repeat=4)
                 if z.count(()) == deletion]
        for p,threshold in ((1,True),(2,True),(1,False),(2,False),(4,False),(16,False)):
            for tab in pairs:
                guess = recover(tab,pairs,p,threshold,stats)
                stats['runs'] += 1
                if any(row(tab,w)!=row(guess,w) for l in range(1,5)
                       for w in product((0,1),repeat=l)):
                    stats['errors'] += 1
    assert stats['errors'] < stats['runs']//20 and stats['rejections']
    print('Two-type recovery',dict(stats),'errors',stats['errors'])


if __name__ == '__main__':
    check_tables()
    posterior_checks()
    recovery_checks()
