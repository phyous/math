"""Build the static collection. All text, charts and links are available on one page."""

import sys
from html import escape as e

from additional import examples
from library import (
    check,
    groups,
    highlights,
    lean,
    linked,
    proof,
    records,
    release,
    replications,
    repo,
    root,
    site,
    studies,
    tallies,
    tracker,
    url,
)
from plots import chart
from signs_plot import signpanel

icons = {
    "go": '<path d="M5 12h14m-6-6 6 6-6 6"/>',
    "down": '<path d="M12 4v16m-6-6 6 6 6-6"/>',
    "up": '<path d="M12 20V4m-6 6 6-6 6 6"/>',
    "left": '<path d="M19 12H5m6 6-6-6 6-6"/>',
    "out": '<path d="M5 19 19 5M6 5h13v13"/>',
    "search": '<circle cx="10.5" cy="10.5" r="7"/><path d="m16 16 5 5"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "pause": '<path d="M9 6v12M15 6v12" stroke-width="3.3"/>',
    "play": '<path d="m7 4 12 8-12 8z" fill="currentColor" stroke="none"/>',
    "book": '<path d="M12 6C9 4 6 4 2 5v14c4-1 7-1 10 1 3-2 6-2 10-1V5c-4-1-7-1-10 1v14"/>',
    "copy": '<path d="M9 14l6-6M7 10l-3 3a5 5 0 0 0 7 7l3-3m-4-10 3-3a5 5 0 0 1 7 7l-3 3"/>',
    "clear": '<path d="m6 6 12 12M6 18 18 6"/>',
    "github": '<path stroke="none" fill="currentColor" d="M12 .8A11.4 11.4 0 0 0 8.4 23c.6.1.8-.25.8-.55v-2.12c-3.25.7-3.93-1.38-3.93-1.38-.54-1.36-1.3-1.72-1.3-1.72-1.05-.72.08-.71.08-.71 1.18.08 1.79 1.21 1.79 1.21 1.04 1.79 2.74 1.27 3.41.97.11-.76.41-1.27.75-1.57-2.6-.3-5.32-1.29-5.32-5.75 0-1.27.45-2.31 1.2-3.13-.13-.29-.53-1.49.11-3.09 0 0 .98-.32 3.2 1.19a11.3 11.3 0 0 1 5.82 0c2.22-1.51 3.2-1.19 3.2-1.19.64 1.6.24 2.8.12 3.09.74.82 1.19 1.86 1.19 3.13 0 4.47-2.73 5.44-5.33 5.73.42.36.79 1.07.79 2.17v3.16c0 .3.21.66.81.55A11.4 11.4 0 0 0 12 .8Z"/>',
}


def ico(key):
    return f'<svg class="icon {key}" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8" aria-hidden="true">{icons[key]}</svg>'


def logo():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-26 -26 52 52" width="40" height="40" aria-hidden="true">'
        + "".join(
            f'<ellipse rx="23" ry="11" fill="none" stroke="#f3c486" stroke-width="1.4" transform="rotate({j * 30})"/>'
            for j in range(6)
        )
        + '<circle r="4" fill="#fbdfaa"/></svg>'
    )


def xlink(u, t, css="ext"):
    return (
        f'<a class="{css}" href="{u}" target="_blank" rel="noopener noreferrer">{t}{ico("out")}</a>'
    )


def pdf(k, label="Read the paper", css="paper"):
    return xlink(f"papers/{k}.pdf", label + ' <span class="pdf">PDF</span>', css)


def eyebrow(i, d):
    status = "Reproduction · " if d["relation"] == "replication" else ""
    return f'<span class="tag"><b>{i:02}</b> {status}{e(d["field"])}</span>'


def card(i, d):
    k = d["id"]
    return f'''<article class="card" data-key="{k}" data-featured="{(list(highlights).index(k) + 1) if k in highlights else 0}" data-field="{d["topic"]}" data-link="{d["relation"]}">
    <a class="primary" href="#{k}">
        <div class="art"><img src="assets/{k}.svg" width="720" height="330" alt="" loading="{"eager" if i < 4 else "lazy"}" decoding="async"></div>
        {eyebrow(i, d)}
        <h3>{e(d["title"])}</h3>
    </a>
    <p>{e(d["finding"])}</p>
    <div class="card-foot"><a href="#{k}" tabindex="-1" aria-hidden="true">Read the story {ico("go")}</a>{xlink("papers/" + k + ".pdf", 'Paper <span class="sr">' + e(d["field"]) + ", PDF</span>", "pdf-link")}</div>
    </article>'''


