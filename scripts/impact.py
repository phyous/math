"""Apply the public impact rubric to editorial judgments in catalog.json."""

AXES = {
    "research": "Research",
    "practice": "Practice",
    "advance": "Advance",
    "reach": "Reach",
}


CLAIMS = {
    "proof": "Written proof",
    "split": "Conditional extension",
    "conditional": "Conditional result",
    "equivalence": "Equivalence",
    "proposal": "Proposed formula",
    "finite": "Finite result",
    "numerical": "Numerical study",
    "audit": "Reanalysis",
}

TESTS = {
    "certificate": "Exact certificate",
    "data": "Data replay",
    "direct": "Numerical test",
    "component": "Partial check",
    "examples": "Examples only",
    "model": "Model simulation",
    "none": "No numerical test",
}


def evidence(d):
    return CLAIMS[d["claimKind"]] + " · " + TESTS[d["testKind"]]


def assess(profile):
    """Return potential impact out of 20 and the corresponding editorial tag."""
    if profile.keys() != AXES.keys() or any(
        type(n) is not int or not 0 <= n <= 4 for n in profile.values()
    ):
        raise ValueError(f"Expected one 0–4 rating per axis, got {profile!r}")
    benefit = max(profile["research"], profile["practice"])
    score = 2 * benefit + 2 * profile["advance"] + profile["reach"]
    qualifies = score >= 13 and benefit >= 3 and profile["advance"] >= 3
    return score, "significant" if qualifies else "minor"


def breakdown(d):
    return " · ".join(f"{name} {d['impactProfile'][key]}/4" for key, name in AXES.items())
