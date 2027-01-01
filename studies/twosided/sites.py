"""Independent optional arithmetic audit of the unchanged site laws in [V].

Run python3 sites.py PATH/Integer-3SUM-source.zip using the archive from
virgito/integer-3sum at 2362fd2746a82000f27634b9adcf63910d61816e.
Read exactly the two pinned JSON members. Never extract or run files.
"""

import hashlib
import json
import sys
import zipfile
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, isqrt


def inputs(filename):
    fingerprints = {
        "laws": "e52e7714b8b367cea996874504e10bc4238982e2223cf33a91f921180dc3833d",
        "rows": "92b8afc75b8443c4b1e4090c0e1863a3a448a684c8cde5a74dfbd60f7ee13ff3",
    }
    with zipfile.ZipFile(filename) as archive:
        for stem, digest in fingerprints.items():
            info = archive.getinfo("appendix/retuned/" + stem + ".json")
            assert info.file_size < 10000
            raw = archive.read(info)
            assert hashlib.sha256(raw).hexdigest() == digest
            yield json.loads(raw)


SCALE = 10**50


def eighth_log(v):
    """Return ln(v)/8 in units 10^-50 for 1<=v<=2, error <10^-42 in real units."""
    assert 1 <= v <= 2
    w = isqrt(isqrt(isqrt((SCALE**8 * v.numerator) // v.denominator))) - SCALE
    assert 0 <= w * 1000 < 91 * SCALE
    # ln(1+u), 0 <= u < .091. Root error <= one unit. The power errors
    # stay below two units by induction, so summand errors are below three.
    p = w
    total = 0
    for j in range(1, 41):
        total += (1 if j % 2 else -1) * (p // j)
        p = p * w // SCALE
    assert Q(91, 1000) ** 41 / 41 + Q(121, SCALE) < Q(1, 10**42)
    return total


DEN = eighth_log(Q(2))
assert DEN > SCALE // 12


@lru_cache(maxsize=None)
def lg(v):
    """Absolute error < 2e-35, including rounding the final quotient."""
    v = Q(v)
    assert v > 0
    e = v.numerator.bit_length() - v.denominator.bit_length()
    if v < Q(2) ** e:
        e -= 1
    num = eighth_log(v / Q(2) ** e)
    return e + Q((num * 10**35) // DEN, 10**35)


def margin(label, value, minimum=0):
    # Each displayed comparison is a linear combination of logarithms
    # with total absolute coefficient below 100, even after substitution.
    print(label, f"{float(value):.15g}")
    assert value > Q(minimum) + Q(1, 10**28), label


def entropy(prob):
    assert sum(prob) == 1 and min(prob) > 0
    return -sum(z * lg(z) for z in prob)


def divergence(p, q):
    assert len(p) == len(q) and sum(p) == sum(q) == 1
    return sum(x * lg(x / y) for x, y in zip(p, q))


def symmetries():
    """Generate affine maps by ordered images of an affine basis."""
    point = list(product(range(3), repeat=2))
    maps, shifts = [], []
    for (a, b), (c, d), (x, y) in product(point, repeat=3):
        if (a * d - b * c) % 3 == 0:
            continue
        perm = tuple(
            3 * ((x + a * i + c * j) % 3) + (y + b * i + d * j) % 3 for i, j in point
        )
        assert sorted(perm) == list(range(9))
        maps.append(perm)
        if (a, b, c, d) == (1, 0, 0, 1):
            shifts.append(perm)
    assert len(set(maps)) == 432 and len(set(shifts)) == 9
    return maps, shifts


def images(maps, x):
    return Counter(sum(1 << a for b, a in enumerate(p) if x & (1 << b)) for p in maps)


def check(filename):
    data, rows = inputs(filename)
    mass = list(map(Q, data["mass"]))
    M = sum(mass)
    prior = [m / M for m in mass]
    g, ell, T, H, v, gamma = (
        Q(data[key]) for key in ("g", "ell", "T", "H", "v", "credit")
    )
    X, B, u = 1 + ell, T + 9 * M, 1 - g
    assert (X, B, H, v, gamma, u) == tuple(
        map(
            Q,
            [
                "1.247710520929772",
                "1.870861709648380",
                ".363886273214607",
                ".376872699184427",
                ".000010798151308",
                ".376866154731082",
            ],
        )
    )
    assert H < g and T < 1 - H and 0 < gamma < 3 * M - v + T
    masks = [1, 11, 79, 95]
    classes = range(4)
    count = int.bit_count
    sizes = list(map(count, masks))
    affine, shifts = symmetries()
    group = {}
    orbits = []
    for word in range(512):
        if word not in group:
            orb = set(images(affine, word))
            assert not orb.intersection(group)
            group.update(dict.fromkeys(orb, len(orbits)))
            orbits.append(orb)
    print("orbit sizes", [len(orb) for orb in orbits])
    assert len(orbits) == 14 and len(group) == 512
    fair = [Q(len(orb), 512) for orb in orbits]
    occ = [Q(0)] * len(orbits)
    tilted = [Q(0)] * len(orbits)
    R = S = hR = hS = I = kappa = meanlog = Q(0)
    recv = []
    send = []
    for i, mask in enumerate(masks):
        k, n = sizes[i], 9 - sizes[i]
        J = [list(map(Q, row)) for row in data["joint"][i]]
        assert all(len(row) == k + 1 and min(row) > 0 for row in J) and len(J) == n + 1
        A = list(map(sum, J))
        C = list(map(sum, zip(*J)))
        send.append(C)
        hR += mass[i] * entropy(A)
        hS += mass[i] * entropy(C)
        I += mass[i] * (entropy(A) + entropy(C) - entropy(sum(J, [])))
        S += mass[i] * (entropy(C) + sum(p * lg(comb(k, j)) for j, p in enumerate(C)))
        adj = {
            x: value + 10**9
            for x, value in zip(
                [z for z in range(512) if not (z & mask)], rows[i], strict=True
            )
        }
        norm = [sum(vv for x, vv in adj.items() if count(x) == w) for w in range(n + 1)]
        prob = {x: Q(vv, norm[count(x)]) for x, vv in adj.items()}
        pr = {x: c * A[count(x)] for x, c in prob.items()}
        R += mass[i] * entropy(list(pr.values()))
        recv.append(pr)
        r, y, c, Z = map(Q, data["scores"][i])
        assert min(r, y, c, Z) > 0 and max(r, y, c) <= 1
        scores = {}
        for w, b in product(range(n + 1), range(k + 1)):
            h = (
                r ** (w * (n - w))
                * y ** (b * (k - b))
                * c ** (w * (k - b) + b * (n - w))
            )
            scores[w, b] = h * Z
            kappa -= 2 * mass[i] * J[w][b] * lg(h)
            meanlog += 2 * mass[i] * J[w][b] * lg(h * Z)
        for word in range(512):
            x = word & ~mask
            w, b = count(x), count(word & mask)
            ow = group[word]
            occ[ow] += prior[i] * prob[x] * J[w][b] / comb(k, b)
            tilted[ow] += prior[i] * scores[w, b] / len(orbits[ow])
    margin("R + T - X", R + T - X, "1.00109e-13")
    margin("conditional source", S - I - g, "9.81207e-14")
    margin("shared row", hR - H)
    margin("shared source", hS - I - H, "9.90970e-14")
    margin("orbit credit", M * divergence(occ, fair) - gamma, "1.00109e-13")
    margin("private address", 1 - H - v)
    cost = sum(
        mass[i] * lg(9 / (1 + 8 * Q(2) ** (-((2 * (9 - sizes[i]) + 2) // 3))))
        for i in classes
    )
    margin("coincidence", cost - (v - T))
    F = sum(m * k for m, k in zip(mass, sizes))
    margin("same-tag completion", 2 + ell - R - F - v)
    cover = meanlog - M * lg(sum(p * t * t for p, t in zip(fair, tilted)))
    assert kappa + Q("1e-28") < Q(".014940") and cover - Q("1e-28") > Q(".0000238879")
    margin("different-tag completion", 2 + ell - B - v + cover, "5.01598e-13")

    def kernel(dynamic, factors):
        """Receiver class i maps to donor mask and donor class, with rate weights."""
        group_maps = affine if dynamic else shifts
        img = [images(group_maps, m) for m in masks]
        for i in classes:
            terms = []
            for j in classes if dynamic else [i]:
                weight = prior[j] * factors[j] / factors[i] if dynamic else Q(1)
                for b, cnt in img[j].items():
                    d = count(masks[i] & b)
                    terms.append((j, b, d, weight * cnt / len(group_maps)))
            yield terms

    def view(dynamic):
        trial = [list(map(Q, x)) for x in data["alt2" if dynamic else "alt1"]]
        charge = sum(mass[i] * divergence(send[i], trial[i]) for i in classes)

        @lru_cache(maxsize=None)
        def ok(j, d, a):
            return sum(
                comb(d, h) * trial[j][a + h] / comb(sizes[j], a + h)
                for h in range(d + 1)
            )

        for i, terms in enumerate(kernel(dynamic, list(map(Q, data["Y"])))):
            weights = Counter()
            for j, b, d, wt in terms:
                weights[j, b & ~masks[i], d] += wt
            for row, p in recv[i].items():
                agree = sum(
                    wt * ok(j, d, count(row & b)) for (j, b, d), wt in weights.items()
                )
                charge += mass[i] * p * lg(agree)
        return R + S + v + (T if dynamic else 0) + charge

    margin("unchanged views", X + g - view(False), "4.06576e-13")
    margin("changed views", X + g - view(True), "4.00520e-13")

    def moment(a, factors):
        a = Q(a)

        def rate(dynamic):
            res = v if dynamic else v - T
            for i, terms in enumerate(kernel(dynamic, factors)):
                moment = sum(wt * a ** (sizes[i] - d) for j, b, d, wt in terms)
                res += mass[i] * lg(moment)
            return res

        return max(0, rate(False), rate(True))

    for a, h, slack in [(".99", ".395", ".00019598"), ("1.01", ".55", ".00196665")]:
        margin(
            "tail " + h, 2 + ell - B - moment(a, [Q(1)] * 4) + Q(h) * lg(Q(a)), slack
        )
    L2 = moment(2, list(map(Q, ["1", "1.521134", "2.370638", "2.997747"])))
    D = Q(".185461350001")
    assert 0 < D < v
    margin("left outside interval before saving", 2 - (1 + T + L2))
    margin("middle left before saving", 2 - (1 + Q(".55") + kappa + v + T))
    margin("middle right before saving", 2 - (B - Q(".395") + kappa + v + u - ell))
    margin("equal addresses before saving", 2 - (B + kappa))
    print(
        "Maximum remaining correction exponent before implementation losses",
        float(2 - D),
    )


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(
            "Run python3 sites.py PATH/Integer-3SUM-source.zip with assertions enabled"
        )
    check(sys.argv[1])
