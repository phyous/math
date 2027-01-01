"""Finite falsification test. Tiny analogue, deliberately uneven block sizes.

Field F_3, two omitted local actions, one fixed action, one tag each and
eight XOR shifts. Two sampled flag levels, total depth at most one.
The code below expands the sparse products, builds the inverse records by
ordered displacements and independently compares each corrected bucket with
the original congruence. It does not solve large child calls or time the RAM.
"""
from collections import defaultdict, Counter
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Enable assertions to run the challenge")

TRI = range(3)
WORDS = range(512)
FREE = tuple(product((0, 1), repeat=3))
JOINS = ((-1, -1), (0, -1), (-1, 0))
MOD = 16
SLOTS = 2
COLS = 5


def rot(word, h):
    return sum(((word >> i) & 1) << ((i+h) % 3) for i in TRI)


def orient(w, tag):
    # Put canonical positions tag,tag+r,tag+2r in physical order.
    r = -1 if tag == 1 else 1
    return sum(((w >> ((tag+r*i) % 3)) & 1) << i for i in TRI)


def source(word):
    return ((word & 3) | ((word >> 1) & 4) | ((word >> 3) & 8))


def target(word):
    return ((word >> 2) & 1) | ((word >> 3) & 6) | ((word >> 4) & 24)


def number(a, word, slot):
    return SLOTS*(16*a+source(word)) + slot


def row(b, word):
    return b*32+target(word)


def fmt(p):
    return (p[0], p[1], source(p[2]), target(p[2]))


def words_to_addresses(shift):
    """Generate from labels. A frame orientation is arbitrary affine on F_3."""
    out = {}
    for a, b, x, h, k in product(TRI, repeat=5):
        g = (x+a) % 3
        suffix = ((a+g+h) % 3, (b+k) % 3)
        for u, r, s in product((1, 3), repeat=3):
            fixed = orient(rot(u, x), a)
            first = orient(rot(r, g+h), a)
            second = orient(rot(s, k), b)
            word = shift ^ (fixed + 8*first + 64*second)
            point = (a, b, word)
            assert point not in out, "non-free address"
            out[point] = ((u, r, s), (x, h, k), suffix)
    assert len(out) == 1944
    return out


def local_tables(raw):
    # Build neighbors before selecting the ordinals. The row prefix here is
    # just the pair of canonical representatives. The two optional suffixes
    # are residues. Validate the injection with a target-tag witness.
    choices = defaultdict(set)
    origins = {}
    witness = {}
    for (a, b, word), ((u, r, s), (x, h, k), suffix) in raw.items():
        g = (a, (x+a) % 3)
        middle = g, source(word) >> 2
        assert source(word) == origins.setdefault((u, middle), source(word))
        for j, (g0, b0, rep) in enumerate(((g, 0, r), ((), b, s))):
            bit = (word >> (3+3*j)) & 1
            tgt = (word >> (4+3*j)) & 3
            wkey = (j, g0, bit, b0, tgt)
            assert witness.setdefault(wkey, (rep, suffix[j])) == (rep, suffix[j]), \
                "a fixed physical word and projected target gave two row labels"
            choices[j, g0, bit, rep].add(suffix[j])
    return {i: sorted(v) for i, v in choices.items()}, origins


def probe(rng):
    keys = range(96)
    x = [[rng.randrange(MOD) if rng.random() < .79 else None for _ in keys] for _ in keys]
    y = [[rng.randrange(MOD) if rng.random() < .82 else None for _ in range(COLS)] for _ in keys]
    z = [[rng.randrange(MOD) for _ in range(COLS)] for _ in keys]
    req = [rng.randrange(COLS) for _ in keys]
    return x, y, z, req


def mark(ans, index, k, sign):
    ans[index][0] += sign
    ans[index][1] += sign*(k+1)
    ans[index][2] += sign*(k+1)**2


def products(raw, first, phase, data, ans, stats):
    x, y, z, req = data
    table, origins = local_tables(raw)
    for depths in JOINS:
        sign = -1 if depths == (-1, -1) else 1
        left = defaultdict(Counter)
        reads = defaultdict(list)
        for point, ((u, r, s), (d, _, _), suffix) in raw.items():
            a, b, w = point
            g = (a, (a+d) % 3)
            mid = g, source(w) >> 2
            prefix = r, s
            active = tuple(j for j in (0, 1) if depths[j] == 0)
            def local(j):
                return table[j, () if j else g, (w >> (3+3*j)) & 1, prefix[j]]
            ordinal = tuple(local(j).index(suffix[j]) for j in active)
            output = (u, prefix, tuple(suffix[j] for j in active))
            i = row(b, w)
            if point in first:
                reads[output].append((point, i))
            for slot in range(SLOTS):
                k = number(a, w, slot)
                if x[i][k] is not None:
                    deg = (x[i][k]+phase[point]) % MOD
                    left[u, prefix, mid, slot, ordinal][deg] += 1
        for (u, prefix, mid, slot, ordinal), counts in left.items():
            g, p0 = mid
            beta = tuple(table[j, () if j else g, (p0 >> j) & 1, prefix[j]][o]
                         for j, o in zip(active, ordinal))
            k = SLOTS*(16*g[0]+origins[u, mid])+slot
            for point, i in reads[u, prefix, beta]:
                j = req[i]
                if y[k][j] is None:
                    continue
                addr = (z[i][j]+phase[point]-y[k][j]) % MOD
                count = counts.get(addr, 0)
                mark(ans, point, k, sign*count)
                stats['ordinary hits'] += count
                stats['nonzero ordinals'] += int(any(ordinal) and count > 0)


