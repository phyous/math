"""Render the collection and proof indexes from catalog.json."""

import re
import sys

from impact import breakdown, evidence, status_note
from library import (
    active_series,
    check,
    count,
    earlier,
    edition,
    formal_files,
    groups,
    highlights,
    lean,
    linked,
    manuscript,
    minor,
    proof,
    records,
    release,
    repo,
    root,
    series_key,
    significant,
    site,
    snapshot,
    sources,
    studies,
    tallies,
    tracker,
)
from replay import tests


def put(p, body):
    f = root / p
    body = body.rstrip() + "\n"
    if "--check" in sys.argv:
        assert f.read_text() == body, "Regenerate " + p
    else:
        f.write_text(body)


def anchor(g):
    return groups[g][0].lower().replace(" ", "-")


def entry(i, d):
    k = d["id"]
    heading = f"**{i:02} · {d['field']}** · {d['impact'].title()} · {d['impactRating']}/20<br><br>[{d['title']}]({site}#{k})"
    files = f"{evidence(d)}<br><br>[Paper](docs/papers/{k}.pdf) · [Evidence](studies/{k}/GUIDE.md) · [Lean]({lean(k)})"
    claim = f"{d['finding']}<br><br>**Why it matters**<br>{d['why']}"
    link = f"<br><br>[{d['theorem']}]({d['statement']})" if "statement" in d else ""
    if "followup" in d:
        claim += f"<br><br>[Outside calculation]({d['followup']})"
    return f"| {heading}<br><br>{files} | {claim} | {d['connection']}{link} |"