def guide():
    return f"""<section id="release" aria-labelledby="release-title">
    <div class="wrap explainer">
      <div><div class="kicker">The source</div>
        <h2 id="release-title">What did the new math change?</h2>
        <p>The Langlands program connects questions about numbers with patterns in functions. A public project called {xlink(release, "gln")} posted proposed solutions to several long-standing problems, including some in that program.</p>
        <p>We asked what would follow if specific claims held. In {linked} studies we found a connection. The other {tallies["independent"]} findings use established mathematics. Our Lean files check selected steps in our work. The release has its own verification process.</p>
        <div class="links">{xlink(url("studies/source/APPLICATIONS.md"), f"See all {linked} connections")}{xlink(tracker, "Release verification status")}</div>
      </div>
      <div class="glossary">
      <div><b>{tallies["input"]}<small>studies</small></b><div><h3>A question the release could settle</h3><p>We can tell 1,024 wave patterns apart. To say those are <em>all</em> the patterns at that frequency, we need a further result from number theory.</p><button data-rel="input">Conditional claims {ico("go")}</button></div></div>
      <div><b>{tallies["extension"]}<small>studies</small></b><div><h3>A prediction on a much larger scale</h3><p>We checked which five sizes fit most model crystals. Extra assumptions help predict what happens when the fit has to be much tighter.</p><button data-rel="extension">Stronger estimates {ico("go")}</button></div></div>
      <div><b>{tallies["equivalence"]}<small>studies</small></b><div><h3>Two ways to ask the same question</h3><p>Can a crystal grid tell us something about prime numbers? We find cases where a prediction and a question in number theory each imply the other.</p><button data-rel="equivalence">Proposed equivalences {ico("go")}</button></div></div>
      <div><b>{tallies["independent"]}<small>studies</small></b><div><h3>Inspiration for a new search</h3><p>These studies use established mathematics. The black hole calculation is one of them.</p><button data-rel="independent">Independent studies {ico("go")}</button></div></div>
      <div><b>{tallies["replication"]}<small>prior work</small></b><div><h3>Reproductions</h3><p>We found earlier solutions during our literature checks. You can compare the proofs here. We keep these outside the research count.</p><button data-rel="replication">Reproductions {ico("go")}</button></div></div>
      <div><b>1<small>report</small></b><div><h3>A separate look at the sky</h3><p>We also included earlier work on images from the Roman Space Telescope. These observations have no mathematical dependence on the release.</p><a href="#roman">Telescope observations {ico("go")}</a></div></div>
      </div>
    </div></section>"""


