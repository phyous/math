"""Exact arrangement surgery and blocker checks. Run with python3 check.py."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import combinations
from random import Random


def diff(a, b):
    return a[0]-b[0], a[1]-b[1]


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def turn(a, b, c):
    return det(diff(b, a), diff(c, a))


def cross(a, b, c, d):
    return turn(a, b, c)*turn(a, b, d) < 0 and turn(c, d, a)*turn(c, d, b) < 0


def ordered(a, b):
    def half(x):
        return int(x[1] < 0 or (x[1] == 0 and x[0] < 0))
    d = half(a) - half(b)
    if d:
        return d
    x = det(a, b)
    return int(x < 0) - int(x > 0)


class Arrangement:
    def __init__(self, segments):
        edges = [(i, j) for i, j in combinations(range(len(segments)), 2)
                 if cross(*segments[i], *segments[j])]
        self.seg = [segments[i] for i in sorted({i for e in edges for i in e})]
        n = self.n = len(self.seg)
        assert n
        self.graph = [{j for j in range(n) if cross(*line, *self.seg[j])}
                      for line in self.seg]
        assert all(not self.graph[i] & self.graph[j]
                   for i in range(n) for j in self.graph[i])
        box = [(-101, -80), (102, -67), (7, 130)]
        for p in (x for s in self.seg for x in s):
            assert all(turn(a, box[(i+1)%3], p) > 0 for i, a in enumerate(box))
        self.all = self.seg + list(zip(box, box[1:] + box[:1]))
        self.V = range(n+3)
        self.hit = [{} for _ in self.V]
        for i, j in combinations(self.V, 2):
            a, b = self.all[i]
            c, d = self.all[j]
            u, v, r = diff(b, a), diff(d, c), diff(c, a)
            D = det(u, v)
            assert D
            self.hit[i][j] = F(det(r, v), D)
            self.hit[j][i] = F(det(r, u), D)
        assert all(len(set(L.values())) == len(L) for L in self.hit)
        self.pieces = {(i, F(0), F(1)) for i in self.V}
        self.tips = []
        for i in range(n):
            for sign in (-1, 1):
                wall = next(p for p in self.pieces if p[0] == i)
                t, j = self.extend(self.pieces, wall, sign)
                self.tips.append((i, j, t))
        self.faces = self.cells(self.pieces)

    def point(self, i, t):
        x, y = self.all[i][0]
        u, v = diff(self.all[i][1], (x, y))
        return x+t*u, y+t*v

    def extend(self, pieces, wall, sign):
        i, a, b = wall
        t = a if sign < 0 else b
        _, z, j = min((sign*(self.hit[i][j]-t), self.hit[i][j], j)
                      for j, c, d in pieces if j != i and
                      c <= self.hit[j][i] <= d and sign*(self.hit[i][j]-t) > 0)
        pieces.remove(wall)
        pieces.add((i, min(a, z), max(b, z)))
        return z, j

    def cells(self, pieces):
        # Trace the left faces of all directed half-edges.
        stars = defaultdict(list)
        lines = {}
        for i, a, b in pieces:
            cuts = {a, b}
            cuts.update(self.hit[i][j] for j, c, d in pieces if i != j and
                        a < self.hit[i][j] < b and c <= self.hit[j][i] <= d)
            vertices = [self.point(i, t) for t in sorted(cuts)]
            for p, q in zip(vertices, vertices[1:]):
                stars[p].append(q)
                stars[q].append(p)
                lines[p, q] = lines[q, p] = i
        for p, fan in stars.items():
            assert 2 <= len(fan) <= 4
            fan.sort(key=cmp_to_key(lambda a, b: ordered(diff(a, p), diff(b, p))))
        todo = set(lines)
        faces = []
        while todo:
            start = p, q = next(iter(todo))
            f = []
            while True:
                todo.remove((p, q))
                f.append((p, q, lines[p, q]))
                fan = stars[q]
                p, q = q, fan[fan.index(p)-1]
                if (p, q) == start:
                    break
            if sum(det(p, q) for p, q, _ in f) > 0:
                assert len({p for p, q, i in f}) == len(f)
                assert all(turn(p, q, f[(i+1)%len(f)][1]) >= 0
                           for i, (p, q, _) in enumerate(f))
                faces.append(f)
        assert len(faces) == len(lines)//2 - len(stars) + 1
        return faces

    def signatures(self, f):
        return {(i, 1 if (q > p) == (self.all[i][1] > self.all[i][0]) else -1)
                for p, q, i in f}

    def erase(self, s, side):
        work = self.pieces.copy()
        cuts = {}
        for i in self.graph[s]:
            wall = next(w for w in work if w[0] == i)
            _, a, b = wall
            z = self.hit[i][s]
            d = det(diff(*self.all[s]), diff(*self.all[i]))
            stops = [self.hit[i][j] for j in self.graph[i] if j != s]
            work.remove(wall)
            if side*d > 0:
                r = min([t for t in stops if t > z] + [b])
                cuts[i] = z, r
                work.add((i, a, z))
                if r < b:
                    work.add((i, r, b))
            else:
                l = max([t for t in stops if t < z] + [a])
                cuts[i] = l, z
                work.add((i, z, b))
                if l > a:
                    work.add((i, a, l))
        bare = []
        for i, j, t in self.tips:
            w = next((w for w in work if w[0] == i and t in w[1:]), None)
            if w and not any(m == j and c <= self.hit[j][i] <= d for m, c, d in work):
                bare.append((i, j, t))
        for i, j, t in bare:
            w = next(w for w in work if w[0] == i and t in w[1:])
            self.extend(work, w, 1 if t == w[2] else -1)
        remote = set()
        for k, f in enumerate(self.faces):
            for p, q, i in f:
                if i not in cuts:
                    continue
                l, r = sorted(self.point(i, t) for t in cuts[i])
                if l <= min(p,q) and max(p,q) <= r:
                    remote.add(k)
        return bare, self.cells(work), remote

    def audit(self):
        n = self.n
        b = sum(j >= n for i, j, t in self.tips)
        assert b >= 3
        tags = [self.signatures(f) for f in self.faces]
        inside = sum(len(T) == 3 and all(i < n for i, d in T) for T in tags)
        outside = sum(len(T) == 3 and any(i >= n for i, d in T) for T in tags)
        assert outside <= b+3
        samples = []
        for f in self.faces:
            w = [F(1) + F(i*i, 191) for i in range(len(f))]
            samples.append(tuple(sum(x*p[j] for x, (p, _, _) in zip(w, f))/sum(w)
                                 for j in (0, 1)))
        slots = set()
        direct_total = 0
        extras = set()
        for s in range(n):
            for side in (-1, 1):
                bare, final, remote = self.erase(s, side)
                direct = sum(side*turn(*self.all[s], self.seg[i][0]) > 0
                             for i, j, t in self.tips if j == s)
                direct_total += direct
                for i, j, t in bare:
                    assert j < n and s in self.graph[j]
                    slot = (i, j, self.hit[j][s] > self.hit[j][i])
                    assert slot not in slots
                    slots.add(slot)
                # Check the chambers reached from sampled old adjacent faces.
                used = defaultdict(list)
                for cell, (T, x) in enumerate(zip(tags, samples)):
                    if (s,side) not in T:
                        if cell not in remote:
                            continue
                        extras.add(cell)
                    old = next(k for k, f in enumerate(final)
                               if all(turn(p, q, x) > 0 for p, q, _ in f))
                    for y in used[old]:
                        cuts = {i for i, a in enumerate(self.seg) if cross(x, y, *a)}
                        assert all(not self.graph[i] & cuts for i in cuts)
                    used[old].append(x)
                assert len(used) <= 1+direct+len(bare)
        assert direct_total + b == 2*n
        # Try to pay for each triangular face from an unused direction.
        # If neither is available, the face must also be counted remotely.
        reserved = set()
        remote_needed = 0
        for cell, (T,f) in enumerate(zip(tags,self.faces)):
            if len(T) != 3 or any(i >= n for i,d in T):
                continue
            choices = set()
            for i,j,t in self.tips:
                a = self.point(i,t)
                incident = [s for p,q,s in f if p == a or q == a]
                if sorted(incident) != sorted((i,j)):
                    continue
                c = next(q if p == a else p for p,q,s in f if s == j and a in (p,q))
                slot = (i,j,(c > a) == (self.all[j][1] > self.all[j][0]))
                choices.add(slot)
            assert choices and not choices & reserved
            if choices - slots:
                reserved.add(min(choices-slots))
            else:
                assert cell in extras
                remote_needed += 1
        assert len(slots) + inside <= 2*(2*n-b) + remote_needed
        return 2*n, len(slots), inside, outside, remote_needed


def random_arrangements():
    rng = Random(23130)
    totals = [0]*5
    count = 0
    while count < 60:
        def point():
            return (F(rng.randrange(-25000, 25000), 1000),
                    F(rng.randrange(-25000, 25000), 1000))
        lines = []
        for _ in range(14):
            a = (point(), point())
            nbr = [b for b in lines if cross(*b, *a)]
            if not any(cross(*b, *c) for b, c in combinations(nbr, 2)):
                lines.append(a)
        if not any(cross(*b, *c) for b, c in combinations(lines, 2)):
            continue
        result = Arrangement(lines).audit()
        count += 1
        totals = [a+b for a, b in zip(totals, result)]
    print('Arrangements:', count, 'sides, free tips, interior, boundary and remote-only triangles:', totals)


def test_blocking(lines, points, triangle_free):
    adj = [{j for j, b in enumerate(lines) if cross(*a, *b)} for a in lines]
    assert all(not adj[i] & adj[j] for i in range(len(lines)) for j in adj[i]) == triangle_free
    for p, q in combinations(points, 2):
        cuts = {i for i, a in enumerate(lines) if cross(*a, p, q)}
        assert any(adj[i] & cuts for i in cuts)


def wave(k):
    lines = [((2*i+1, -6), (2*i+1, 10*k-4)) for i in range(k-1)]
    lines += [((-2, 10*j+5), (2*k, 10*j+5)) for j in range(k-1)]
    for i in range(-1, k):
        for j in range(k):
            h = (1 if i % 2 == 0 else -1)*F(5, 4)
            lines.append(((2*i-F(1, 4), 10*j+h), (2*i+2+F(1, 4), 10*j-h)))
    rng = Random(k)
    def move(z):
        return tuple(t+F(rng.randrange(1, 100000), 10**9) for t in z)
    lines = [(move(a), move(b)) for a, b in lines]
    pts = [move((2*i, 10*j)) for i in range(k) for j in range(k)]
    assert len(lines) == k*k+3*k-2
    test_blocking(lines, pts, True)
    if k <= 3:
        print('Wave surgery at side', k, Arrangement(lines).audit())


def negative(n=12):
    walls = [((-1, -2*i-i*i), (n+1, 2*i*(n+1)-i*i)) for i in range(n)]
    pts = [(0, 1)]
    for m in range(2, n+1, 2):
        for a in range(n-m+1):
            x = a + F(m-1, 2)
            pts.append((x, x*x-F(m*m, 4)))
    assert len(pts) == 1+n*n//4 > 2*n
    test_blocking(walls, pts, False)
    print('Without triangle freedom:', len(walls), 'segments block', len(pts), 'points')


if __name__ == '__main__':
    random_arrangements()
    # Two crossing stems end on the same wall between consecutive X vertices.
    W = [((0,-6),(0,6)),((-4,4),(3,4)),((-5,-4),(5,-5)),
         ((F(1,10),1),(2,-1)),((F(1,10),-1),(2,1))]
    result = Arrangement(W).audit()
    assert result[-1] > 0
    print('Two-stem wedge:', result)
    for k in range(2, 8):
        wave(k)
    negative()