def main_index():
    credit = "\n".join(f"- {d['topic']}. [{d['by']}]({d['url']})" for d in earlier["withdrawn"])
    picks = "\n".join(
        f"| [{name}]({site}#{k}) | {note} | [{label}]({ref}) |"
        for k, (name, note, label, ref) in highlights.items()
    )
    put(
        "HISTORY.md",
        f"""# Edition history

The [30 December 2026 edition]({edition}) contained 100 research candidates, three reproductions and a telescope report. After two AI-assisted assessments and a further check of disputed results, the [31 December revision]({repo}/tree/43c5bde) carried 49 studies. The [expanded catalogue]({repo}/tree/afdd7d50791a295ab75e372f1a5f0176183cb566) brought back narrower results, corrected several claims and added new research, for 60 significant and 48 minor findings. The current catalogue adds further questions from recent papers and open problem lists. Each research question counts once. The tags describe estimated impact. Independent scientific review is still pending.

## Priority references

These works preceded the corresponding claims in the first edition. We do not count those claims as original contributions here.

{credit}

For earlier files see the [archive]({edition}). For the current versions and the review process see the [collection](README.md) and [review notes](REVIEW.md).
""",
    )
    a = f"""# Math in the Wild

**[Browse the illustrated collection]({site})** · [Table of contents](#table-of-contents) · [Collected papers · PDF]({site}papers/collection.pdf) · [Lean index](formal/README.md) · [Sources by study](REFERENCES.md) · [Reproduce the results](#reproduce-the-results)

How accurately can a set of rotations represent every view? How far can a path go on a hypercube? What changes when a forecast accidentally sees the event it predicts?

This collection by Philip Youssef with AI assistance includes **[{significant} significant findings]({site}#significant)** and **[{minor} minor findings]({site}#minor)**. Each study has a full manuscript, its supporting calculations and a description of what Lean checked. We count each research question once. The black hole paper contains two related results. The studies run in a suggested order that reflects our own estimate of impact.

> **Research drafts.** We checked the arguments and computations within the project. Independent review of correctness and novelty is still pending. The [Lean files](formal/README.md) prove specific statements. Each guide explains the limits of that proof.

## Assessing impact

Each finding has four scores from 0 to 4 for research it enables, practical use, advance over prior work and reach. We double the larger of Research and Practice, double Advance and add Reach, for up to 20 points. Significant findings need at least 13, including at least 3 in Research or Practice and at least 3 in Advance. Results that depend entirely on an unverified input and proposed formulas stay Minor. We score a conditional extension by what survives without that input. Each study guide gives the reasoning and limitations. These are editorial estimates of potential impact if the claims hold. [How we search, test and review](REVIEW.md) explains the criteria and caveats. [Edition history and prior work](HISTORY.md) records earlier decisions.

## Start here

[Explore these {len(highlights)} highlights]({site}#highlights) or [jump to all {len(records)} entries](#table-of-contents). The last column points to the original question, a benchmark, a comparison or the mathematical assumption behind the result.

| Study | What we found | Compare with |
|:---|:---|:---|
{picks}

## What came from the math release?

The [anonymous gln release]({release}) includes proposed solutions to several long-standing problems. Some belong to the Langlands program, which connects questions about numbers to patterns in functions. Others, such as the claim about differential equations, have their own history.

We asked what would follow **if specific statements hold**. Of the {studies} findings, **{tallies["input"]}** use one of those assumptions for part of their result, **{tallies["extension"]}** gain a stronger prediction and **{tallies["equivalence"]}** propose a two-way link to a mathematical conjecture. The remaining **{tallies["independent"]}**, including the black hole work, do not depend on gln.

The [guide to the {linked} connections](studies/source/APPLICATIONS.md) traces their assumptions to [six declarations](studies/source/README.md) in the release. Interpreting those statements in each scientific setting requires additional arguments. The release’s proofs are separate from the Lean files here.

[Andrew Sutherland’s tracker]({tracker}) reported six passes and two checks with no verdict on December 30, 2026. The two checks could not handle the export size. These checks compare the proofs with the formal statements. Whether those statements express the intended mathematical claims is a separate question.

## Table of contents

Browse by research source on the website. {" · ".join(f"[{label}]({site}#{key})" for key, label in active_series.items())}

Select a question to open its illustrated explanation. The study numbers match the [printed collection](docs/papers/collection.pdf). This index groups the same studies by their connection to the release.

"""
    a += (
        " · ".join(
            f"[{groups[g][0]} ({sum(d['relation'] == g for d in records)})](#{anchor(g)})"
            for g in groups
        )
        + "\n"
    )
    header = "| Study and files | What we found and why it matters | How the release enters |\n|:---|:---|:---|\n"
    for g, (name, _, explain) in groups.items():
        a += f"\n### {name}\n\n{explain}\n\n"
        items = [(i, d) for i, d in enumerate(records, 1) if d["relation"] == g]
        if g == "independent":
            topics = sorted({d["topic"] for _, d in items})
            a += (
                " · ".join(
                    f"[{t} ({sum(d['topic'] == t for _, d in items)})](#{t.lower().replace(chr(32), chr(45))})"
                    for t in topics
                )
                + "\n"
            )
            for t in topics:
                a += f"\n#### {t}\n\n" + header
                a += "\n".join(entry(i, d) for i, d in items if d["topic"] == t) + "\n"
        else:
            a += header + "\n".join(entry(i, d) for i, d in items) + "\n"
    a += """
## Reproduce the results

Lean uses the [pinned version](lean-toolchain) and its standard library. Install [Elan](https://github.com/leanprover/elan) and Python 3.11 or later. From the repository root, run

```sh
lake build
python3 scripts/check.py --lean
```

Use `python3 scripts/mutations.py` to check whether the [published false variants](REVIEW.md#test-the-tests) fail as expected. Use `python3 scripts/quality.py` to check the rating rules and the structure of new reviews.

`python3 scripts/check.py --lean` checks archive hashes and selected inputs, runs each certificate afresh and inspects its axiom report. For example, `lean formal/Fixture.lean` checks the league schedules directly. The general lower bound is a written argument.

To replay one study or the full set of selected calculations, use

```sh
python3 scripts/replay.py kerr
python3 scripts/replay.py
```

The [replay guide](REPRODUCE.md) gives the dependencies, scope and exact commands. The scripts work on temporary copies. Several studies use saved data to avoid expensive searches. The individual study directories include the longer protocols.

## Inside this repository

* [Studies](studies) contains the manuscripts, proofs, experiments and archived data. The [Kerr review package](studies/kerr/publication) also includes the forecasts, tests and reconstruction bounds.
* [Formal checks](formal/README.md) lists the exact coverage of each Lean certificate, including both original Kerr files.
* [Sources by study](REFERENCES.md) lists the papers linked by arXiv identifier or DOI, including cross-references between studies. [Project history](sources.json) records the Git commits used for earlier public projects. [The release audit](studies/source/README.md) links the statement export and its checksums.
* [Publishing guide](REPRODUCE.md#rebuild-the-collection) explains how to update the [catalogue](catalog.json), the book and the [static site](docs). This index and the study guides are generated from that catalogue.

The original manuscripts keep their bylines. Philip Youssef directed the research. AI systems helped derive arguments, write code, run checks and draft text. A second computation within this project can expose a mistake, but independent replication and review are still needed. Please [open an issue](https://github.com/phyous/math/issues/new) with a counterexample, a reference to earlier work or a reproduction report.
"""
    put("README.md", a)