def reader(i, d):
    k = d["id"]
    if "replay" in d:
        title, caption = d["chart"], d["caption"]
        graph = f'<img class="plate" src="assets/{k}.svg" width="720" height="330" loading="lazy" alt="{e(d["alt"])}">'
    elif k in examples:
        f, title, caption = examples[k]
        graph = f()
    else:
        title = d["chart"]
        caption = d["caption"]
        graph = chart({"plot": k})
    orig = xlink(d["original"], "Original explainer") if "original" in d else ""
    statement = ""
    if "statement" in d:
        statement = f"""<details class="origin"><summary>{e(d["theorem"])}</summary><p>{e(d["assumption"])}</p>
        <div class="links">{xlink(d["statement"], "Source statement")}{xlink(url("studies/source/APPLICATIONS.md") + "#" + k, "Source map")}</div></details>"""
    supplement = signpanel() if k == "billiards" else ""
    nextd = records[i % len(records)]
    link_source = url(f"studies/{k}/GUIDE.md")
    extra = ""
    result = ""
    compare = ""
    if k in highlights and k != "kerr":
        _, _, label, ref = highlights[k]
        compare = f'<div class="links">{xlink(ref, e(label))}</div>'
    if "replay" in d:
        result = f"<section><h2>What we found</h2><p>{e(d['finding'])}</p>{compare}</section>"
        compare = ""
        extra = f'<div class="links">{xlink(url("studies/" + k + "/review.md"), "Read the adversarial review")}</div>'
    if k == "kerr":
        extra = f"""<h3>What else turned up?</h3><p>The point where the orbit comes closest to the black hole slowly shifts. We found that this turning motion can make one effect of spin show up a whole step earlier in the calculation. The paper tests both predictions.</p>
        <div class="links">{xlink("https://arxiv.org/pdf/2611.30437#page=19", "Starting paper · Eq. B9")}{xlink(url("studies/kerr/family/combined.md"), "Second derivation")}</div>"""
    if "followup" in d:
        extra += f'<h3>What happened next?</h3><p>{e(d["update"])}</p><div class="links">{xlink(d["followup"], "Read the outside calculation")}</div>'
    if "precedent" in d:
        extra += f'<div class="links">{xlink(d["precedent"], "Read the earlier result")}</div>'
    if k == "roman":
        extra = """<h3>What else is in the images?</h3><p>One source varies in brightness roughly every 3.43 hours. A pair of stars may be moving together. And the shapes of thousands of background galaxies show a small pattern around galaxy clusters. Each has a different follow-up test.</p>"""
    return f'''<article class="reader" id="{k}" aria-labelledby="heading-{k}" data-tag="{e(d.get("theorem", ""))}" tabindex="-1">
    <div class="wrap">
      <div class="backbar"><a href="#studies" class="return">{ico("left")} Back to studies</a><button class="copy">{ico("copy")}<span>Copy link</span></button></div>
      <div class="read-grid">
       <div class="read-intro">{eyebrow(i, d)}
        <h1 id="heading-{k}">{e(d["title"])}</h1>
        <p class="lead">{e(d["detail"])}</p>
        <div class="links">{pdf(k, "Read the report" if k == "roman" else "Read the paper", "button")}{orig}</div></div>
       <div class="diagram"><figure class="chart"><h2>{e(title)}</h2>{graph}<figcaption>{e(caption)}</figcaption></figure></div>
       <div class="read-copy">
        {result}
        <section><h2>Why it matters</h2><p>{e(d["why"])}</p>{extra}{compare}</section>
        <section><h2>What we checked</h2><p>{e(d["test"])}</p><p>{e(d["limit"])}</p></section>
        <section><div class="kicker">{groups[d["relation"]][0]}</div><h2>How the math release fits</h2><p>{e(d["connection"])}</p>
        {statement}<div class="links"><a class="ext" href="#release">About the release {ico("go")}</a></div></section>
       </div></div>
      {supplement}
      <section class="evidence">
        <div><div class="kicker">Review the evidence</div><h2>{"Data and methods" if k == "roman" else "Proof and calculations"}</h2><p>{e(d["proof"])}</p>
        <div class="links">{xlink(link_source, "Study guide")}{xlink(url(proof(k)), "Argument" if k != "roman" else "Analysis")}{xlink(url("studies/" + k), "Data and code")}{xlink(url("REFERENCES.md") + "#refs-" + k, "Sources")}</div></div>
        <div><div class="kicker">Formal verification</div><h2>What Lean checks</h2><p>{e(d["lean"])}</p>
        <div class="links">{xlink(url(lean(k)), "Lean files" if k == "kerr" else "Lean file")}{xlink(repo + "/blob/main/REPRODUCE.md", "Reproduce")}</div></div>
      </section>
      <div class="read-end"><div class="status">AI-assisted research draft · Independent review pending</div>{pdf(k, "Full paper")}</div>
      <a href="#{nextd["id"]}" class="related"><div><span class="kicker">Next · {e(nextd["field"])}</span><strong>{e(nextd["title"])}</strong></div>{ico("go")}</a>
    </div></article>'''


