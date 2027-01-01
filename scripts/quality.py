"""Check the record for each new admission. Editorial judgments require reading it."""

import hashlib
import json
from pathlib import Path

from impact import validate_rating
from mutations import read_suite

ROOT = Path(__file__).resolve().parents[1]
CHANNELS = {"journals", "terminology", "baseline", "source"}
STATUS = {"published", "formal", "proved-here", "public-claim", "unverified", "open"}


def sentence(text, where):
    if not isinstance(text, str) or len(text.strip()) < 25:
        raise ValueError(f"Describe {where}")


def admission(record, folder):
    # Studies through illustration 183 predate this schema.
    audit = json.loads((folder / "audit.json").read_text())
    if audit["version"] != 1 or audit["finding"] != record["finding"]:
        raise ValueError(f"Check the revised summary at {folder}")
    for name in ["paper.md", "review.md"]:
        if (
            audit["sha256"][name]
            != hashlib.sha256((folder / name).read_bytes()).hexdigest()
        ):
            raise ValueError(f"Re-review the revised {folder / name}")
    if audit["premise"] not in STATUS:
        raise ValueError(f"Unknown premise status in {folder}")
    if (
        audit["premise"] in {"public-claim", "unverified", "open"}
        and record["impactProfile"]["advance"] > 2
    ):
        raise ValueError(f"Score only the independent part in {folder}")
    for key in (
        "question",
        "sharedContext",
        "survivingClaim",
        "hardStep",
        "formalScope",
        "objection",
        "recheck",
        "summaryCheck",
        "limits",
    ):
        sentence(audit[key], f"{folder} {key}")
    if set(audit["search"]) != CHANNELS:
        raise ValueError(f"Missing search in {folder}")
    for name, item in audit["search"].items():
        if not item["query"].strip() or not item["source"].startswith("https://"):
            raise ValueError(f"Missing query or link for {name} in {folder}")
        sentence(item["comparison"], f"{folder} {name}")
    if not (folder / "mutations.json").exists():
        if record["testKind"] != "none":
            raise ValueError(f"Add tests of the check in {folder}")
        sentence(audit["proofChallenge"], f"{folder} proof challenge")


def check(records):
    for record in records:
        validate_rating(record)
        folder = ROOT / "studies" / record["id"]
        if (folder / "mutations.json").exists():
            read_suite(folder)
        if record["illustration"] > 183 or (folder / "audit.json").exists():
            admission(record, folder)


if __name__ == "__main__":
    data = json.loads((ROOT / "catalog.json").read_text())
    check(data)
    print(f"Checked review records and ratings for {len(data)} entries.")