def guides():
    # Preserve the numbering of a fixed guide independently of the live index.
    fixed_guide_numbers = {"seismic": 8}
    total = sum(count(d["id"]) for d in records)
    a = f"""# What Lean verifies

[Collection](../README.md) · [Illustrated explanations]({site}) · [All imports](../Collection.lean)

The {sum(len(formal_files(d["id"])) for d in records)} files below contain **{total} theorem declarations**. The two Kerr files come from the earlier black hole project. The other studies have one file each. A theorem can be a small algebraic step or a finite verification using specific data. The count describes the size of this check suite.

Use `lake build` at the root or `lean formal/Fixture.lean` for a single file. Run `python3 scripts/check.py --lean` to repeat the checks, compare selected values with the archived tables and inspect `#print axioms` for every theorem. The script rejects proof placeholders and nonstandard axioms. None of these files imports the gln release.

| Study | File and theorem count | What it proves and where the argument continues |
|:---|:---|:---|
"""
    for i, d in enumerate(records, 1):
        k = d["id"]
        files = formal_files(k)
        links = " · ".join(f"[{p.name}](../{p.relative_to(root)})" for p in files)
        a += f"| [{i:02} · {d['field']}](../studies/{k}/GUIDE.md) | {links} ({count(k)}) | {d['lean']} |\n"
        result = "\n\n## What we found\n\n" + d["finding"] if "replay" in d else ""
        if k in highlights and k != "kerr":
            _, _, label, ref = highlights[k]
            result += f"\n\n[{label}]({ref})"
        if "sourceLink" in d:
            result += f"\n\n[{d['sourceLabel']}]({d['sourceLink']})"
        lines = f"""# {d["title"]}

[Collection](../../README.md) · [Plain-English explanation]({site}#{k}) · [Full paper](../../docs/papers/{k}.pdf) · [Source](../../{manuscript(k)}) · [Lean](../../{lean(k)})

**{fixed_guide_numbers.get(k, i):02} · {d["field"]} · {d["impact"].title()} · {d["impactRating"]}/20** · Research draft awaiting independent review

{d["detail"]}{result}

**{evidence(d)}**

{d["scopeNote"]}{(" " + status_note(d)) if status_note(d) else ""}

## Why it matters

{d["why"]}

**Potential impact {d["impactRating"]}/20** · {breakdown(d)}

{d["impactReason"]}

{d.get("impactNote", "")}

## Connection to {active_series.get(series_key(d), "the release")}

{d["connection"]}
"""
        if (root / "studies" / k / "mutations.json").exists():
            lines += "\n[Deliberately false variants](mutations.json) · [How to run them](../../REVIEW.md#test-the-tests)\n"
        if (root / "studies" / k / "audit.json").exists():
            lines += "\n[Search record, objection and recheck](audit.json)\n"
        if "statement" in d:
            lines += f"\n**[{d['theorem']}]({d['statement']})**\n\n{d['assumption']}\n\n[Full source map](../source/APPLICATIONS.md#{k}) · [What the statement audit checks](../source/README.md)\n"
        lines += f"""
## Proof and calculations

{d["proof"]}

{d["test"]}

[Read the argument](../../{proof(k)}) · [Reproduction instructions](README.md) · [Files and data](./)

## What Lean checks

{d["lean"]}

"""
        for p in files:
            names = re.findall(r"(?m)^theorem (\w+)", p.read_text())
            lines += (
                f"* [{p.name}](../../{p.relative_to(root)}) — "
                + ", ".join(f"`{t}`" for t in names)
                + "\n"
            )
        lines += f"""
[All Lean checks](../../formal/README.md) · [Replay guide](../../REPRODUCE.md)

## What remains open

{d["limit"]}

Independent review of the argument, evidence and priority is pending.
"""
        if k == "kerr":
            lines += """
## Both Kerr results

1. [The proposed B9 formula](README.md#the-missing-angular-coefficient) predicts the spin-nine term as a function of orbital shape. Compare the [later forecasts](publication/forecast.json) to the [verification log](publication/tests.log).
2. [The spin-order rule](family/combined.md) predicts when the orbit’s slow turn changes the leading power. See the [earlier review](output/pdf/Kerr-review.pdf) for the development of the argument and the [latest paper](output/pdf/Kerr-verification.pdf) for the updated tests.

## An outside calculation

On December 30, Brian Jordan reported [a radial calculation and a second reconstruction](https://github.com/dexes-org/skydex/blob/9b9cd706ecd8d8ae8658e5cd13e5c663642a093a/findings/followups/kerr-flux-b9/independent-ode-check-e44-and-slow-21-branch.md) that match the B9 formula through e⁴⁴. The [published comparison table](https://github.com/dexes-org/skydex/blob/9b9cd706ecd8d8ae8658e5cd13e5c663642a093a/findings/followups/kerr-flux-b9/code/independent-ode-check-e44-and-slow-21-branch/b9.csv) agrees in all 23 positions, including e⁴² and e⁴⁴ beyond our fixed-spin test. Jordan had seen the prediction. The radial calculation assumes the continued ingoing boundary condition and the selection of explicit spin powers. The fixed-spin calculation adapts some of our wave and orbit routines. Both test the subsequent algebra. Independent verification of the full physical reduction remains open.

Our [physical boundary test](boundary.md) shoots outward from the horizon at ordinary subextremal spins. It checks a first derivative of a radial modulus at eight points. It does not extract the spin-nine coefficient. Run `uv run --python 3.12 shooting.py` here to reproduce the test.

Run `python3 scripts/kerr_followup.py` from the root. This expands equations (2)–(3), checks our frozen forecast and compares the two later terms. It does not rerun Jordan’s physical model or establish the formula to all orders.
"""
        if "replay" in d:
            lines += "\n[Read the adversarial review](review.md)\n"
            see = f"""# {d["paper"]}

[Study guide](GUIDE.md) · [Paper](paper.md) · [PDF](../../docs/papers/{k}.pdf) · [Review](review.md) · [Lean](../../{lean(k)})

{d["finding"]}

## Reproduce the checks

From the repository root, run `python3 scripts/replay.py {k}` and `lean {lean(k)}`. The [replay guide](../../REPRODUCE.md) covers prerequisites. To run the computation by hand from this directory, use

```sh
{d["replay"]}
```

{d["test"]}

{d["limit"]}

{d["lean"]}

The paper is a research draft by Philip Youssef with OpenAI Codex. Review and novelty assessment are internal. The study manifest covers research inputs, computational sources, the paper and the review. {"The 31 December revision included review by Claude." if d["edition"] == "reviewed" else ""}
"""
            put(f"studies/{k}/README.md", see)
        if k in sources:
            lines += f"\n[Original explainer]({d['original']}) · [Source snapshot]({snapshot(k)})\n"
        put(f"studies/{k}/GUIDE.md", lines)
    put("formal/README.md", a)


