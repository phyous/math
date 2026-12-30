"""Check the finite interpolation envelope on the existing transition probes.

The archive is development data. This test makes no use of predicted flux values.
Only the standard library is needed. Run python3 publication/bounds/check.py.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def fit(xs, values, p):
    """All-node Newton interpolation, returning low degree first."""
    poly = [0] * len(xs)
    basis = [1]
    for x, value in zip(xs, values, strict=True):
        a = b = 0
        for i in range(len(basis) - 1, -1, -1):
            a = (a * x + poly[i]) % p
            b = (b * x + basis[i]) % p
        delta = (value - a) * pow(b, -1, p) % p
        for i, c in enumerate(basis):
            poly[i] = (poly[i] + delta * c) % p
        basis = [
            (left - x * right) % p
            for left, right in zip([0] + basis, basis + [0], strict=True)
        ]
    return poly


def check(rows, p, channel, name, pad=12):
    ts = sorted(int(t) for t in rows if int(t) > 0)
    xs = [(t * t - 1) * pow(1 + t * t, -1, p) % p for t in ts]
    qs = [2 * t * pow(1 + t * t, -1, p) % p for t in ts]
    assert len(set(xs)) == len(ts)
    assert all((x * x + q * q) % p == 1 and x and q for x, q in zip(xs, qs))
    probe = rows[str(ts[0])]
    max_pole = count = 0
    T = 20 if channel == "L" else 22
    for j, row in enumerate(probe):
        cap = max(j // 2, j - T)
        allowed = max(0, (j - 13) // 3)
        for parity in (0, 1):
            k = cap - (cap - parity) % 2
            top = pad + k - parity
            assert top + 1 < len(ts)
            for h in range(len(row)):
                ys = [
                    pow(x, pad, p)
                    * (rows[str(t)][j][h] + (-1) ** parity * rows[str(-t)][j][h])
                    * pow(2 * (q if parity else 1), -1, p)
                    % p
                    for t, x, q in zip(ts, xs, qs, strict=True)
                ]
                coeff = fit(xs, ys, p)
                bad = [
                    i - pad
                    for i, a in enumerate(coeff)
                    if a and (i < pad - allowed or i > top or k < 0)
                ]
                assert not bad, (name, j, parity, h, bad)
                pole = next((pad - i for i, a in enumerate(coeff[:pad]) if a), 0)
                max_pole = max(max_pole, pole)
                count += 1
    print(f"{name:17}  {count:3} fits  largest observed pole {max_pole}")
    return count


def finite_count():
    # Search for possible exceptions to the pole bound with only the coarse
    # support of the two branches. N is counted in Y powers. A and J are
    # residual degrees after taking out one branch and s frequency shifts.
    exceptions = set()
    slow_exceptions = set()
    for ell in range(2, 25):
        N = 2 * ell + 1
        baseline = 2 * (ell - 2)
        for branch in (2, 3):
            for s in range(1, 16):
                for a in range(23):
                    for j in range(46):
                        D = baseline + branch * N + 3 * s + 2 * a + j
                        if D <= 45 and D < 13 + 3 * s:
                            exceptions.add((ell, branch, a, j))
        for a in range(23):
            for j in range(3, 46):
                if 6 * ell - 2 + 3 * j + a <= 20:
                    slow_exceptions.add((ell, a, j))
    assert exceptions == {(2, 2, 0, j) for j in (0, 1, 2)} | {(2, 2, 1, 0)}
    assert slow_exceptions == {(2, a, 3) for a in (0, 1)}
    print("PASS finite count of possible low-order exceptions")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    finite_count()
    total = 0
    stems = (
        "front9", "front10", "front11", "energy12", "energy13", "energy14",
        "nolog", "nologE",
    )
    for stem in stems:
        data = json.loads((ROOT / "full" / "results" / (stem + ".json")).read_text())
        channel = "L" if data["probe"] < 12 else "E"
        for kind in ("rows", "slow"):
            if kind in data:
                total += check(data[kind], data["prime"], channel, stem + "/" + kind)

    joint = json.loads((ROOT / "publication/testdata/joint.json").read_text())
    for kind in ("rows", "slow", "angular", "angularSlow"):
        channel = "L" if kind.startswith("angular") else "E"
        total += check(joint[kind], joint["prime"], channel, "joint/" + kind)

    assert total == 7296
    print("PASS", total, "Laurent support checks")


if __name__ == "__main__":
    main()
