"""Bind the existing papers. Keep each article's links, citations and page numbers."""

import itertools
import random
import shutil
from io import BytesIO
from math import cos, sin, tau

from diagrams import green, ink, line, muted, root, text
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from pypdf.generic import ArrayObject, NameObject
from reportlab.lib.colors import HexColor as color
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen.canvas import Canvas

site = "https://phyous.github.io/math/"
repo = "https://github.com/phyous/math"
navy = "#0C222E"
gold = "#F3BB78"
mint = "#7DD6C3"
ivory = "#FFFCF3"
tints = {
    "input": "Conditional claim",
    "extension": "Stronger estimate",
    "equivalence": "Proposed equivalence",
    "independent": "Independent",
}


def serif(c, x, y, t, size=20, col=ink, italic=False):
    face = "Times-Italic" if italic else "Times-Roman"
    assert x + c.stringWidth(t, face, size) <= 565, t
    c.setFillColor(color(col))
    c.setFont(face, size)
    c.drawString(x, y, t)


def draw(c, x, y, s, n=10, w=460, lead=14, col=ink):
    for a in simpleSplit(s.replace("³⁵", "^35").replace("¹⁵⁰", "^150"), "Helvetica", n, w):
        text(c, x, y, a, n, col)
        y -= lead
    return y


def link(c, x, y, txt, url, col=green):
    text(c, x, y, txt, 10.2, col, 0, True)
    w = c.stringWidth(txt, "Helvetica-Bold", 10.2)
    c.linkURL(url, (x, y - 3, x + w, y + 13), relative=0, thickness=0)


def frame(c, i, tag):
    text(c, 55, 746, "MATH IN THE WILD     /     " + tag, 8.6, green, 0, True)
    text(c, 557, 746, "DECEMBER  2026", 8.1, muted, 2)
    line(c, 55, 735, 557, 735, "#94ADA6")
    line(c, 55, 51, 557, 51)
    text(c, 55, 35, "Research drafts     /     Independent review pending", 8.2, muted)
    text(c, 557, 35, f"{i:03}", 8.7, ink, 2, True)


def cover(c, description):
    c.setFillColor(color(navy))
    c.rect(0, 0, 612, 792, stroke=0, fill=1)
    rng = random.Random(53)
    for i in range(850):
        r = 0.18 + rng.random() ** 7 * 0.86
        c.setFillColor(color(rng.choice(["#24515D", "#385D63", "#2E525C", "#638784"])))
        c.circle(rng.random() * 612, 151 + rng.random() * 360, r, fill=1, stroke=0)
    c.saveState()
    c.translate(306, 342)
    for j in range(24):
        c.saveState()
        c.rotate(j * 15 - 9)
        c.setStrokeColor(color(["#37696C", "#75928A", "#467D7E"][j % 3]))
        c.setLineWidth(0.56)
        c.ellipse(-89, -112, 175, 112)
        c.setFillColor(color(mint))
        c.circle(175, 0, 1.8, fill=1, stroke=0)
        c.restoreState()
    c.rotate(36)
    for i in range(144):
        a = tau * i / 144
        line(
            c,
            183 * cos(a),
            183 * sin(a),
            (187 + 6 * (i % 6 == 0)) * cos(a),
            (187 + 6 * (i % 6 == 0)) * sin(a),
            "#739694",
            0.55,
        )
    c.setStrokeColor(color(gold))
    c.setLineWidth(1.95)
    c.ellipse(-89, -112, 175, 112)
    c.setFillColor(color(gold))
    c.circle(175, 0, 4.9, fill=1, stroke=0)
    for j in range(9):
        c.setStrokeColor(
            color(
                [
                    "#775940",
                    "#826343",
                    "#946E4C",
                    "#A68059",
                    "#BC9265",
                    "#D0A16C",
                    "#EAB778",
                    "#F7C483",
                    "#FFE9BC",
                ][j]
            )
        )
        c.setLineWidth(1.5)
        c.circle(0, 0, 53 - j * 1.35, fill=0, stroke=1)
    c.setFillColor(color("#06121B"))
    c.circle(0, 0, 42, fill=1, stroke=0)
    c.restoreState()
    text(c, 52, 738, "THE RESEARCH COLLECTION", 9, mint, 0, True)
    text(c, 560, 738, "DECEMBER  2026", 9, mint, 2)
    line(c, 52, 724, 560, 724, "#436067")
    serif(c, 50, 640, "Math in the", 64, ivory)
    serif(c, 358, 640, "Wild", 64, gold, True)
    text(c, 54, 599, description, 14, ivory)
    text(c, 54, 575, "Philip Youssef     /     AI-assisted research", 11.2, "#BCDBD6")
    line(c, 52, 117, 560, 117, "#436067")
    text(c, 52, 92, "RESEARCH DRAFTS", 9.2, mint, 0, True)
    text(c, 52, 68, "Independent review of the claims and their novelty is pending.", 11, ivory)
    link(c, 470, 92, "Browse online", site, gold)
    text(c, 470, 68, "Contents   /   003", 10, gold, 0, True)
    c.showPage()