def source_map():
    line_numbers = {
        "eigenvalue_one_quarter_implies_artin": (37647, 37648),
        "riemann_hypothesis_standard_and_pairs": (37634, 37637),
        "ramanujan_selberg": (37630, 37632),
        "riemann_hypothesis_automorphic_and_sato_tate": (37664, 37670),
        "p_curvature_theorem": (37725, 37728),
    }
    s = f"""# How the {linked} applications connect to gln

[All studies](../../README.md) · [Technical audit](README.md) · [Declaration traces](clauses.txt) · [External verification tracker]({tracker})

A research question can come from a release even when its answer needs no new theorem. Here we list the {linked} studies with a concrete mathematical connection. The independent projects appear in the [full index](../../README.md#table-of-contents).

## How to read the links

1. Each link opens a pinned section of the [specification]({release}) at revision `2e2c0bfdd88e`. The specification describes the targets. It contains placeholders. The separate proof exports have their own checks.
2. The [audit scripts](README.md) inspect six declarations. Five contain results relevant to these studies. A sixth, [Results.words]({release}#L37621-L37625), includes an existence clause for local data used by several other results. The trace checks that the predicates match.
3. Reading an exported expression as an ordinary theorem in number theory takes additional work. Each study explains what it assumes. The finite checks use the [Lean files in this collection](../../formal/README.md). They are separate from the upstream verification.
4. For a proposed equivalence, both directions require review. A finite experiment cannot establish the infinite bound.

"""
    for group in ("input", "extension", "equivalence"):
        s += f"## {groups[group][0]}\n\n{groups[group][2]}\n\n"
        for i, d in enumerate(records, 1):
            if d["relation"] != group:
                continue
            k = d["id"]
            s += f'<a id="{k}"></a>\n\n'
            s += f"### {i:02} · {d['field']}\n\n**{d['theorem']}**\n\n{d['assumption']}\n\n"
            for name in d["clauses"]:
                x, y = line_numbers[name]
                s += f"- [`Results.{name}`]({release}#L{x}-L{y})\n"
            if d["statement"].split("#L")[-1] not in [
                f"{line_numbers[n][0]}-L{line_numbers[n][1]}" for n in d["clauses"]
            ]:
                s += f"- [Related specification lines]({d['statement']})\n"
            s += f"\n[Evidence and limitations](../{k}/GUIDE.md) · [Full derivation](../../{proof(k)}) · [Illustration]({site}#{k})\n\n"
    put("studies/source/APPLICATIONS.md", s)