def map_word(tag, old_tag, shift, change):
    # Physical receiving bits to physical donor bits via frame inversion,
    # one translation, then the donor frame. Compute a separate bit table.
    r = -1 if tag == 1 else 1
    inv = {orient(1 << i, old_tag): i for i in TRI}
    positions = [inv[1 << i] for i in TRI]
    outbits = [((i-change-tag)*r) % 3 for i in positions]
    mapping = []
    for word in range(8):
        bits = sum((((word ^ shift) >> j) & 1) << dest for j, dest in enumerate(outbits))
        mapping.append(bits ^ shift)
    return mapping


def corrections(raw, first, phase, data, ans, stats, shift):
    x, y, z, req = data
    # Process one tuple at a time from receivers. The keys (i_R,k)
    # include the fixed crossing-bit values and the two rectangle indices.
    by_tags = defaultdict(list)
    for a, b, word in first:
        by_tags[a, b].append(word)
    for a, b, ar, br, dx, dh, dk in product(TRI, repeat=7):
        if (a, b, 0, 0, 0) == (ar, br, dx, dh, dk):
            continue
        dg = dx+ar-a
        # Direct coefficient of the product polynomial in (7).
        h1 = (ar-a+dg+dh) % 3
        h2 = (br-b+dk) % 3
        coeff = 1-int(bool(h1))-int(bool(h2))
        if coeff == 0:
            stats['cancelled tuples'] += 1
            continue
        perm = [map_word(a, ar, shift & 7, dx),
                map_word(a, ar, shift >> 3 & 7, dg+dh),
                map_word(b, br, shift >> 6, dk)]
        def image(w):
            return perm[0][w & 7] + (perm[1][w >> 3 & 7] << 3) + (perm[2][w >> 6] << 6)
        e = sum(bool(source(1 << i)) and bool(target(image(1 << i)^image(0)))
                for i in range(9))
        # Use a reduced order on small exchange, otherwise a direct lookup.
        q = 4 if e <= 1 else MOD
        docs = defaultdict(list)
        caps = Counter()
        for w in by_tags[ar, br]:
            d = image(w)
            receiver, donor = (ar, br, w), (a, b, d)
            (rname, (xr, hr, kr), _) = raw[receiver]
            (dname, (xd, hd, kd), _) = raw[donor]
            assert rname == dname and receiver != donor
            assert ((xr-xd) % 3, (hr-hd) % 3, (kr-kd) % 3) == (dx, dh, dk), \
                "absolute transporters do not realize the signed tuple"
            i, ir = row(b, d), row(br, w)
            for slot in range(SLOTS):
                k = number(a, d, slot)
                if x[i][k] is None:
                    continue
                demand = (-x[i][k]+phase[receiver]-phase[donor]) % MOD
                caps[ir, k] += 1
                docs[ir, k, demand % q].append((demand, receiver, donor))
        assert max(caps.values(), default=0) <= (1 << e), "rectangle completion cap"
        for (i, k, value), pointers in docs.items():
            j = req[i]
            if y[k][j] is None or (y[k][j]-z[i][j]) % q != value:
                continue
            stats['merged preimages'] += len(pointers)-1
            for demand, point, donor in pointers:
                if (y[k][j]-z[i][j]) % MOD != demand:
                    stats['reduced false hits'] += 1
                    continue
                stats['negative corrections' if coeff < 0 else 'positive corrections'] += 1
                stats['direct tail hits' if q == MOD else 'child hits'] += 1
                stats['foreign ownership'] += int(donor not in first)
                mark(ans, point, k, -coeff)


def run():
    rng = Random(137)
    data = probe(rng)
    x, y, z, req = data
    all_points = set(product(TRI, TRI, WORDS))
    assert len(set(map(fmt, all_points))) == 4608
    own = set()
    ans = {p: [0, 0, 0] for p in all_points}
    stats = Counter()
    for a, b, c in FREE:
        shift = a + 8*b + 64*c
        raw = words_to_addresses(shift)
        first = set(raw) - own
        own.update(first)
        phase = {key: rng.randrange(MOD) for key in raw}
        products(raw, first, phase, data, ans, stats)
        corrections(raw, first, phase, data, ans, stats, shift)
    assert own == all_points, "incomplete XOR cover"
    direct = {p: [0, 0, 0] for p in all_points}
    for point in all_points:
        a, b, w = point
        i = row(b, w)
        j = req[i]
        for slot in range(SLOTS):
            k = number(a, w, slot)
            if None not in (x[i][k], y[k][j]) and (x[i][k]+y[k][j]-z[i][j]) % MOD == 0:
                mark(direct, point, k, 1)
    assert ans == direct, "signed product after correction differs from direct congruences"
    for key in ('merged preimages', 'reduced false hits', 'negative corrections',
                'positive corrections', 'direct tail hits', 'child hits',
                'foreign ownership', 'cancelled tuples', 'nonzero ordinals'):
        assert stats[key] > 0, f"untested path: {key}"
    print(len(ans), "bucket triples match direct counts and both moments")
    print(dict(sorted(stats.items())))


if __name__ == '__main__':
    run()
