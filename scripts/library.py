"""Single source for the GitHub index, the website and the study guides."""

import json
import re
from collections import Counter
from pathlib import Path

from impact import CLAIMS, TESTS, assess

root = Path(__file__).resolve().parents[1]
repo = "https://github.com/phyous/math"
site = "https://phyous.github.io/math/"
release = "https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean"
tracker = "https://math.mit.edu/~drew/gln/"
records = json.loads((root / "catalog.json").read_text())
sources = json.loads((root / "sources.json").read_text())
earlier = json.loads((root / "earlier.json").read_text())
edition = f"{repo}/tree/{earlier['tag']}"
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
        "These studies need none of the proposed theorems in gln. They draw on separate questions in mathematics, science and engineering.",
    ),
}


series = {
    "openai": ("OpenAI · 31 Dec 2026", "https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/"),
    "pebbling": ("Graph pebbling", "https://github.com/Appozai/Graph-Pebbling/"),
}
roles = {
    "extension": "What the new result adds",
    "conditional": "Which claims we assume",
    "inspiration": "Where the question came from",
    "method": "How we adapted the method",
}


def series_key(d):
    if "releaseRole" not in d:
        return ""
    assert d["releaseRole"] in roles, d["id"]
    key, = (k for k, (_, link) in series.items() if d["sourceLink"].startswith(link))
    return key


active_series = {key: label for key, (label, _) in series.items()
                 if any(series_key(d) == key for d in records)}


# Each entry gives a plain-language starting point and a specific source for comparison.
highlights = {
    "corner": (
        "Averaging over rotations",
        "For this family of positive samples, six is the last degree at which every polynomial in rotation matrix entries can be integrated exactly.",
        "Open question · Problem 6.1",
        "https://alco.centre-mersenne.org/item/10.5802/alco.441.pdf#page=24",
    ),
    "altitude": (
        "Hypercube paths",
        "In every edge order on a hypercube, the longest increasing path grows at least linearly in the dimension. The constant improves the older bound only beyond a million dimensions.",
        "Growth question · Kulamarva",
        "https://arxiv.org/abs/2612.43876",
    ),
    "seismic": (
        "Earthquake forecasts",
        "Including the target earthquake in its own score can imitate a useful forecast. An eight-region audit tests both ways of aligning events.",
        "Event windows · Sarkar and Biswas",
        "https://arxiv.org/abs/2601.08356v3",
    ),
    "thaw": (
        "Planetary climate",
        "A stable climate cycle can give a positive estimate in a test for chaos after 12.5 million simulated years.",
        "Figure 2 · Langbert, Apai and Malhotra",
        "https://arxiv.org/abs/2607.12972v1",
    ),
    "ballots": (
        "Committee elections",
        "A finite pair of elections reveals why scoring only how many winners each voter approves can never guarantee a particular equal-budget rule.",
        "Committee scores · Peters and Skowron",
        "https://arxiv.org/abs/1911.11747v3",
    ),
    "timetable": (
        "Repeating timetables",
        "When a fixed number of events touch every rule, the best timetable can be found in polynomial time even if the period is a huge number.",
        "Original question · Lindner and Reisch",
        "https://doi.org/10.1007/s10951-021-00719-1",
    ),
    "radii": (
        "Neutron stars",
        "A two-solar-mass star raises the minimum radius of a lighter star in a simple fluid model only when both are on the same stable branch.",
        "Compactness · Rezzolla and Ecker",
        "https://doi.org/10.21468/SciPostPhys.20.1.014",
    ),
    "dissipation": (
        "Thermodynamics",
        "A rule for combining two kinds of sensor readings to estimate how irreversible a process is, even when the sensor misses some changes.",
        "Conjectured bound · C10",
        "https://arxiv.org/pdf/2612.12007v1#page=16",
    ),
    "quadratures": (
        "Quantum uncertainty",
        "The sharp uncertainty limit at a fixed covariance, including when it can be reached and when states can only approach it.",
        "Equation 29 · Walborn and Cerf",
        "https://arxiv.org/abs/2612.43831v1",
    ),
    "tradewelfare": (
        "Market design",
        "In a Bayesian trade model, a guarantee of three quarters of efficient gains is the best uniform limit for deterministic trade when two seller costs are equally likely.",
        "Bayesian case · Conitzer",
        "https://arxiv.org/abs/2610.08795v1",
    ),
    "precisiongap": (
        "Quantum precision",
        "A matrix bound can underestimate the variance cost of measuring copies individually by an arbitrarily large factor.",
        "Matrix bounds · Das and coauthors",
        "https://arxiv.org/abs/2405.09622",
    ),
    "formation": (
        "Robot swarms",
        "To line up 16 robots in three groups of 2, 12 and 2, eight programs suffice in the symmetric case. Move just one end farther away and it takes nine.",
        "Open question 3",
        "https://arxiv.org/pdf/2304.02212v4#page=27",
    ),
}