def replay():
    scope = {
        "kerr": "Both verification rounds, the stored wave calculations, reconstruction bounds, orbit checks, direct horizon shooting and Lean. Full flux generation is separate.",
        "pulses": "Rational certificates, block identities and a numerical benchmark.",
        "rossby": "Saved counts, arithmetic and signed checks, plus small direct counts. See the full protocol for the large sweep.",
        "crystal": "Saved raw aggregates, identities and transport checks. Full sampling is separate.",
        "geodesic": "Typesets the analytic argument. Use the Lean file for the finite identities. The spectral estimates require mathematical review.",
        "flight": "Simulated motion on the covering plane, different tail regimes and a coarse-observation control.",
        "echo": "Geometry and classification checks, the rank certificate and numerical sensing experiments.",
        "cell": "Tests the stored enclosure results, exact examples and interactive calculator. Regenerating the large grids is separate.",
        "waves": "Moment and infeasibility witnesses, a second verifier and numerical checks.",
        "paths": "Small examples and interval bounds using two quadrature methods.",
        "ring": "Curve data, group tests and statistics on the stored prime survey.",
        "cavity": "Mode controls plus initial and held-out detector calculations. Requires a C++17 compiler.",
        "sky": "Likelihood identities, mixed wavelengths, direct integration and counterexamples.",
        "spin": "Polynomial recurrence, stored prime results and spin dynamics.",
        "photon": "Harmonic bounds, limiting cases, inversion, calibration and finite examples.",
        "cadence": "Analytic schedule checks, archived catalogue comparison, uncertainty ranges and sensitivity threshold.",
    }
    a = """# Reproducing the research

[Collection](README.md) · [Lean index](formal/README.md) · [Source statements](studies/source/README.md)

## Three ways to check a result

1. Run `python3 scripts/check.py` with Python 3.11 or later. This verifies study manifests where supplied, checks the theorem registry and compares selected certificate inputs against the tables. Keep assertions enabled.
2. With [Elan](https://github.com/leanprover/elan) installed, `lake build` builds the collection. Then `python3 scripts/check.py --lean` rechecks each Lean file separately, including axiom reports. The allowable standard axioms are `propext`, `Classical.choice` and `Quot.sound`.
3. Install [uv](https://docs.astral.sh/uv/), a C++17 compiler, Node.js, [Tectonic](https://tectonic-typesetting.github.io/) and the tools above. Use a Unix shell with `shasum`. Run `python3 scripts/replay.py queue` for a single study, or `python3 scripts/replay.py` for the selected checks across all studies. By default the runner handles two studies at a time. Set `JOBS=1` for sequential execution. Logs go to `tmp/replay/`. The first run can download toolchains and Python packages.

The commands below run inside temporary copies of the indicated study folders. The longer instructions linked in each heading include additional computations, such as the full wave count and the black hole flux generation. Some computations need substantial time or memory. The script tests the archived work. Its success establishes that the listed commands completed with their assertions enabled. Independent verification of the proofs and priority requires further work.

## Rebuild the collection

- `python3 scripts/readme.py` regenerates the indexes and study guides from [catalog.json](catalog.json). Use `--check` to verify the checked-in copies.
- `uv run --python 3.12 press/build.py` typesets the papers prepared for this collection, regenerates the figures, then binds those PDFs with the five earlier papers. It uses Pandoc, ReportLab, pypdf and Tectonic. With a populated TeX cache, add `--offline` to avoid TeX downloads. Use `--bind-only` to build the volume from existing PDFs. The script checks all internal links after binding.
- `uv run --python 3.12 scripts/references.py --check` compares the [source index](REFERENCES.md) with the links embedded in all study PDFs. Update the [title list](press/titles.json) for any new or removed identifiers and omit `--check` to regenerate the index.
- Earlier articles retain their original PDFs and LaTeX sources. For those five see the study-specific manuscript instructions. The [pinned revisions](sources.json) identify the original projects.
- `python3 scripts/site.py` writes the static landing page using the same catalogue. Run `python3 -m http.server 8000 --bind 127.0.0.1 --directory docs` to preview it at <http://127.0.0.1:8000/>. GitHub Pages serves `/docs` from the main branch.
- `python3 scripts/art.py` redraws the study covers. `python3 scripts/check_site.py` checks all internal links in the generated pages, the cover files and the dimensions of the sharing image. Each illustration is a schematic. The interactive figures explain their data and assumptions.
- For browser tests install Playwright for Node.js with Chromium and WebKit, then serve the site as above. Run `node scripts/browser.cjs` to test the catalogue, navigation, calculators and layouts. Run `node scripts/preview.cjs` to refresh the sharing card from the local preview.

The papers and guide files document which assumptions are required. The [release audit](studies/source/README.md) is a separate check on the form of six exported statements.

## Checks by study
"""
    scope.update({d["id"]: d["test"] for d in records if "replay" in d})
    assert set(tests) == set(scope) == {d["id"] for d in records}
    for d in records:
        k = d["id"]
        a += (
            f"\n### [{d['field']}](studies/{k}/README.md)\n\n`{k}` · {scope[k]}\n\n```sh\n"
            + tests[k].replace(" && ", " &&\n")
            + "\n```\n"
        )
    put("REPRODUCE.md", a)


def pointers():
    names = {d["id"]: d for d in earlier["withdrawn"]}
    for k in earlier["pointers"]:
        note = "We removed this study because it was too minor to present as a finding."
        if k in names:
            d = names[k]
            note = f"Its main result was published first by [{d['by']}]({d['url']})."
        body = f"""# This study has moved

{note}

Its files, including the Lean check, are in the [earlier edition]({edition}/studies/{k}). See [edition history](../../HISTORY.md) and the [current collection](../../README.md).
"""
        put(f"studies/{k}/README.md", body)


if __name__ == "__main__":
    pointers()
    check()
    main_index()
    guides()
    source_map()
    replay()
