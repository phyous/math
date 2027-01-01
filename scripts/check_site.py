"""Offline document, link and asset checks on the published tree."""

import re
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET

from impact import AXES, breakdown, evidence, status_note
from library import active_series, check, records, repo, root, series_key, site

docs = root / "docs"


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.names = set()
        self.links = []
        self.cards = []
        self.readers = []
        self.levels = []
        self.badges = []
        self.rating_ids = []
        self.tip_text = {}
        self.tip = None
        self.depth = 0
        self.inside_link = False

    def handle_data(self, data):
        if self.tip:
            self.tip_text[self.tip] += data

    def handle_endtag(self, name):
        if name == "a":
            self.inside_link = False
        if name == "span" and self.tip:
            self.depth -= 1
            if not self.depth:
                self.tip = None

    def handle_starttag(self, name, attributes):
        a = dict(attributes)
        if "id" in a:
            assert a["id"] not in self.names, a["id"]
            self.names.add(a["id"])
        for key in ["href", "src"]:
            if key in a:
                self.links.append(a[key])
        if a.get("class") == "reader":
            self.readers.append(a["id"])
        if a.get("class") == "card":
            d = records[len(self.cards)]
            assert all(a[f"data-{k}"] == str(d["impactProfile"][k]) for k in AXES)
            assert a["data-series"] == series_key(d)
            self.cards.append(a["data-key"])
            self.levels.append(a["data-level"])
        if a.get("class", "").startswith("impact "):
            self.badges.append(a["class"].split()[1])
        if name == "a":
            self.inside_link = True
        if a.get("class", "").startswith("rating "):
            assert not self.inside_link and name == "button"
            assert a["aria-expanded"] == "false"
            assert a["aria-describedby"] == a["aria-controls"]
            self.rating_ids.append(a["aria-controls"])
        if a.get("class") == "score-tip":
            assert a["role"] == "tooltip"
            self.tip = a["id"]
            self.tip_text[self.tip] = ""
        if name == "span" and self.tip:
            self.depth += 1
        if name == "img":
            assert "alt" in a
        if name == "meta" and (a.get("name") == "twitter:image" or a.get("property") == "og:image"):
            self.links.append(a["content"])


def validate(href, source):
    obj = urlsplit(href)
    path = unquote(obj.path)
    frag = unquote(obj.fragment)
    if href.startswith(site):
        path = path[len(urlsplit(site).path) :]
        source = docs / "index.html"
    elif href.startswith((repo + "/tree/main/", repo + "/blob/main/")):
        source = root / "README.md"
        path = path.split("/main/", 1)[1]
    elif obj.scheme or obj.netloc:
        assert obj.scheme == "https" or obj.hostname == "127.0.0.1", href
        return
    if not path and frag and source == docs / "index.html":
        assert frag in page.names, frag
    target = (source.parent / path).resolve() if path else source
    assert target.is_relative_to(root) and target.exists(), (source, href)


if __name__ == "__main__":
    check()
    page = Parser()
    page.feed((docs / "index.html").read_text())
    assert "{linked}" not in (docs / "index.html").read_text()
    page.close()
    assert page.cards == page.readers == [d["id"] for d in records]
    assert page.levels == [d["impact"] for d in records]
    assert page.badges == page.levels * 2, "Check the card and reader badges"
    expected = {
        f'rating-{view}-{d["id"]}': (
            f'Potential impact · {d["impactRating"]}/20 '
            f'{breakdown(d).replace(" · ", " ")} {d["impactReason"]}'
        )
        for view in ("card", "reader")
        for d in records
    }
    assert page.rating_ids == list(expected)
    assert page.tip_text == expected
    from html import escape
    markup = (docs / "index.html").read_text()
    for d in records:
        note = escape(d["scopeNote"] + ((" " + status_note(d)) if status_note(d) else ""))
        label = escape(evidence(d))
        assert f'<div class="scope-summary"><strong>{label}</strong><p>{note}</p></div>' in markup, d["id"]
        assert d["scopeNote"] in (root / "studies" / d["id"] / "GUIDE.md").read_text(), d["id"]
    assert {"minor", "significant", *active_series} <= page.names
    for s in page.links:
        validate(s, docs / "index.html")
    for f in [
        root / "README.md",
        root / "REFERENCES.md",
        root / "REPRODUCE.md",
        root / "formal/README.md",
        root / "studies/source/APPLICATIONS.md",
        *(root / "studies").glob("*/GUIDE.md"),
    ]:
        for s in re.findall(r"\]\(([^)\s]+)\)", f.read_text()):
            validate(s, f)
    for f in docs.glob("*.css"):
        for url in re.findall(r'url\(["\x27]?([^"\x27\)]+)', f.read_text()):
            validate(url, f)
    index = (root / "README.md").read_text()
    references = (root / "REFERENCES.md").read_text()
    glossary = (root / "studies/source/APPLICATIONS.md").read_text()
    for d in records:
        key = d["id"]
        assert index.count(f"[{d['title']}]({site}#{key})") == 1, key
        assert references.count(f'<a id="refs-{key}"></a>') == 1, key
        assert glossary.count(f'<a id="{key}"></a>') == int("statement" in d), key
    for f in (docs / "assets").glob("*.svg"):
        ET.parse(f)
    for f in (docs / "papers").glob("*.pdf"):
        x = f.read_bytes()
        assert x.startswith(b"%PDF-") and b"%%EOF" in x[-64:]
    dims = (docs / "assets/preview.png").read_bytes()
    assert (int.from_bytes(dims[16:20], "big"), int.from_bytes(dims[20:24], "big")) == (1200, 630)
    print(
        len(page.cards),
        "readers and cards,",
        len(page.links),
        "HTML references. Internal files, SVGs, social preview and generated Markdown links checked.",
    )