tallies = Counter(d["relation"] for d in records)
linked = sum("statement" in d for d in records)
studies = len(records)
impacts = Counter(d["impact"] for d in records)
significant, minor = impacts["significant"], impacts["minor"]
subjects = list(
    dict.fromkeys(
        ["Physics", "Astronomy", "Engineering", "Mathematics"]
        + sorted({d["topic"] for d in records})
    )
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
    ids = {d["id"] for d in records}
    assert ids.isdisjoint(series) and set(series).isdisjoint(groups)
    for d in records:
        if any(d.get("sourceLink", "").startswith(link) for _, link in series.values()):
            assert series_key(d), d["id"]
    assert [x["impact"] for x in records] == ["significant"] * significant + ["minor"] * minor
    scores = [d["impactRating"] for d in records]
    assert scores[:significant] == sorted(scores[:significant], reverse=True)
    assert scores[significant:] == sorted(scores[significant:], reverse=True)
    assert len({d["impactReason"] for d in records}) == len(records)
    assert len({d["scopeNote"] for d in records}) == len(records)
    for d, score in zip(records, scores, strict=True):
        assert type(score) is int
        assert d["claimKind"] in CLAIMS and d["testKind"] in TESTS, d["id"]
        assert 42 <= len(d["scopeNote"].strip()) <= 350, d["id"]
        if d["claimKind"] in {"conditional", "proposal"}:
            assert d["impactProfile"]["advance"] <= 2 and d["impact"] == "minor", d["id"]
        assert assess(d["impactProfile"]) == (score, d["impact"]), d["id"]
        assert 40 <= len(d["impactReason"].strip()) <= 390, d["id"]
    assert set(highlights) <= {d["id"] for d in records if d["impact"] == "significant"}
    assert len(records) == len({d["illustration"] for d in records})
    assert set(highlights) <= ids
    assert len(records) == len(ids)
    assert set(tallies) == set(groups)
    assert not ids & set(earlier["removed"])
    assert set(earlier["pointers"]) | {d["id"] for d in earlier["withdrawn"]} <= set(
        earlier["removed"]
    )
    folders = {p.name for p in (root / "studies").iterdir() if p.is_dir()}
    assert folders == ids | {"source"} | set(earlier["pointers"])
    for k in earlier["pointers"]:
        assert [p.name for p in (root / "studies" / k).iterdir()] == ["README.md"], k
    assert ids | {"collection"} == {p.stem for p in (root / "docs/papers").glob("*.pdf")}
    for d in records:
        k = d["id"]
        assert (d["relation"] in ("input", "equivalence", "extension")) == ("statement" in d)
        assert (k in sources) == ("original" in d)
        for p in [
            lean(k),
            proof(k),
            manuscript(k),
            f"docs/papers/{k}.pdf",
            f"studies/{k}/README.md" if "replay" not in d else f"studies/{k}/paper.md",
        ]:
            assert (root / p).exists(), p
        assert re.fullmatch("[A-Za-z ]+", d["topic"])
        assert re.fullmatch("[a-z]+", k)
        assert d["edition"] in ("reviewed", "revisited", "new")
        assert "|" not in d["finding"] and "|" not in d["title"]
        assert count(k) > 0
        if "replay" in d:
            for f in ["review.md", "paper.md", "check.py", "SHA256SUMS"]:
                assert (root / "studies" / k / f).is_file(), (k, f)
            assert len(d["test"]) > 40 and len(d["proof"]) > 40 and d["replay"]
    assert (root / "docs/papers/collection.pdf").exists()
