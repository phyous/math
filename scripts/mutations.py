"""Verify that targeted false variants fail for the recorded reason.

Run from the project root with e.g. python3 scripts/mutations.py corridors.
No arguments runs every published suite. A case changes temporary copies of
one or more files, never the reference tree. Only run code you trust.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "studies"


def local(folder, name):
    if not re.fullmatch(r"[a-zA-Z0-9_-]+\.(?:py|csv|txt|json|cpp)", name):
        raise ValueError(f"Expected a file in {folder}, got {name}")
    path = folder / name
    if path.is_symlink() or not path.is_file():
        raise ValueError(path)
    return path


def changes(folder, edits):
    texts = {}
    for filename, before, after in edits:
        path = local(folder, filename)
        text = texts.get(filename)
        if text is None:
            text = path.read_bytes().decode("utf8")
        if not before or before == after or text.count(before) != 1:
            raise ValueError(
                f"Need exactly one match and a real change in {path}: {before!r}"
            )
        texts[filename] = text.replace(before, after)
    if not texts:
        raise ValueError("No mutation")
    for name, text in texts.items():
        if text.encode() == (folder / name).read_bytes():
            raise ValueError(f"No net change to {name}")
        if name.endswith(".py"):
            compile(text, name, "exec")
    return texts


def read_suite(folder):
    groups = json.loads(local(folder, "mutations.json").read_text())
    names = set()
    fingerprints = set()
    for group in groups:
        if not group["run"].endswith(".py") or not group["cases"]:
            raise ValueError(group["run"])
        local(folder, group["run"])
        if group.get("engine") is not None:
            if group["engine"] != "scores.cpp" or folder.name != "seismic":
                raise ValueError("Unsupported build")
            local(folder, group["engine"])
        if type(group.get("uv", False)) is not bool:
            raise ValueError("uv must be boolean")
        for case in group["cases"]:
            name = case["name"]
            guard = case["guard"].strip()
            if (
                name in names
                or not name.strip()
                or len(guard) < 8
                or guard in {"AssertionError", "AssertionError:", "assert False"}
            ):
                raise ValueError(
                    f"Need a unique name and a specific assertion guard in {folder}: {name}"
                )
            names.add(name)
            if case["target"] not in ("headline", "component"):
                raise ValueError(f"Invalid target for {name}")
            changed = changes(folder, case["edits"])
            fingerprint = (group["run"], tuple(sorted(changed.items())))
            if fingerprint in fingerprints:
                raise ValueError(f"Duplicate change in {folder}: {name}")
            fingerprints.add(fingerprint)
    if len(names) < 2:
        raise ValueError(f"Need at least two challenges in {folder}")
    return groups


def run(folder, group, edits=()):
    with tempfile.TemporaryDirectory(prefix="falsify-") as parent:
        dest = Path(parent) / folder.name
        shutil.copytree(
            folder, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".venv")
        )
        if edits:
            for filename, text in changes(folder, edits).items():
                (dest / filename).write_bytes(text.encode())
        if group.get("engine") == "scores.cpp":
            subprocess.run(
                [
                    "c++",
                    "-std=c++17",
                    "-O3",
                    "-fPIC",
                    "-shared",
                    "scores.cpp",
                    "-o",
                    "scores.so",
                ],
                cwd=dest,
                check=True,
                capture_output=True,
                timeout=120,
            )
        exe = (
            ["uv", "run", "--python", "3.12"]
            if group.get("uv")
            else [sys.executable, "-B"]
        )
        env = dict(
            os.environ,
            PYTHONDONTWRITEBYTECODE="1",
            OPENBLAS_NUM_THREADS="1",
            VECLIB_MAXIMUM_THREADS="1",
            OMP_NUM_THREADS="1",
        )
        env.pop("PYTHONOPTIMIZE", None)
        return subprocess.run(
            [*exe, group["run"]],
            check=False,
            cwd=dest,
            env=env,
            text=True,
            capture_output=True,
            timeout=1200,
        )


def rejection(proc, guard):
    # Syntax errors, missing packages, aborts, ordinary output and failures
    # higher up the call stack cannot satisfy a challenge.
    trace = proc.stderr.rstrip().splitlines()
    if (
        proc.returncode != 1
        or not trace
        or not re.match(r"^AssertionError(?::|$)", trace[-1])
    ):
        return False
    for line in reversed(trace):
        if line.startswith('  File "'):
            break
        if guard in line:
            return True
    return False


def check(folder):
    hits = 0
    headline = 0
    count = 0
    misses = []
    for group in read_suite(folder):
        result = run(folder, group)
        if result.returncode:
            raise RuntimeError(
                f"{folder.name} original {group['run']} failed\n{result.stderr[-1200:]}"
            )
        for case in group["cases"]:
            result = run(folder, group, case["edits"])
            count += 1
            if rejection(result, case["guard"].strip()):
                hits += 1
                headline += int(case["target"] == "headline")
            else:
                reason = result.stderr[-550:] if result.returncode else "variant passed"
                misses.append(f"{folder.name} {case['name']}: {reason}")
    print(
        f"{folder.name:16} {hits}/{count} detected ({headline} headline, {hits - headline} component)",
        flush=True,
    )
    return hits, count, headline, misses


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("studies", nargs="*")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    suites = {p.parent.name: p.parent for p in sorted(ROOT.glob("*/mutations.json"))}
    names = args.studies or list(suites)
    if not names or set(names) - suites.keys() or len(set(names)) != len(names):
        parser.error("Choose distinct studies with suites: " + ", ".join(suites))
    with ThreadPoolExecutor(args.jobs) as pool:
        rows = list(pool.map(check, [suites[k] for k in names]))
    found, total, headline = (sum(row[i] for row in rows) for i in range(3))
    print(
        f"{len(rows)} suites, {found}/{total} detected, {headline} about a headline quantity"
    )
    misses = [msg for row in rows for msg in row[-1]]
    if misses:
        raise SystemExit("\n".join(misses))


if __name__ == "__main__":
    main()
