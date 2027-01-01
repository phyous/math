"""Finite tests for the sufficient-load construction. Run with Python 3.10+."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random


def lower_bound():
    """Compute the maximum number of disjoint unit intervals by a subset DP."""
    for m in range(3, 21):
        a = F(49, 50)
        starts = [k*a for k in range(2*m-1)]
        best = [0]
        for i, x in enumerate(starts):
            eligible = sum(y+1 <= x for y in starts[:i])
            best.append(max(best[-1], 1+best[eligible]))
        assert best[-2] == m-1
        assert best[-1] == m
    print("Lower obstruction and one extra short job:", 18)


def lattice():
    """Exact offset integration via unit intervals for integer spacings.
    Within a unit interval all lattice counts are constant away from endpoints.
    """
    cases = gapped = 0
    for tau in range(2, 35):
        for p in range(1, tau):
            counts = [sum(0 <= y+k*p < tau for k in range(-tau, tau+1))
                      for y in range(tau)]
            assert sum(F(1, c) for c in counts)/tau == F(p, tau)
            cases += 1
            # Ragged left/right boundaries and a gap which breaks lattice phase.
            for gap in (1, (tau+1)//2, tau-1):
                positions = [k*p+(gap if k >= 3 else 0) for k in range(9)]
                for offset in range(tau):
                    cells = {}
                    for x in positions:
                        index, y = divmod(x-offset, tau)
                        cells[index] = cells.get(index, 0) + F(1, counts[y])
                    assert max(cells.values()) <= 1
                    gapped += 1
    print("Exact phase averages:", cases, "gapped grids:", gapped)


def small_nibble():
    """Exhaust the joint survival law and collision split on a weighted example."""
    edges = [{0, 3, 6}, {0, 4, 7}, {1, 3, 7}, {1, 4, 6}, {2, 6}, {2, 7}]
    weights = [F(i, 12) for i in (5, 5, 3, 4, 2, 4)]
    probe = [F(i, 7) for i in (1, 4, 7)]
    a = [sum(probe[i] for i in e if i < 3) for e in edges]
    lam = F(1, 5)
    survive = {}
    for v in range(8):
        denom = prod(1-lam*d for e, d in zip(edges, weights) if v in e)
        survive[v] = (1-lam)/denom
        assert 0 <= survive[v] <= 1
    sets = [[i for i in range(8) if mask >> i & 1] for mask in range(256)]
    want = [s for s in sets if 1 <= len(s) <= 3]
    joint = [F() for _ in want]
    count = 0
    for select in product([0, 1], repeat=len(edges)):
        prob = prod(lam*w if x else 1-lam*w for w, x in zip(weights, select))
        chosen = [i for i, yes in enumerate(select) if yes]
        touched = set().union(*(edges[i] for i in chosen))
        for j, vertices in enumerate(want):
            if touched.isdisjoint(vertices):
                joint[j] += prob * prod(survive[v] for v in vertices)
        hit = {i for i in chosen if any(
            i != k and edges[i] & edges[k] for k in chosen)}
        total = sum(a[i] for i in hit)
        splits = []
        for red in product([0, 1], repeat=len(edges)):
            charge = sum(a[i] for i in chosen if red[i] and any(
                not red[k] and edges[i] & edges[k] for k in chosen))
            splits.append(charge)
            count += 1
        assert 4*sum(splits) >= total*len(splits)
        assert 7*sum(8*t >= total for t in splits) >= len(splits)
    for vertices, true in zip(want, joint):
        expected = (1-lam)**len(vertices)
        for e, w in zip(edges, weights):
            multiplicity = len(e.intersection(vertices))
            expected /= (1-lam*w)**max(0, multiplicity-1)
        assert true == expected
    print("Joint survival events:", len(joint), "selection/split patterns:", count)

UNIT = 100000
TAU = 105000
H = 48


def trial(m, rng):
    """Build actual full schedules using matching search on one packet per row.
    This deliberately replaces the asymptotic nibble by a finite graph solver.
    """
    n, horizon = 8*m, 6*m*UNIT
    jobs = list(range(n))
    used = set()
    active, reserve = set(), set()
    offsets = [rng.randrange(TAU) for _ in jobs]
    for job in jobs:
        shift = rng.randrange(12)
        parity = {b: rng.randrange(2) for b in range(0, 6*m+3)}
        for index in range(-1, 6*m+1):
            block, position = divmod(index+shift+12, 12)
            if position < 11 and position % 2 == parity[block]:
                active.add((job, index))
                if rng.random() < .23:
                    reserve.add((job, index))

    def cell(job, x):
        return job, (x-offsets[job])//TAU

    def inside(key, segments):
        j, i = key
        left = i*TAU+offsets[j]
        return any(a+4*UNIT <= left and left+TAU+4*UNIT <= b
                   for a, b in segments)

    machines = []
    for machine in range(m):
        perm = rng.sample(jobs, n)
        tiny = perm.pop()
        anchor = perm.pop() if machine else None
        size = len(perm)
        q = rng.randrange(UNIT//4, UNIT+1) if machine else 0
        t = rng.randrange(1, H//4+1)
        ell = horizon-q-t
        p = F(ell, size)
        assert p <= UNIT
        d = {j: ell//size+int(i < ell % size) for i, j in enumerate(perm)}
        assert sum(d.values()) == ell
        assert sum(abs(d[j]-p) for j in perm) <= 4*H
        anchor_start = None
        if machine:
            # The first possible location in each eligible cell suffices.
            locations = {}
            for k in range(size):
                col = cell(anchor, k*p+F(q, 2))
                if col in active-used and inside(col, [(0, horizon)]):
                    locations.setdefault(col, k)
            if not locations:
                return
            col = rng.choice(list(locations))
            used.add(col)
            gap = locations[col]
            anchor_start = gap*p
            starts = [i*p + (q if i >= gap else 0) for i in range(size)]
            segments = [(0, anchor_start), (anchor_start+q, horizon)]
        else:
            # Open a circle inside the regular portion, retaining the trailer.
            cut = rng.randrange(size//3, size*2//3)*p
            starts = sorted((i*p-cut) % horizon for i in range(size))
            segments = [(0, horizon-cut), (horizon-cut, horizon)]

        labels = {j: [cell(j, x+p/2) for x in starts] for j in perm}
        choices = {}
        for job in perm:
            choices[job] = [i for i, col in enumerate(labels[job])
                            if col in active and col not in used and col not in reserve]
            rng.shuffle(choices[job])
        owner = {}

        def insert(job, seen):
            for i in choices[job]:
                if i not in seen:
                    seen.add(i)
                    if i not in owner or insert(owner[i], seen):
                        owner[i] = job
                        return True
            return False

        for job in perm:
            if not insert(job, set()):
                return
        pos = {j: i for i, j in owner.items()}
        for j in perm:
            used.add(labels[j][pos[j]])

        # Delete one main assignment, then fill its row and empty slot
        # by a three-edge exchange using only still available reserve cells.
        available = reserve-used
        nbr = {j: [k for k in perm if labels[j][pos[k]] in available]
               for j in perm}
        paths = [(u, v, y) for u in perm for v in nbr[u] for y in nbr[v]
                 if u in nbr[y] and len({u, v, y}) == 3]
        if not paths:
            return
        u, v, y = rng.choice(paths)
        s, w, z = pos.pop(u), pos.pop(v), pos.pop(y)
        assert labels[u][s] not in reserve
        pos[u], pos[v], pos[y] = w, z, s
        for j in (u, v, y):
            key = labels[j][pos[j]]
            assert key in reserve and key not in used
            used.add(key)
        assert len(set(pos.values())) == size
        tiny_choices = {}
        for i, x in enumerate(starts):
            key = cell(tiny, x)
            if key in reserve and key not in used and inside(key, segments):
                tiny_choices.setdefault(key, i)
        if not tiny_choices:
            return
        key = rng.choice(list(tiny_choices))
        used.add(key)
        tiny_index = tiny_choices[key]
        records = [(starts[pos[j]], 1, j, d[j], starts[pos[j]]+p/2) for j in perm]
        if machine:
            records.append((anchor_start, 1, anchor, q, anchor_start+F(q, 2)))
        records.append((starts[tiny_index], 0, tiny, t, starts[tiny_index]))
        machines.append(sorted(records))

    # Replay true durations on the linear machine orders, independently
    # of any matching calculations. Check all row and column constraints.
    intervals = [[] for _ in jobs]
    largest = F()
    seen = set()
    for order in machines:
        x = 0
        assert sorted(j for _, _, j, _, _ in order) == jobs
        for _, _, j, duration, nominal in order:
            key = cell(j, nominal)
            assert key in active and key not in seen and key in used
            seen.add(key)
            assert 0 < duration <= UNIT
            intervals[j].append((x, x+duration, nominal))
            error = abs(x+F(duration, 2)-nominal)
            largest = max(largest, error)
            assert error <= 12*H
            x += duration
        assert x == horizon
    for seq in intervals:
        seq.sort()
        assert len(seq) == m
        for (_, end, a), (start, _, b) in zip(seq, seq[1:]):
            assert end <= start
            assert b-a >= TAU
    return m*n, largest


def schedules():
    rng = Random(26483)
    total = count = swaps = trials = 0
    largest = F()
    for m in (6, 8, 10, 12, 14):
        for _ in range(3):
            for _ in range(100):
                result = trial(m, rng)
                trials += 1
                if result:
                    break
            assert result is not None
            n, err = result
            total += n
            count += 1
            swaps += m
            largest = max(largest, err)
    print("Full schedules:", count, "trials:", trials, "operations:", total,
          "reserve exchanges:", swaps)
    print("Largest midpoint drift in unit time:", float(largest/UNIT))


if __name__ == "__main__":
    lower_bound()
    lattice()
    small_nibble()
    schedules()
