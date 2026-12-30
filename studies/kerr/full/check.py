"""Verify the stored fixed-spin calculations, two interpolations and predictions."""

from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import sys
import recover
import reference

here = Path(__file__).resolve().parent
sets = [
    ("solver", 9, ["normal", "real", "complex"]),
    ("expanded", 9, ["atoms3", "atoms4", "atoms5"]),
    ("higher", 11, ["spin11a", "spin11b", "spin11c"]),
]


def homogeneous(d, spin):
    """Interpolate the raw t values, then take the residue at t=i symbolically."""
    b = 2 if spin == 9 else 4
    order = spin + b
    n = 2 * order + 1
    p = d["prime"]
    rows = [(int(t), a[2 * spin + 1]) for t, a in d["rows"].items()]
    assert len(rows) > n
    for j in range(len(rows[0][1])):
        nodes = [
            (t, val[j] * pow(1 + t * t, spin, p) * pow(t * t - 1, b, p) % p)
            for t, val in rows
        ]
        c = recover.poly(nodes[:n], p)
        for t, y in nodes[n:]:
            assert sum(a * pow(t, i, p) for i, a in enumerate(c)) % p == y
        assert sum(c[::4]) - sum(c[2::4]) == 0 or (sum(c[::4]) - sum(c[2::4])) % p == 0
        yield (
            (sum(c[1::4]) - sum(c[3::4]))
            * pow(2, -order, p)
            * (-1) ** ((order - 1) // 2 + b // 2)
            % p
        )


def series(row, count):
    # Independently expand the eccentricity dependence after reconstruction.
    root = [Fraction(1)]
    for j in range(count):
        root.append(root[-1] * (2 * j - 3) / (2 * j + 2))
    p, q = [[Fraction(s) for s in row[k]] for k in ("P", "Q")]
    return {
        str(2 * j): str(
            (p[j] if j < len(p) else 0)
            + sum(v * root[j - i] for i, v in enumerate(q[: j + 1]))
        )
        for j in range(count)
    }


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    result = {}
    total = 0
    points = 0
    for name, spin, stems in sets:
        files = [here / "results" / (stem + ".json") for stem in stems]
        ds = [json.loads(path.read_text()) for path in files]
        for d in ds:
            for f, digest in d["hashes"].items():
                assert sha256((here / name / f).read_bytes()).hexdigest() == digest, (
                    name,
                    f,
                )
            assert list(homogeneous(d, spin)) == recover.extract(d, spin), (
                name,
                d["probe"],
            )
        result[name] = {str(k): v for k, v in recover.collect(files, spin).items()}
        print(name, "independent interpolation OK", result[name], flush=True)
        for d in ds:
            n = 0
            probe = d["probe"]
            expected_count = 30 if spin == 9 else 40
            size = 13 if probe < 3 else (16 if probe < 6 else 11)
            assert len(d["rows"]) == expected_count
            for t, a in d["rows"].items():
                assert len(a) == 2 * spin + 2 and all(len(row) == size + 1 for row in a)
                ref = reference.expected(d["prime"], int(t), probe)
                for j in range(min(21, len(a))):
                    for i in range(11):
                        assert a[j][i] == ref[j][i], (
                            name,
                            probe,
                            t,
                            j,
                            2 * i,
                            a[j][i],
                            ref[j][i],
                        )
                        n += 1
            total += n
            points += len(d["rows"])
            print("PASS probe", probe, "published comparisons", n, flush=True)
    family = json.loads((here.parent / "family" / "leading.json").read_text())
    for name, spin, _ in sets:
        row = family["L"][spin]
        assert row["k"] == spin and row["j"] == 2 * spin + 1
        assert result[name] == series(row, len(result[name])), (
            name,
            series(row, len(result[name])),
        )
    predicted = json.loads((here.parent / "predictions.json").read_text())[
        "coefficients_by_power_of_e"
    ]
    for k, v in predicted.items():
        assert result["solver"][k] == result["expanded"][k] == v
    path = here / "reconstructed.json"
    if sys.argv[1:] == ["--save"]:
        path.write_text(json.dumps(result, indent=2) + "\n")
    assert json.loads(path.read_text()) == result
    assert points == 300 and total == 67320
    print(
        "PASS",
        points,
        "points,",
        total,
        "published comparisons, q^9 through e^32, q^11 through e^22",
    )


if __name__ == "__main__":
    main()
