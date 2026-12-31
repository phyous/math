# /// script
# requires-python = ">=3.11"
# dependencies = ["pypdf==6.21.4", "reportlab==4.4.10", "fonttools==4.69.1"]
# ///
"""Regenerate figures, typeset the new studies and bind the complete edition."""

import io
import json
import re
import shutil
import subprocess as sp
import sys

from charts import all_figures
from diagrams import green, ink, line, muted, root, text, tmp
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen.canvas import Canvas

research = json.loads((root / "catalog.json").read_text())
output = root / "docs/papers"
edition = root / "output/pdf"
output.mkdir(exist_ok=True, parents=True)
edition.mkdir(exist_ok=True, parents=True)
tmp.mkdir(exist_ok=True, parents=True)


def typeset(d):
    k = d["id"]
    work = tmp / k
    if work.exists():
        shutil.rmtree(work)
    study = root / "studies" / k / "paper"
    markdown = "replay" in d
    if markdown:
        from manuscript import render

        work.mkdir(parents=True)
        render(work, d)
    else:
        shutil.copytree(study, work)
    for n in [] if markdown else [k]:
        fig = tmp / (n + "-fig.pdf")
        shutil.copyfile(fig, work / fig.name)
        # Keep the TeX source directly compilable in a standalone checkout.
        if (study / fig.name).read_bytes() != fig.read_bytes():
            shutil.copyfile(fig, study / fig.name)
    flags = ["--only-cached"] if "--offline" in sys.argv else []
    with (work / "console.log").open("wb") as fh:
        sp.run(
            ["tectonic", *flags, "--keep-logs", "paper.tex"],
            cwd=work,
            stdout=fh,
            stderr=sp.STDOUT,
            check=True,
        )
    log = (work / "paper.log").read_text()
    bad = [
        s
        for s in log.splitlines()
        if any(z in s for z in ("Overfull", "Missing character", "undefined", "Warning: Font"))
    ]
    assert not bad, (k, bad)
    src = PdfReader(work / "paper.pdf")
    title = d.get("paper") or re.search(
        r"\\color\{blackgreen\}(.*?)\\par\}", (work / "paper.tex").read_text()
    )[1].replace(r"\\[2pt]", " ")
    writer = PdfWriter(clone_from=src)
    n = len(src.pages)
    for i, p in enumerate(writer.pages, 1):
        w, h = map(float, (p.mediabox.width, p.mediabox.height))
        buf = io.BytesIO()
        c = Canvas(buf, pagesize=(w, h), invariant=1)
        m = 1.06 * 72
        label = f"{d['field']}   /   {d['impact']}".upper()
        size = min(8.6, 8.6 * 245 / c.stringWidth(label, "Helvetica-Bold", 8.6))
        text(c, m, h - 43, label, size, green, 0, True)
        text(
            c,
            w - m,
            h - 43,
            "MATH IN THE WILD    /    " + d.get("date", "30 December 2026").upper(),
            8,
            muted,
            2,
        )
        line(c, m, h - 50, w - m, h - 50, "#9BB5AC", 0.55)
        line(c, m, 51, w - m, 51, "#B9CAC5", 0.55)
        text(c, m, 36, "Research draft   /   Awaiting independent review", 8, muted)
        text(c, w - m, 36, f"{i}   /   {n}", 8.3, ink, 2, True)
        c.showPage()
        c.save()
        buf.seek(0)
        p.merge_page(PdfReader(buf).pages[0])
    writer.add_metadata(
        {
            "/Title": title,
            "/Author": "Philip Youssef and OpenAI Codex",
            "/Subject": f"Research draft, {d.get('date', '30 December 2026')}. Awaiting independent review.",
            "/Creator": "ReportLab and Tectonic",
        }
    )
    target = output / (k + ".pdf")
    writer.write(target)
    check = PdfReader(target)
    assert len(check.pages) == n and len(check.outline) >= 3
    urls = set()
    for p in check.pages:
        for a in p.get("/Annots", []):
            u = a.get_object().get("/A", {}).get("/URI")
            if u:
                assert u.startswith("https://"), u
                urls.add(u)
    assert f"https://github.com/phyous/math/blob/main/formal/{k.capitalize()}.lean" in urls
    assert f"https://github.com/phyous/math/tree/main/studies/{k}" in urls
    if d.get("statement"):
        assert d["statement"] in urls
    print(k, n, "pages,", len(urls), "links", flush=True)


if __name__ == "__main__":
    chosen = [k for k in sys.argv[1:] if not k.startswith("--")]
    new = [
        d for d in research if "replay" in d or (root / "studies" / d["id"] / "note.md").exists()
    ]
    assert not set(chosen) - {d["id"] for d in new}
    if "--bind-only" not in sys.argv:
        if not chosen or any(d["id"] in chosen and "replay" not in d for d in new):
            all_figures()
        for d in new:
            if not chosen or d["id"] in chosen:
                typeset(d)
    if "--papers-only" not in sys.argv:
        from volume import bind

        bind(research, output, edition)
