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


def status_note(d):
    kind = d["claimKind"]
    if kind == "conditional":
        return (
            "This result relies on a premise we have not established. "
            "Its Advance score is capped at 2/4."
        )
    if kind == "proposal":
        return (
            "A necessary step remains open. The proposal is capped at 2/4 for Advance."
        )
    if kind == "split":
        return (
            "Only the result that survives without the extra hypothesis "
            "contributes to the score."
        )
    if kind == "equivalence":
        return "The score covers the reduction. It gives no credit for resolving the open statements."
    return ""


def validate_rating(record):
    profile = record["impactProfile"]
    if profile["advance"] == 4:
        ref = record.get("externalConfirmation", {})
        if not (
            ref.get("url", "").startswith("https://")
            and len(ref.get("scope", "")) >= 45
        ):
            raise ValueError(
                (
                    record["id"],
                    "A 4 needs an external source and the exact result confirmed",
                )
            )
    if record["claimKind"] in {"conditional", "proposal"} and profile["advance"] > 2:
        raise ValueError(
            (record["id"], "Open premise or proposal above the advance ceiling")
        )
    if assess(profile) != (record["impactRating"], record["impact"]):
        raise ValueError((record["id"], "Inconsistent score"))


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
    return " · ".join(
        f"{name} {d['impactProfile'][key]}/4" for key, name in AXES.items()
    )
