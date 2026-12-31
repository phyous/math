"""Single source for the GitHub index, the website and the study guides."""

import json
import re
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
repo = "https://github.com/phyous/math"
site = "https://phyous.github.io/math/"
release = "https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean"
tracker = "https://math.mit.edu/~drew/gln/"
records = json.loads((root / "catalog.json").read_text())
sources = json.loads((root / "sources.json").read_text())
groups = {
    "input": (
        "Conditional claims",
        "A claim uses the release",
        "A specific hypothesis is needed for part of the result. The concrete examples and numerical checks can still be examined separately.",
    ),
    "extension": (
        "Stronger estimates",
        "A stronger prediction",
        "The example works on its own. Additional assumptions help predict what happens at a much larger scale.",
    ),
    "equivalence": (
        "Proposed equivalences",
        "Two ways to ask one question",
        "We argue that a particular error bound would imply a version of the Riemann hypothesis and vice versa. Testing finite cases leaves the infinite question open.",
    ),
    "independent": (
        "Independent studies",
        "Independent of the release",
        "These studies use existing mathematics. The release inspired the search. None of its proposed theorems is needed for these arguments.",
    ),
    "replication": (
        "Reproductions",
        "Prior results",
        "We later found earlier public solutions. We kept our derivations and checks here for comparison and excluded them from the research count.",
    ),
    "observations": (
        "Telescope observations",
        "Observational evidence",
        "We added earlier work on real telescope images as a companion. The candidates still need follow-up.",
    ),
}


tallies = Counter(d["relation"] for d in records)
linked = sum("statement" in d for d in records)
studies = len(records) - tallies["observations"] - tallies["replication"]
replications = str(tallies["replication"]) + (
    " reproduction" if tallies["replication"] == 1 else " reproductions"
)


def lean(k):
    return "studies/kerr/formal" if k == "kerr" else f"formal/{k.capitalize()}.lean"


def proof(k):
    if k == "kerr":
        return "studies/kerr/publication/README.md"
    if (root / f"studies/{k}/paper.md").exists():
        return f"studies/{k}/paper.md"
    if (root / f"studies/{k}/note.md").is_file():
        return f"studies/{k}/note.md"
    return f"studies/{k}/paper/paper.tex"


def manuscript(k):
    if (root / f"studies/{k}/paper.md").exists():
        return f"studies/{k}/paper.md"
    return f"studies/{k}/paper/" + ("verification.tex" if k == "kerr" else "paper.tex")


def url(f):
    return f"{repo}/{'tree' if (root / f).is_dir() else 'blob'}/main/{f}"


def snapshot(k):
    s = sources[k]
    return f"https://github.com/{s['origin']}/tree/{s['commit']}"


def formal_files(k):
    return sorted((root / lean(k)).glob("*.lean")) if k == "kerr" else [root / lean(k)]


def count(k):
    return sum(len(re.findall(r"(?m)^theorem \w+", p.read_text())) for p in formal_files(k))


def check():
    assert len(records) == len({d["id"] for d in records}) >= 19
    assert set(tallies) == set(groups) and tallies["observations"] == 1
    assert {d["id"] for d in records} == {
        p.name for p in (root / "studies").iterdir() if p.is_dir() and p.name != "source"
    }
    assert {d["id"] for d in records} | {"collection"} == {
        p.stem for p in (root / "docs/papers").glob("*.pdf")
    }
    for d in records:
        k = d["id"]
        assert (d["relation"] in ("input", "equivalence", "extension")) == ("statement" in d)
        if d["relation"] == "replication":
            assert d["precedent"].startswith("https://")
        assert (k in sources) == ("original" in d)
        for p in [
            lean(k),
            proof(k),
            manuscript(k),
            f"docs/papers/{k}.pdf",
            f"studies/{k}/README.md" if "replay" not in d else f"studies/{k}/paper.md",
        ]:
            assert (root / p).exists(), p
        assert d["topic"] in {"Mathematics", "Physics", "Engineering", "Astronomy"}
        assert count(k) > 0
        if "replay" in d:
            for f in ["review.md", "paper.md", "check.py", "SHA256SUMS"]:
                assert (root / "studies" / k / f).is_file(), (k, f)
            assert len(d["test"]) > 40 and len(d["proof"]) > 40 and d["replay"]
    assert (root / "docs/papers/collection.pdf").exists()
