"""Local integrity checks. No network calls or scientific recomputations."""

import hashlib
import os
import re
import subprocess as sp
import sys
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
    for paper in Path("studies").glob("*/paper.md"):
        body = paper.read_text()
        assert "Proof.lean" not in body, paper
        for certificate in re.findall(r"\bformal/\w+\.lean\b", body):
            assert certificate == f"formal/{paper.parent.name.capitalize()}.lean", paper
            assert Path(certificate).is_file(), paper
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


if __name__ == "__main__":
    import kerr_followup

    checked_files()
    verification()
    kerr_followup.check()
