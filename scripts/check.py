"""Local integrity checks. No network calls or scientific recomputations."""

import csv
import hashlib
import os
import re
import subprocess as sp
import sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

root = Path(__file__).resolve().parents[1]
os.chdir(root)
if not __debug__:
    raise SystemExit("Keep Python assertions enabled.")


def checked_files():
    n = 0
    for m in sorted(Path("studies").glob("*/SHA256SUMS")):
        for line in m.read_text().splitlines():
            if not line.strip():
                continue
            digest, file = line.split(maxsplit=1)
            f = m.parent / file.lstrip("*")
            assert f.resolve().is_relative_to(m.parent.resolve()) and not f.is_symlink()
            assert hashlib.sha256(f.read_bytes()).hexdigest() == digest, f
            n += 1
    print(n, "archived research files checked")


def verification():
    sources = sorted(Path("formal").glob("*.lean")) + sorted(
        Path("studies/kerr/formal").glob("*.lean")
    )
    assert Path("Collection.lean").read_text() == "".join(
        "import " + ".".join(p.with_suffix("").parts) + "\n" for p in sources
    )
    total = 0
    for p in sources:
        text = p.read_text()
        assert not re.search(
            r"\b(sorry|admit|axiom|native_decide|unsafe|extern|implemented_by)\b|decide\s+\+native",
            text,
        ), p
        names = re.findall("(?m)^theorem (\\w+)", text)
        assert names and sorted(names) == sorted(re.findall("(?m)^#print axioms (\\w+)", text)), p
        total += len(names)
    print(len(sources), "Lean files,", total, "theorems with axiom reports")
    if "--lean" in sys.argv:
        for p in sources:
            # Run Lean directly too, avoiding a stale Lake build log.
            log = sp.check_output(["lean", str(p)], text=True, stderr=sp.STDOUT)
            assert "sorryAx" not in log and "warning:" not in log, log
            reports = [s for s in log.splitlines() if "axiom" in s]
            assert len(reports) == p.read_text().count("#print axioms "), p
            for line in reports:
                if "does not depend on any axioms" in line:
                    continue
                assert "depends on axioms: [" in line, line
                assert set(line.split("[")[1].rstrip("]").split(", ")) <= {
                    "propext",
                    "Classical.choice",
                    "Quot.sound",
                }, line
        print("Lean replay passed. Only standard axioms appeared.")
    spec = spec_from_file_location("roman", root / "studies/roman/check.py")
    roman = module_from_spec(spec)
    spec.loader.exec_module(roman)
    assert roman.lean_data() in Path("formal/Roman.lean").read_text()
    roman.main()

    def rows(s):
        with (root / "studies" / s).open() as f:
            return list(csv.DictReader(f))

    for row in rows("antennas/census/reliability.csv")[:4]:
        assert (
            "[" + row["layout"].replace(" ", ",") + "]" in Path("formal/Antennas.lean").read_text()
        )
    ref = Path("formal/Cell.lean").read_text()
    counts = [
        r["upper_boxes"]
        for r in rows("cell/grid.csv")
        if r["size"] == "4" and r["choices"] != "tested"
    ]
    assert "[" + ",".join(counts) + "]" in ref
    assert next(r["lo_ticks"] for r in rows("cell/bounds.csv") if r["case"] == "five") in ref
    assert len(rows("waves/shell81.csv")) == 102
    from collections import Counter
    from fractions import Fraction

    c = Counter(
        (
            tuple(sorted(abs(int(r[k])) for k in ["kx", "ky", "kz"])),
            Fraction(r["weight"]) * 15052800,
        )
        for r in rows("waves/shell81.csv")
    )
    assert len(c) == 4
    for ((x, y, z), num), n in c.items():
        assert f"⟨{x},{y},{z},{n},{num}⟩" in Path("formal/Waves.lean").read_text()
    assert rows("ring/survey.csv")[0]["p"] == "149"
    print("Matched the Roman, antenna, shape and angular-sampling inputs.")


if __name__ == "__main__":
    import kerr_followup

    checked_files()
    verification()
    kerr_followup.check()
