"""Turn an admitted study's public Markdown source into a typeset research draft."""

import json
import re
import subprocess
from pathlib import Path

base = Path(__file__).resolve().parents[1]
github = "https://github.com/phyous/math/"


def latex(s):
    for a, b in [
        ("‑", "-"),
        ("−", "-"),
        ("\u2009", " "),
        (" ", " "),
        ("≥", r"$\geq$"),
        ("≤", r"$\leq$"),
        ("≈", r"$\approx$"),
        ("→", r"$\to$"),
        ("×", r"$\times$"),
    ]:
        s = s.replace(a, b)
    return subprocess.run(
        [
            "pandoc",
            "-f",
            "markdown+tex_math_dollars",
            "-t",
            "latex",
            "--shift-heading-level-by=-1",
            "--wrap=none",
            # The article template uses plain verbatim blocks.
            "--syntax-highlighting=none",
        ],
        input=s,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def render(work, d):
    k = d["id"]
    preamble = (base / "press/article.tex").read_text()
    src = (base / "studies" / k / "paper.md").read_text().strip()
    assert src.startswith("## Abstract"), k
    src = re.sub(r"^(##+)\s+\d+(?:\.\d+)*\.?\s+", r"\1 ", src, flags=re.MULTILINE)
    abstract, body = re.split(
        r"(?=^##\s+)", src[len("## Abstract") :].strip(), maxsplit=1, flags=re.MULTILINE
    )
    tex = latex(body)
    assert r"\#\#" not in tex, (k, "Insert a blank line before Markdown headings")
    tex = re.sub(
        r"\\section\{(References|Sources|Literature|Bibliography)\}", r"\\section*{\1}\\small", tex
    )
    if k in {"shadow", "talbot"}:
        tex = tex.replace(r"\section*{References}", r"\clearpage\section*{References}")
    if k == "flagrows":
        # The two savings columns retain thirteen decimal places.
        token = r"\real{0.1429}"
        assert tex.count(token) == 7
        for width in (157, 115, 115, 109, 109, 197, 197):
            tex = tex.replace(token, rf"\real{{0.{width}}}", 1)
        tex = r"\setlength{\tabcolsep}{3pt}" + "\n" + tex
    if k == "ripples":
        # Equal sevenths rounded up by Pandoc and narrow numerical columns.
        tex = (
            r"\setlength{\tabcolsep}{4pt}" + "\n" + tex.replace(r"\real{0.1429}", r"\real{0.1428}")
        )
    # Keep long tables and final bibliographies with their headings in print.
    for phrase in json.loads((base / "press/breaks.json").read_text()).get(k, []):
        assert phrase in tex, (k, phrase)
        tex = tex.replace(phrase, r"\clearpage" + "\n" + phrase, 1)
    extra = ""
    if d.get("statement"):
        extra = r"\quad\href{" + d["statement"] + "}{Release statement}"
    revised = ""
    if d["edition"] == "reviewed":
        revised = "\n\nWe revised this draft on 31 December 2026 after two AI-assisted reviews. Claude (Anthropic) helped review and edit the revision."
    end = rf"""
\section*{{Reproduction and scope}}
\small
{latex(d["lean"])}{revised}

\noindent\href{{{github}tree/main/studies/{k}}}{{Paper, data and code}}\quad
\href{{{github}blob/main/studies/{k}/review.md}}{{Adversarial review}}\quad
\href{{{github}blob/main/formal/{k.capitalize()}.lean}}{{Lean certificate}}{extra}

\end{{document}}"""
    start = rf"""
\begin{{center}}
{{\fontsize{{21}}{{24}}\selectfont\bfseries\color{{blackgreen}}{latex(d["paper"])}\par}}
\vspace{{10pt}}
{{\large Philip Youssef\enspace $\cdot$\enspace OpenAI Codex\par}}
\vspace{{2pt}}
{{\small Research direction \enspace $\cdot$\enspace AI-assisted analysis and manuscript\par}}
\end{{center}}
\vspace{{2pt}}
\begin{{list}}{{}}{{\leftmargin=18pt\rightmargin=18pt}}\item\small
\textbf{{Abstract.}} {latex(abstract)}
\end{{list}}
"""
    (work / "paper.tex").write_text(preamble + start + "\n" + tex + "\n" + end + "\n")
