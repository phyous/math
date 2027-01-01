"""Finite patterns with a nontranslation-invariant preparation on the full line."""
from itertools import combinations


def layer(state):
    # Even control, left odd target, diagonal sign between even sites.
    sign, sites = state
    flips = {i-1 for i in sites if i % 2 == 0}
    phases = sum(i+2 in sites for i in sites if i % 2 == 0)
    return sign*(-1)**phases, sites ^ flips


def action(state):
    sign, sites = layer(state)
    return layer((sign, {i+1 for i in sites}))


def swap(s, t):
    (sa, a), (sb, b) = s
    return ((sa*sb, {i for i in a if i <= t} | {i for i in b if i > t}),
            (1, {i for i in b if i <= t} | {i for i in a if i > t}))


def both(s):
    a, b = map(action, s)
    return (a[0]*b[0], a[1]), (1, b[1])


def test():
    splits = blank = noncommuting = displaced = 0
    for count in (1, 2, 3, 4):
        for row in combinations(range(-7, 8), count):
            start, end = row[0], row[-1]
            vector = (1, set(row))
            sign, out = action(vector)
            shifted = min(out)
            assert abs(shifted-start-1) <= 2, "position spread"
            displaced += shifted != start+1
            state = (vector, (1, set()))
            for width in (1, 2, 3, 5, 7, 8, 13):
                cuts = set(range(start, start+width))
                after = set(range(shifted, shifted+width))
                assert len(cuts ^ after) == 2*min(width, abs(shifted-start)), "disagreement count"

                busy = 0
                for t in cuts:
                    s = swap(state, t)
                    assert swap(s, t) == state, "swap is involution"
                    if end-start >= width:
                        assert s[0][1] and s[1][1], "both copies excited"
                    hits = any(abs(i-t) <= 3 for i in row)
                    busy += hits
                    mismatch = both(s) != swap(both(state), t)
                    noncommuting += mismatch
                    if not hits:
                        assert not mismatch, "blank seam commutation"
                        blank += 1
                    splits += 1
                assert busy <= 7*count, "seam cost"
    assert blank and noncommuting and displaced, "motion and commutator controls"
    print(f"{splits} marked cuts, {blank} blank, {noncommuting} noncommuting, {displaced} displaced patterns")


if __name__ == "__main__":
    test()
