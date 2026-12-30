"""Verify new wave runs against sealed forecasts, the two UNC series and unused nodes."""

from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import ast, json, sys
from functools import lru_cache

here = Path(__file__).resolve().parent
base = here.parent
sys.path.insert(0, str(base / "full"))
import check, reference, transition, recover
from b9_grade import split_outer


def read_json(path):
    return json.loads(path.read_text())


def verify_source(d, folder):
    assert set(d["hashes"]) == {
        "flux.hpp",
        "jet.hpp",
        "kernel.hpp",
        "mst.hpp",
        "orbit.hpp",
        "run.cpp",
        "sweep.py",
    }
    for fn, h in d["hashes"].items():
        assert sha256((folder / fn).read_bytes()).hexdigest() == h, (folder, fn)
    p = d["prime"]
    assert p % 4 == 1 and all(p % i for i in range(2, int(p**0.5) + 1))


@lru_cache(None)
def energy_reference():
    # The original parser coupled the energy dataset to pi=0. Retain
    # the new pi value while independently selecting the energy dataset.
    data = (base / "data" / "E_Flux_EccEq_PN_10_Inf_v2.txt").read_bytes()
    assert (
        sha256(data).hexdigest()
        == "d0477cbbd4831d56d56a5452d22dc7d6eb5a9f33dd0116b0b3014976d889f1dc"
    )
    s = data.decode().split("SeriesData[v, 0, {")[1].rsplit("}", 1)[0]
    s = (
        s.replace("(1 - e^2)^(3/2)", "SqrtE^3")
        .replace("Log[(1 + Sqrt[1 - e^2])/2]", "LogH")
        .replace("Log[1 + Sqrt[1 - e^2]]", "(LogH+Log[2])")
        .replace("Log[281474976710656]", "(48*Log[2])")
        .replace("Log[1 - e^2]", "LogE")
        .replace("Sqrt[1 - e^2]", "SqrtE")
        .replace("^", "**")
    )
    reference.probe = 7
    return [
        reference.read(ast.parse(x, mode="eval").body)
        for x in list(split_outer(s, ","))[:21]
    ]