def guide(c):
    frame(c, 2, "READING GUIDE")
    serif(c, 55, 678, "What did the new mathematics change?", 29)
    draw(
        c,
        55,
        643,
        "A public release called gln brought together proposed answers to several open questions, including some in the Langlands program. We asked what would follow in other fields if specific statements held. Each paper identifies the assumptions it needs.",
        11.6,
        490,
        17,
    )
    points = [
        (
            "A conditional claim",
            "For example, we can work out where a new pattern first appears on one curved surface. Two proposed results in number theory would extend the answer to a whole family of surfaces.",
        ),
        (
            "A stronger estimate",
            "We can work out exactly how a gas simulation handles collisions on each grid. An extra assumption would say how fast it improves as the grid gets finer.",
        ),
        (
            "A proposed equivalence",
            "Some papers argue that a prediction and a specific claim in number theory each imply the other. Testing finite cases leaves the infinite claim open.",
        ),
        (
            "An independent calculation",
            "The black hole, robot swarm, timetable, ocean wave and crystal transport studies use existing methods, along with most of the others.",
        ),
        (
            "What Lean checks",
            "Lean checks the exact propositions in the linked files. They cover selected parts of the reasoning. The assumptions, scientific interpretation and remaining arguments need independent scrutiny. The repository records the scope of every certificate.",
        ),
    ]
    for i, (a, b) in enumerate(points):
        y = 553 - 88 * i
        serif(c, 55, y, a, 17.5, green)
        draw(c, 55, y - 21, b, 10.5, 495, 14.6)
    line(c, 55, 134, 557, 134)
    draw(
        c,
        55,
        112,
        "Select a title for the paper or its field for the illustrated study. Significant findings are the ones we judge consequential for an open problem, method or scientific conclusion. Minor findings include narrower examples and corrections. The order is our estimate. All are research drafts.",
        10,
        489,
        14,
        muted,
    )
    link(c, 55, 68, "Source and data", repo)
    link(c, 210, 68, "Math release", repo + "/tree/main/studies/source")
    link(c, 355, 68, "Lean guide", repo + "/tree/main/formal")
    c.showPage()


def contents(c, records, positions):
    clicks = []
    parts = (len(records) + 4) // 5
    for part in range(parts):
        frame(c, 3 + part, "CONTENTS")
        serif(c, 55, 682, "Questions and findings", 29)
        text(c, 557, 685, f"{part + 1}     /     {parts}", 10, muted, 2, True)
        for j, d in enumerate(records[5 * part : 5 * part + 5]):
            i = part * 5 + j
            y = 635 - j * 117
            line(c, 55, y + 18, 557, y + 18)
            text(c, 55, y, f"{i + 1:02}", 9.4, muted, 0, True)
            link(c, 87, y, d["field"], site + "#" + d["id"])
            group = f"{d['impact']}   /   {tints[d['relation']]}".upper()
            limit = 490 - 98 - c.stringWidth(d["field"], "Helvetica-Bold", 10.2)
            size = min(8.4, 8.4 * limit / c.stringWidth(group, "Helvetica", 8.4))
            assert size > 6.5, d["id"]
            text(c, 490, y, group, size, muted, 2)
            text(c, 557, y, f"{positions[i] + 1:03}", 10.6, green, 2, True)
            serif(
                c,
                87,
                y - 24,
                d["title"],
                min(15.8, 15.8 * 465 / c.stringWidth(d["title"], "Times-Roman", 15.8)),
            )
            b = draw(c, 87, y - 44, d.get("short", d["finding"]), 10.45, 453, 14, muted)
            assert b >= y - 97, (i, b - y)
            clicks.append((part + 2, (83, y - 32, 558, y - 7), positions[i]))
            clicks.append((part + 2, (510, y - 5, 560, y + 13), positions[i]))
        if part == parts - 1 and 0 < len(records) % 5 <= 4:
            line(c, 55, 185, 557, 185)
            serif(c, 55, 150, "Reproduce the work", 17.5)
            draw(
                c,
                55,
                129,
                "The public archive contains the manuscripts, source tables, checksums and instructions for running each set of checks. Each study links back to the original material.",
                10.3,
                488,
                14.5,
                muted,
            )
            link(c, 55, 80, "github.com/phyous/math", repo)
        c.showPage()
    return clicks


