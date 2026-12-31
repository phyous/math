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
        "The core result stands on its own. Additional assumptions extend the prediction to a wider range or make it more precise.",
    ),
    "equivalence": (
        "Proposed equivalences",
        "Two ways to ask one question",
        "We propose two-way links between measurable quantities and specific statements in number theory. Testing finite cases leaves the infinite question open.",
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


# Each entry gives a plain-language starting point and a specific source for comparison.
highlights = {
    "kerr": (
        "Black holes",
        "A candidate formula predicts a piece of the angular momentum carried away by gravitational waves. An outside calculation agrees at all 23 places tested, including two beyond our checks.",
        "Jordan’s comparison",
        "https://github.com/dexes-org/skydex/blob/9b9cd706ecd8d8ae8658e5cd13e5c663642a093a/findings/followups/kerr-flux-b9/independent-ode-check-e44-and-slow-21-branch.md",
    ),
    "antennas": (
        "Antennas",
        "Four layouts of 20 receivers keep every spacing from 1 to 72 after any one interior receiver fails. Try removing one in the demo.",
        "Earlier design · Table 6",
        "https://arxiv.org/pdf/2507.10706",
    ),
    "echo": (
        "Wave sensing",
        "In one model, 1,024 wave patterns look identical to a grid of sensors. Comparing pairs of nearby readings tells all of them apart.",
        "Where the release enters",
        "https://github.com/phyous/math/blob/main/studies/source/APPLICATIONS.md#echo",
    ),
    "formation": (
        "Robot swarms",
        "To line up 16 robots in three groups of 2, 12 and 2, eight programs suffice in the symmetric case. Move just one end farther away and it takes nine.",
        "Open question 3",
        "https://arxiv.org/pdf/2304.02212v4#page=27",
    ),
    "conecenters": (
        "Wave imaging",
        "We found a receiver layout where adding either of two sensors leaves a blind spot, but adding both eliminates it. This challenges one direction of a published conjecture.",
        "Conjecture 3.3 · p. 1047",
        "https://content.ems.press/assets/public/full-texts/serials/jst/7/4/15151/online/10.4171-jst-185.pdf#page=9",
    ),
    "starbands": (
        "Starspots",
        "When different latitudes rotate at different speeds, one color can hide an entire spot pattern. Two suitable colors reveal the parts of the map that vary with longitude in our model.",
        "Earlier work on stellar maps",
        "https://arxiv.org/abs/2102.00007",
    ),
    "dissipation": (
        "Thermodynamics",
        "We give a rule for combining two kinds of sensor readings to estimate how irreversible a process is, even when the sensor misses some changes.",
        "Conjectured bound · C10",
        "https://arxiv.org/pdf/2612.12007v1#page=16",
    ),
    "lattice": (
        "Crystal grids",
        "A test that detects a grid’s mirror image also leads to a new way to express a conjecture about how evenly different grids spread out.",
        "The Ramanujan connection",
        "https://github.com/phyous/math/blob/main/studies/source/APPLICATIONS.md#lattice",
    ),
    "ghost": (
        "False stars",
        "In a model camera, a false star stays visible however long we average the images. We calculated how bright that false signal can be.",
        "Detector model",
        "https://arxiv.org/abs/2208.10350",
    ),
    "selection": (
        "Machine learning",
        "For a linear model with six inputs, how much accuracy do you give up by training on just eight examples? We give an exact worst-case answer when you can choose and reweight them.",
        "COLT 2025 · Question 2",
        "https://proceedings.mlr.press/v291/hanneke25e.html",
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
    assert set(highlights) <= {
        d["id"] for d in records if d["relation"] not in {"replication", "observations"}
    }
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