def make():
    desc = f"What we found, why it matters and how to check it. Explore {studies} candidate findings, {replications} and a report from the Roman Space Telescope."
    headline = "Math in the Wild · Philip Youssef"
    fields = ["Physics", "Astronomy", "Engineering", "Mathematics"]
    buttons = "".join(
        f'<button data-topic="{a}" aria-pressed="false">{a} <small>{sum(d["topic"] == a for d in records)}</small></button>'
        for a in fields
    )
    links = "".join(f'<option value="{g}">{v[0]}</option>' for g, v in groups.items())
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{headline}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#081b24">
<link rel="canonical" href="{site}">
<meta property="og:type" content="website">
<meta property="og:title" content="{headline}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{site}">
<meta property="og:image" content="{site}assets/preview.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{headline}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site}assets/preview.png">
<meta property="og:image:alt" content="A golden orbit around a black hole beside the title Math in the Wild">
<meta name="twitter:image:alt" content="A golden orbit around a black hole beside the title Math in the Wild">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="preload" href="fonts/newsreader-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/newsreader-latin-wght-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/dm-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="charts.css">
<script>document.documentElement.classList.add('js')</script>
<script defer src="experiments.js"></script><script defer src="library.js"></script><script defer src="orbit.js"></script>
</head>
<body id="top">
<a class="skip" href="#studies">Skip to the studies</a>
<header><nav aria-label="Primary" class="wrap">
<a class="brand" href="#top">{logo()}Philip Youssef</a><div class="navlinks">
<a href="#studies">Studies</a><a href="#release">The math<span> release</span></a>
{xlink(repo, ico("github") + '<span>GitHub</span><span class="sr"> repository</span>', "git")}
</div></nav></header>
<main>
<div id="home">
<section class="hero" aria-labelledby="hero-title">
<div class="wrap hero-body">
<div class="intro">
<div class="kicker">Open research <span>·</span> December 2026</div>
<h1 id="hero-title">Math in<br> the <em>Wild.</em></h1>
<p>When should a telescope look for a planet? What do gravitational waves carry away from an orbit? Explore {studies} candidate findings, {replications} and one report from the Roman Space Telescope.</p>
<div class="links"><a href="#studies" class="button">Explore the studies {ico("down")}</a>{pdf("collection", "Collected papers")}</div>
<div class="status">AI-assisted drafts · Independent review pending</div>
</div>
<figure class="feature">
  <div class="visual">
    <canvas width="1000" height="1000" id="orbit" role="img" aria-label="Illustration of precession. A small object circles a spinning black hole. The closest point shifts a little on each lap. Motion and scale are exaggerated.">A slowly turning orbit around a black hole.</canvas>
    <noscript><img src="assets/kerr.svg" alt="An illustration of the shifting orbit of a small body around a black hole"></noscript>
    <button id="motion" type="button" aria-label="Pause orbit" title="Pause orbit">{ico("pause")}{ico("play")}</button>
  </div>
  <figcaption><a href="#kerr"><span>Study 04</span> Gravitational waves {ico("go")}</a></figcaption>
</figure></div>
</section>
<section id="studies" aria-labelledby="index-title">
<div class="wrap">
 <div class="shelf" id="highlights">
   <div><h2 id="index-title">The studies</h2><p class="inventory">{studies} research drafts · {replications} · 1 observing report</p></div>
   <div class="tools">
     <label class="find">{ico("search")}<input id="search" type="search" autocomplete="off" placeholder="Search studies" aria-label="Search studies"></label>
     <label class="select"><select id="relation" aria-label="Connection to the math release"><option value="">All connections</option>{links}</select>{ico("chevron")}</label>
   </div>
 </div>
 <div class="tabs" role="group" aria-label="Browse by collection or subject"><button data-topic="" aria-pressed="true">All <small>{len(records)}</small></button><button data-topic="highlights" id="highlight-tab" aria-pressed="false">Highlights <small>{len(highlights)}</small></button>{buttons}</div>
 <div class="results"><div id="summary" aria-live="polite"><span class="sr">{len(records)} studies</span></div><button id="reset" hidden>Clear filters {ico("clear")}</button>
 <div class="sort"><label for="order">Order</label><select id="order"><option value="curated" hidden>Reading order</option><option value="recent" selected>Newest first</option><option value="book">Book order</option><option value="subject">Field A–Z</option></select></div></div>
 <div class="cards">
 {"".join(card(i, d) for i, d in enumerate(records, 1))}
 </div>
 <div class="empty" hidden><h3>No matching studies</h3><p>Try a shorter search or clear the filters.</p></div>
</div>
</section>
{guide()}
</div>
{"".join(reader(i, d) for i, d in enumerate(records, 1))}
</main>
<footer>
 <div class="wrap">
   <div><a class="brand" href="#top">{logo()}Math in the Wild</a>
    <p>Research by Philip Youssef with AI assistance. We ran our own checks. Independent review of the science and its novelty is still pending.</p>
   </div>
   <div class="footlinks">{pdf("collection", "Collected papers")}{xlink(repo + "/tree/main/formal", "What Lean verifies")}{xlink(repo, "GitHub")}{xlink(repo + "/issues/new", "Report an issue")}</div>
 </div>
</footer>
</body>
</html>
'''


if __name__ == "__main__":
    check()
    for path, s in [("index.html", make()), ("assets/mark.svg", logo() + "\n")]:
        s = "\n".join(v.rstrip() for v in s.splitlines()) + "\n"
        p = root / "docs" / path
        if "--check" in sys.argv:
            assert p.read_text() == s, p
        else:
            p.write_text(s)