def bind(records, output, edition):
    sources = [PdfReader(output / (d["id"] + ".pdf")) for d in records]
    front = 2 + (len(records) + 4) // 5
    positions = [front]
    for d, src in zip(records, sources):
        # Compiled studies carry the badge in the running head. Catch stale
        # PDFs when a study changes category before binding a new edition.
        if "replay" in d or (root / "studies" / d["id"] / "note.md").exists():
            head = " ".join(src.pages[0].extract_text().split())
            assert "/ " + d["impact"].upper() in head, (d["id"], "rebuild this paper")
        positions.append(positions[-1] + len(src.pages))
    buf = BytesIO()
    c = Canvas(buf, pagesize=(612, 792), invariant=1)
    n = sum(d["impact"] == "significant" for d in records)
    description = f"{n} significant findings and {len(records) - n} minor findings"
    cover(c, description)
    guide(c)
    jumps = contents(c, records, positions)
    c.save()
    buf.seek(0)
    w = PdfWriter()
    w.append(PdfReader(buf), import_outline=False)
    assert len(w.pages) == front
    w.add_outline_item("How to read this volume", 1)
    w.add_outline_item("Questions and findings", 2)
    jumps.append((0, (466, 62, 560, 82), 2))
    local = []
    for i, (src, d) in enumerate(zip(sources, records)):
        first = positions[i]
        assert first == len(w.pages)
        dests = src.named_destinations
        for n, original in enumerate(src.pages):
            p = w.add_page(original)
            # Local labels such as section.1 are reused by different manuscripts.
            for a in p.get("/Annots", []):
                action = a.get_object().get("/A", {})
                if action.get("/S") == "/GoTo":
                    name = action["/D"]
                    dest = dests[name]
                    index = src.get_destination_page_number(dest)
                    assert 0 <= index < len(src.pages)
                    local.append((action, first + index, dest.dest_array[1:]))
            overlay = BytesIO()
            c = Canvas(overlay, pagesize=(612, 792), invariant=1)
            text(c, 55, 15, f"Contents    /    {i + 1:02}", 7.1, green, 0, True)
            text(c, 557, 15, "Book page   " + str(first + n + 1).zfill(3), 7.1, muted, 2)
            c.showPage()
            c.save()
            overlay.seek(0)
            p.merge_page(PdfReader(overlay).pages[0])
            jumps.append((first + n, (50, 9, 128, 27), 2 + i // 5))
        node = w.add_outline_item(
            f"{i + 1:02}   {d['field']}   /   {d['title']}", first, is_open=False
        )
        for x in src.outline:
            if isinstance(x, list):
                continue
            target = src.get_destination_page_number(x)
            if target is not None and target >= 0:
                w.add_outline_item(x.title, first + target, parent=node)
    for action, index, coords in local:
        action[NameObject("/D")] = ArrayObject([w.pages[index].indirect_reference, *coords])
    for page, rect, t in jumps:
        w.add_annotation(page, Link(rect=rect, target_page_index=t))
    w.add_metadata(
        {
            "/Title": "Math in the Wild | Collected studies",
            "/Author": "Philip Youssef with AI assistance",
            "/Subject": f"{description}. Research drafts, December 2026.",
            "/Creator": "ReportLab, Tectonic and pypdf",
        }
    )
    target = output / "collection.pdf"
    w.write(target)
    r = PdfReader(target)
    assert len(r.pages) == positions[-1]
    for page in r.pages[:front]:
        # A missing glyph in the standard PDF fonts can render as a Zapf square.
        assert not set(page.extract_text()).intersection({"■", "�", "\x00"}), (
            "Check front matter fonts"
        )
    seen = 0
    for i, p in enumerate(r.pages):
        for annotation in p.get("/Annots", []):
            a = annotation.get_object()
            z = a.get("/A", {})
            dest = z.get("/D", a.get("/Dest"))
            if dest:
                assert isinstance(dest, list), dest
                n = r.get_page_number(dest[0].get_object())
                assert 0 <= n < len(r.pages)
                if z.get("/S") == "/GoTo":
                    assert any(
                        t <= i < end and t <= n < end for t, end in itertools.pairwise(positions)
                    )
                seen += 1
    assert seen == len(jumps) + len(local), (seen, len(jumps), len(local))
    shutil.copyfile(target, edition / "math-in-the-wild.pdf")
    print(target.name, len(r.pages), "pages,", seen, "internal links verified")
