"""Local, small visual tests for the earlier studies."""

import json
from math import cos, log, pi

from plots import choice, data


def option(i, name, label):
    return (
        f'<label for="{i}">{label}</label><select id="{i}">'
        + "".join(f'<option value="{j}">{a}</option>' for j, a in enumerate(name))
        + "</select>"
    )


def slider(i, label, lo, hi, val, step):
    return f'<div class="celltool"><label for="{i}">{label} <output for="{i}" id="{i}-label"></output></label><input id="{i}" type="range" min="{lo}" max="{hi}" value="{val}" step="{step}"></div>'


def kerr():
    return (
        """<svg viewBox="0 0 340 168" role="img" aria-label="An orbit that stretches as its eccentricity increases.">
    <ellipse id="ke-orbit" rx="80" ry="69.282" cx="170" cy="82" fill="#eaf2ec" stroke="#026e60" stroke-width="2.1"/>
    <path d="M90 82H250" stroke="#7d9b94" stroke-dasharray="3 4"/>
    <circle id="ke-hole" cx="130" cy="82" r="10" fill="#091e22" stroke="#D8904D" stroke-width="3"/>
    <circle cx="250" cy="82" r="4.5" fill="#B75115" stroke="#fff" stroke-width="1.3"/>
    </svg>"""
        + slider("ke", "Orbit stretch", 0, 0.9, 0.5, 0.01)
        + """<div class="report"><div>Predicted coefficient <b id="ke-result"></b></div></div>"""
    )


def antennas():
    a = [list(map(int, r["layout"].split())) for r in data("antennas/census", "reliability")[:4]]
    assert len(a) == 4 and all(len(row) == 20 and row[-1] == 72 for row in a)
    return (
        """<div class="choices">"""
        + option("ar-layout", ["Layout " + x for x in "ABCD"], "Pick a layout")
        + '''</div>
    <svg id="ar-line" role="img" aria-label="The failed receiver is marked with a cross" viewBox="0 0 362 69" data-layouts="'''
        + json.dumps(a)
        + """"></svg>"""
        + slider("ar", "Failed receiver position", 1, 18, 10, 1)
        + """<div class="report"><div>Distances recovered <b id="ar-count"></b></div>
    <svg viewBox="0 0 348 80" id="ar-grid" role="img" aria-label="Each green square represents one distance still covered"></svg>
    <span>Each square is one distance, from 1 to 72.</span></div>"""
    )


def rossby():
    cases = []
    for r in data("rossby", "intervals"):
        a = int(r["L"])
        if a != int(r["x"]):
            continue
        predicted = 0.020058895 * a**3
        actual = int(r["trios"])
        rows = ""
        for label, v, c in [("Prediction", predicted, "#006d59"), ("Count", actual, "#ac4914")]:
            rows += f'<div><span>{label}</span><b>{v:,.0f}</b></div><div class="measure"><i style="width:{95 * v / max(predicted, actual):.3f}%;background:{c}"></i></div>'
        cases.append(
            (
                f"{a:,}",
                f'<div class="compare">{rows}<p>The formula is off by <b>{100 * abs(predicted - actual) / actual:.2f}%</b> of the actual count.</p></div>',
            )
        )
    return choice("ro", "Choose the largest allowed wave index", cases[::-1])


def pulses():
    cases = []
    for model, values in [
        ("Changes by step", [(4, 23 / 6), (5, 3.871944)]),
        ("Fixed for each command", [(4, 91 / 30), (4, 2.670340)]),
    ]:
        rows = ""
        for name, (n, v) in zip(["Quarter-turns", "V rotations"], values):
            rows += f'<div class="pulse"><b>{name}</b><span>{n} pulse limit</span></div><div class="pulse-bars">'
            for j in range(n):
                rows += f'<i style="background:{"#077464" if j < 4 else "#ba581b"}"></i>'
            rows += (
                f'</div><span class="minor">Shortest average at this limit is {v:.3f} pulses</span>'
            )
        cases.append((model, rows))
    return choice("pu", "How does the error change?", cases)