def joint_ref(d):
    p = d["prime"]
    assert d["probe"] == 7 and p == 709999981
    verify_source(d, here / "joint")
    n = 0
    for t, rows in d["rows"].items():
        la = d["angular"][t]
        assert all(
            len(d[key][t]) == 46 and all(len(r) == 5 for r in d[key][t])
            for key in ("rows", "slow", "angular", "angularSlow")
        )
        t = int(t)
        q = 2 * t * pow(1 + t * t, -1, p) % p
        kap = (t * t - 1) * pow(1 + t * t, -1, p) % p
        targetL = reference.expected(p, t, 7)
        for j, entries in enumerate(energy_reference()):
            er = [0] * 5
            for (e, a, k, b), c in entries.items():
                assert not e % 2
                if e <= 8:
                    er[e // 2] = (
                        er[e // 2]
                        + transition.residue(c, p)
                        * pow(q, a, p)
                        * pow(kap, k, p)
                        * pow(7, b, p)
                    ) % p
            assert er == rows[j], ("E", t, j, er, rows[j])
            assert targetL[j][:5] == la[j], ("L", t, j, targetL[j][:5], la[j])
            n += 10
    return n


def check_ecc(forecast):
    n = 0
    paths = [here / "testdata" / ("ecc" + letter + ".json") for letter in "ABC"]
    for path, (prime, probe, start, ns) in zip(
        paths, [(999999937, 3, 53, 16), (909999997, 4, 69, 15), (809999989, 5, 84, 16)]
    ):
        d = read_json(path)
        verify_source(d, base / "full" / "expanded")
        assert d["prime"] == prime and d["probe"] == probe
        assert set(map(int, d["rows"])) == {
            s * t for s in (-1, 1) for t in range(start, start + ns)
        }
        assert list(check.homogeneous(d, 9)) == recover.extract(d, 9)
        for t, rows in d["rows"].items():
            assert len(rows) == 20 and all(len(r) == 21 for r in rows)
            assert [r[:11] for r in rows] == reference.expected(prime, int(t), probe)[
                :20
            ]
            n += 220
    got = recover.collect(paths)
    assert [got[i] for i in range(0, 41, 2)] == forecast["L9"]
    assert n == 20680
    print("PASS B9", n, "reference comparisons, 21 fractions through e^40")
    print("Fresh terms", {k: v for k, v in got.items() if k > 32})
    return n


def verify_lock():
    for row in (here / "lock.txt").read_text().splitlines():
        digest, path = row.split()
        assert sha256((base / path).read_bytes()).hexdigest() == digest
    forecast = read_json(here / "forecast.json")
    assert (
        sha256((base / "family" / "leading.json").read_bytes()).hexdigest()
        == forecast["basis_sha256"]
    )
    return forecast


def raw_t_limit(rows, p, j, k, b=12):
    """Interpolate the entire signed polynomial in t. Evaluate at sqrt(-1)
    over F_p. This never projects parity and never uses a kappa grid."""
    root = next(
        z for g in range(2, 100) if (z := pow(g, (p - 1) // 4, p)) ** 2 % p == p - 1
    )
    ts = sorted(map(int, rows))
    assert len(ts) > 2 * (k + b)
    out = [0] * 5
    for t in ts:
        mult = pow(1 + t * t, k, p) * pow(t * t - 1, b, p) % p
        for s in ts:
            if t != s:
                mult = mult * (root - s) * pow(t - s, -1, p) % p
        for i, value in enumerate(rows[str(t)][j]):
            out[i] = (out[i] + mult * value) % p
    return [n * pow(2 * root, -k, p) * pow(-2, -b, p) % p for n in out]


def check_joint(forecast):
    d = read_json(here / "testdata" / "joint.json")
    p = d["prime"]
    assert set(map(int, d["rows"])) == {s * t for s in (-1, 1) for t in range(102, 146)}
    n = joint_ref(d)
    assert n == 18480
    saved = read_json(base / "family" / "leading.json")
    for channel, raw, slow, threshold in [
        ("L", "angular", "angularSlow", 20),
        ("E", "rows", "slow", 22),
    ]:
        tables = d[raw]
        for j in range(46):
            cap = max(j // 2, j - threshold)
            for parity in (0, 1):
                k = cap - (cap - parity) % 2
                if k < 0:
                    continue
                a = transition.extract(d, tables, j, k, 10)
                assert a == transition.extract(d, tables, j, k, 12)
                if saved[channel][k]["j"] > j:
                    assert not any(a), (channel, k, j)
        for k in range(46 - threshold):
            row = saved[channel][k]
            j = row["j"]
            vals = forecast[channel].get(str(k), list(check.series(row, 5).values()))
            target = [transition.residue(x, p) for x in vals]
            observed = transition.extract(d, tables, j, k)
            assert target == observed, (channel, k, j, target, observed)
            assert raw_t_limit(tables, p, j, k) == target, (channel, k, j, "signed t")
            if k > threshold:
                assert j == k + threshold and observed[2] and not any(observed[:2])
                assert observed == transition.extract(d, d[slow], j, k)
                print(
                    "PASS",
                    channel,
                    "q^" + str(k),
                    "v^" + str(j),
                    "e^4:",
                    vals[2],
                    "residues:",
                    observed,
                )
        print(
            "PASS",
            channel,
            "all leading terms through spin",
            45 - threshold,
            "at e^0,2,4,6,8",
        )
    print("PASS joint energy and angular", n, "reference comparisons")
    return n


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    forecast = verify_lock()
    if len(sys.argv) == 2 and sys.argv[1] != "--ecc":
        print("PASS joint controls", joint_ref(read_json(Path(sys.argv[1]))))
    else:
        count = check_ecc(forecast)
        if "--ecc" not in sys.argv:
            count += check_joint(forecast)
            assert count == 39160
            print("PASS 182 production points, 39160 published comparisons")
