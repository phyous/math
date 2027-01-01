# /// script
# requires-python = ">=3.11"
# dependencies = ["pypdf==6.21.4"]
# ///
"""Index persistent identifiers and recent primary preprints cited in each paper. No network needed."""

import json
import re
import sys
from collections import defaultdict
from urllib.parse import unquote, urlsplit

from library import records, root, site
from pypdf import PdfReader


def identifier(link):
    parts = urlsplit(link)
    path = unquote(parts.path).lstrip("/")
    if parts.netloc == "arxiv.org" and path.startswith(("abs/", "pdf/")):
        return "arxiv:" + re.sub(r"(?:v[0-9]+)?(?:\.pdf)?$", "", path.split("/", 1)[1])
    if parts.hostname == "hexagonmath.org":
        match = re.fullmatch(r"(?:abs/)?(\d{4}\.\d{5})(?:v\d+)?/?", path)
        if match:
            return "hexagon:" + match[1]
    if parts.hostname == "github.com":
        match = re.fullmatch(
            r"openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/(.+)/(?:paper|guide)\.pdf", path
        )
        if match:
            return "openai:" + match[1]
    if parts.netloc == "doi.org":
        return "doi:" + path
    return None


def references(k):
    links = {}
    for page in PdfReader(root / f"docs/papers/{k}.pdf").pages:
        for mark in page.get("/Annots", []):
            link = str(mark.get_object().get("/A", {}).get("/URI") or "")
            key = identifier(link)
            if key:
                # Retain an actual source link, including its version or page when supplied.
                links.setdefault(key, link.replace("(", "%28").replace(")", "%29"))
    return links


def make():
    names = json.loads((root / "press/titles.json").read_text())
    # The preprint metadata uses an author-defined TeX abbreviation for beta.
    names["arxiv:1307.8272"] = names["arxiv:1307.8272"].replace(r"$\b$", "β")
    by_key = defaultdict(list)
    refs = {}
    for i, d in enumerate(records, 1):
        k = d["id"]
        refs[k] = references(k)
        assert refs[k], k
        for key in refs[k]:
            by_key[key].append((i, k))
    assert names.keys() == by_key.keys(), names.keys() ^ by_key.keys()
    arxiv = sum(tag.startswith("arxiv:") for tag in by_key)
    doi = sum(tag.startswith("doi:") for tag in by_key)
    hexagon = sum(tag.startswith("hexagon:") for tag in by_key)
    openai = sum(tag.startswith("openai:") for tag in by_key)
    assert len(by_key) == arxiv + doi + hexagon + openai
    body = f"""# Sources by study

[Collection](README.md#table-of-contents) · [Illustrated explanations]({site}) · [Connections to the math release](studies/source/APPLICATIONS.md)

The {len(records)} manuscripts link to **{arxiv} arXiv records**, **{doi} DOIs**, **{hexagon} HexagonMath preprints** and **{openai} papers from OpenAI’s December 31 release**. This index lets you search for a paper by title and see which studies use it. Select the number after “also in” to compare the other study. The manuscript gives the exact theorem, page or data source where applicable.

We read the links from the [individual PDFs](docs/papers), grouped versions of each arXiv or HexagonMath identifier and kept the first link for each identifier in each study. Titles come from [arXiv](https://info.arxiv.org/help/api/index.html), [Crossref](https://www.crossref.org/), [DataCite](https://datacite.org/), [HexagonMath](https://hexagonmath.org/) and [OpenAI’s release history](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/history.md#december-31-2026). A preprint and its journal DOI can count separately. Books, repositories and other sources without these links remain in the articles. Checking identifiers and titles leaves the scientific claims and their priority open to review.

"""
    for i, d in enumerate(records, 1):
        k = d["id"]
        body += f'<a id="refs-{k}"></a>\n\n## {i:02} · {d["field"]}\n\n'
        body += f"[{d['title']}]({site}#{k}) · [PDF](docs/papers/{k}.pdf) · [Guide](studies/{k}/GUIDE.md)\n\n"
        for key, link in refs[k].items():
            kind, tag = key.split(":", 1)
            if kind == "hexagon":
                tag = "HexagonMath " + tag
            if kind == "openai":
                tag = "OpenAI · 31 Dec 2026"
            peer = ", ".join(f"[{n:02}](#refs-{s})" for n, s in by_key[key] if s != k)
            suffix = f" · also in {peer}" if peer else ""
            body += f"- [{tag}]({link}) · {names[key]}{suffix}\n"
        body += "\n"
    return body.rstrip() + "\n"


if __name__ == "__main__":
    target = root / "REFERENCES.md"
    data = make()
    if "--check" in sys.argv:
        assert target.read_text() == data, "Rebuild REFERENCES.md"
    else:
        target.write_text(data)
    print("Checked the source index against", len(records), "PDFs")