def crystal():
    vals = [r for r in data("crystal/crystal/direct", "averages") if int(r["energy"]) == 0]
    ref = log(4 / 3) / (4 * pi**2)
    n = len(vals)
    lines = ""
    for j, (k, label, c) in enumerate(
        [
            ("DOS", "Number of states per unit energy", "#ac4914"),
            ("T", "Weighted by speed squared", "#006d59"),
        ]
    ):
        y = 94 + 118 * j
        x = lambda i: 10 + 310 * i / (n - 1)
        m = max(float(r[k]) for r in vals)
        lines += f'<text x="10" y="{y - 72}">{label}</text><path stroke="#bed3cc" d="M10 {y}h310"/>'
        if k == "T":
            lines += (
                f'<path d="M10 {y - 55 * ref / m}h310" stroke="#235466" stroke-dasharray="4 3"/>'
            )
        pts = [(x(i), y - 55 * float(r[k]) / m) for i, r in enumerate(vals)]
        lines += (
            '<polyline points="'
            + " ".join(f"{u:.1f},{v:.1f}" for u, v in pts)
            + f'" stroke="{c}" stroke-width="2" fill="none"/>'
        )
        for i, (u, v) in enumerate(pts):
            lines += f'<circle cx="{u:.1f}" cy="{v:.1f}" r="3.6" fill="{c}"><title>{float(vals[i][k]):.6f}</title></circle>'
    return f"""<svg viewBox="0 0 334 248" role="img" aria-label="The state density rises while the speed-weighted value nearly levels out"><g fill="#294c45" font-size="14">{lines}<text x="10" y="237">Wider band</text><text x="320" y="237" text-anchor="end">Narrower band</text></g></svg>"""


def geodesic():
    return (
        slider("ge", "How much bigger?", 0, 8, 3, 1)
        + """<div class="report">
    <div>Extra waiting time <b id="ge-result"></b></div><span>In the model’s time units, at fixed starting radius.</span></div>
    <svg viewBox="0 0 345 145" role="img" id="ge-plot" aria-label="The transition moves later as the space grows. The width of the window stays the same."></svg>"""
    )


def roman():
    keep = [r["ref"] for r in data("roman/data", "motion") if r["strict"] == "True"]
    points = data("roman/data", "observations")
    assert len(keep) == 9
    choices = []
    for name in keep:
        pts = [a for a in points if a["ref"] == name]
        y0 = float(pts[0]["dec"])
        loc = [(-float(a["ra"]) * cos(y0 * pi / 180), float(a["dec"])) for a in pts]
        x, y = zip(*loc)
        scale = min(278 / (max(x) - min(x)), 142 / (max(y) - min(y)))
        coords = [
            (166 + scale * (a - (min(x) + max(x)) / 2), 96 - scale * (b - (min(y) + max(y)) / 2))
            for a, b in loc
        ]
        m = sum(a["test"] == "Fit" for a in pts)
        h = f'<svg viewBox="0 0 332 190" role="img" aria-label="{name}, {m} observations in the fit and {len(pts) - m} others"><rect x="1" y="1" width="330" height="188" rx="8" fill="#eef4ef"/><text x="17" y="26" fill="#43665c" font-size="12">N ↑</text>'
        for (x, y), r in zip(coords, pts):
            c = "#006d59" if r["test"] == "Fit" else "#cf6922"
            h += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.25" fill="{c}" stroke="#fff" stroke-width=".5"><title>{r["utc_est"][:16]} · {r["filter"]}</title></circle>'
        h += (
            "</svg>"
            + f'<div class="legend"><span>{m} used in fit</span><span>{len(pts) - m} other positions</span></div>'
        )
        choices.append((name, h))
    return choice("rm", "Select one of the nine tracks", choices)


examples = {
    "kerr": (
        kerr,
        "Stretch the orbit",
        "The value is one correction in the formula, in the paper’s units. A negative value here does not tell you the total angular momentum loss. The oval illustrates the shape.",
    ),
    "antennas": (
        antennas,
        "Take out one receiver",
        "The slider visits all 18 interior positions in order. For each failure, we compute the distances between every pair left standing. The endpoints have to stay in place.",
    ),
    "rossby": (
        rossby,
        "Compare the estimate with a count",
        "Each example counts trios above a threshold that grows with the box. Here the paper’s two inputs, L and x, have the same value.",
    ),
    "pulses": (
        pulses,
        "Switch the calibration error",
        "The limit is the most pulses a run ever needs. The average can be lower because the experiment picks short sequences more often.",
    ),
    "crystal": (
        crystal,
        "Zoom in on a peak",
        "Each step halves the width of the energy band at the first peak. Each plot starts at zero and uses its own scale. The dashed line marks the predicted speed-weighted limit of about 0.00729.",
    ),
    "geodesic": (
        geodesic,
        "Try a larger space",
        "Each doubling adds about 0.347 time units. The width shown is illustrative. The bound depends on how close to even you want the odds to be.",
    ),
    "roman": (
        roman,
        "Follow a moving point",
        "These are positions measured in Roman images, with north up and east to the left. Each view uses its own scale. Some measurements overlap. A short series alone cannot identify an orbit.",
    ),
}
