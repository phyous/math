import csv
import html
import math
from pathlib import Path

from billiards_plot import billiard_chart
from cadence_plot import cadence_chart
from echo_plot import echo
from photon_plot import photon_chart
from spin_plot import spin_chart

lab = Path(__file__).resolve().parent.parent / "studies"


def data(key, file):
    with (lab / key / (file + ".csv")).open() as f:
        return list(csv.DictReader(f))


def choice(key, label, options):
    h = (
        '<div class="choices"><label for="'
        + key
        + '-pick">'
        + label
        + '</label><select id="'
        + key
        + '-pick" onchange="for(const [i,t] of Array.from(this.nextElementSibling.children).entries())t.hidden=i!==this.selectedIndex">'
    )
    h += "".join("<option>" + html.escape(s) + "</option>" for s, chart in options)
    h += '</select><div aria-live="polite">'
    h += "".join(
        "<div" + (" hidden" if k else "") + ">" + s + "</div>" for k, (_, s) in enumerate(options)
    )
    return h + "</div></div>"


def sky():
    rows = data("sky", "accuracy")
    samples = [("One wavelength · shell 5", float(rows[0]["aligned"]), float(rows[0]["blind_lo"]))]
    for x in data("sky", "broad"):
        if x["cube_side_over_diameter"] in ["1.25", "1.5", "2"]:
            samples.append(
                (
                    "Mixed · cube size × " + x["cube_side_over_diameter"],
                    float(x["aligned_lo"]),
                    float(x["blind_lo"]),
                )
            )
    options = []
    for i, (t, a, b) in enumerate(samples):
        digits = 2 if i < 3 else 4
        h = f'<svg viewBox="0 0 350 198" role="img" aria-label="{t}. Known {a * 100:.5f} percent. Hidden {b * 100:.5f} percent."><g fill="#294c45" font-size="14">'
        for j, (label, z) in enumerate([("Cube’s axes shown", a), ("Cube’s axes hidden", b)]):
            y = 29 + j * 75
            end = 21 + 3050 * (z - 0.5)
            color = ("#006D59", "#ac4914")[j]
            h += f'<text x="20" y="{y}">{label}</text><text x="330" text-anchor="end" font-weight="630" y="{y}" fill="{color}" font-size="18">{100 * z:.{digits}f}%</text>'
            h += f'<path d="M21 {y + 24}H326" stroke="#d6e5dc" stroke-width="9"/><path d="M21 {y + 24}H{end}" stroke="{color}" stroke-width="9"/><circle cx="{end}" cy="{y + 24}" r="6" fill="{color}" stroke="#fffef9" stroke-width="1.3"/>'
        h += '<path d="M21 39V146" stroke="#48625e" stroke-dasharray="3 3"/><text x="21" y="167">50%</text><text x="21" y="185" font-size="13">Coin flip</text><text x="173.5" text-anchor="middle" y="167">55%</text><text x="326" y="167" text-anchor="end">60%</text></g></svg>'
        options.append((t, h))
    return choice("sky", "Choose a simulation", options)


def other(d):
    return {
        "photon": photon_chart,
        "sky": sky,
        "cell": cell,
        "waves": waves,
        "ring": ring,
        "cavity": cavity,
        "echo": echo,
        "paths": paths,
        "spin": lambda: spin_chart(choice, data),
        "cadence": lambda: cadence_chart(choice, data),
        "billiards": lambda: billiard_chart(data),
    }[d["plot"]]()


def cell():
    s = '<svg role="img" aria-label="Share fitting the one percent limit. One size, 40 percent. Five sizes, 92 percent. All 51, just under 100 percent." viewBox="0 0 360 126"><g font-size="14" fill="#27463d"><text x="0" y="19" font-weight="550">Shapes that fit the 1% stretch limit</text>'
    for i, (text, v) in enumerate([("1 size", 40.289), ("5 sizes", 91.96), ("51 sizes", 99.878)]):
        y = 43 + 30 * i
        color = ("#71948c", "#006d59", "#71948c")[i]
        s += f'<text x="0" y="{y + 5}">{text}</text><path d="M66 {y}H286" stroke="#d3e2d9" stroke-width="12"/><path d="M66 {y}H{66 + v * 2.2}" stroke="{color}" stroke-width="12"/><text x="356" y="{y + 5}" text-anchor="end">{v:.2f}%</text>'
    s += "</g></svg>"
    s += """<div class="celltool">
 <label for="cell-ratio">Side length ratio <output id="cell-ratio-label">1.60 ×</output></label>
 <input id="cell-ratio" type="range" min="1" max="3" step="0.01" value="1.6">
 <label for="cell-angle">Angle between sides <output id="cell-angle-label">75°</output></label>
 <input id="cell-angle" type="range" min="60" max="120" step="1" value="75">
 <div class="report" aria-live="polite"><div>Best of five <b id="cell-menu">432 units · 0.568%</b></div><div>Best of all 51 <b id="cell-all">429 units · 0.216%</b></div><strong id="cell-status">The five sizes include a fit.</strong><span id="cell-vectors"></span></div></div>"""
    return s + "<script>" + (lab / "cell/match.js").read_text() + "</script>"


def waves():
    h = '<svg viewBox="0 0 375 252" role="img" aria-label="Two overlap matrices. With equal weights the worst mean-square error is 25.87 percent. The calibrated rule is exact for these inputs."><g fill="#284a43" font-size="14">'
    for j, name in enumerate(["unweighted", "weighted"]):
        x = 2 + 196 * j
        h += f'<text x="{x + 87}" y="25" text-anchor="middle" font-weight="575">{["Equal", "Calibrated"][j]} weights</text><rect x="{x}" y="39" width="175" height="175" fill="#fffefa"/>'
        with (lab / "waves" / (name + ".csv")).open() as fp:
            for k, r in enumerate(csv.reader(fp)):
                for l, z in enumerate(r):
                    err = abs(float(z) - int(k == l))
                    if l != k and err < 1e-9:
                        continue
                    px = x + l * 7
                    py = 39 + k * 7
                    if k == l:
                        h += f'<rect x="{px}" y="{py}" width="6.8" height="6.8" fill="#046857"/>'
                    if err > 1e-9:
                        h += f'<rect x="{px}" y="{py}" width="6.8" height="6.8" fill="#cc5217" opacity="{min(1, (err / 0.2) ** 0.57):.3f}"/>'
        h += f'<text x="{x + 87}" y="238" text-anchor="middle" font-weight="600">{["25.87% max error", "0% max error"][j]}</text>'
    return h + "</g></svg>"


def ring():
    rows = data("ring", "signs")
    pct = lambda r: 100 * float(r["fraction_of_no_zeros"])
    Y = lambda p: 178 - (p - 1.4) * 440
    h = '<svg role="img" aria-label="Frequency by sign pattern, ranging from 1.44 to 1.66 percent. The long-run prediction for each is 1.5625 percent." viewBox="0 0 380 221"><g fill="#284a43" font-size="13">'
    for q in [1.4, 1.5, 1.6, 1.7]:
        h += f'<text x="40" y="{Y(q) + 4}" text-anchor="end">{q}%</text><path d="M45 {Y(q)}H375" stroke="#baced1"/>'
    h += f'<path d="M45 {Y(1.5625)}H375" stroke="#b04b15" stroke-width="2.1" stroke-dasharray="4 3"/><path d="M45 15h19" stroke="#b04b15" stroke-width="2"/><text x="70" y="19">Predicted share per pattern · 1.5625%</text>'
    for i, r in enumerate(rows):
        h += f'<circle cx="{50 + 5.07 * i}" cy="{Y(pct(r))}" r="3.5" fill="#006e57" stroke="#fff" stroke-width=".75"><title>{r["signs_in_survey_order"]} · {r["count"]} primes · {pct(r):.3f}%</title></circle>'
    h += '<text x="45" y="203">+ + + + + +</text><text x="210" y="203" text-anchor="middle">64 patterns</text><text x="375" y="203" text-anchor="end">− − − − − −</text></g></svg>'
    return h


def cavity():
    options = []
    for prefix, n in [("holdout-", 1024), ("", 512)]:
        labels = ["Nearby frequencies", "Wide spacing"]
        rows = [data("cavity", prefix + g + "-checks") for g in ["close", "spread"]]
        good = [[r for r in rs if float(r["least_single"]) >= 0.5] for rs in rows]
        misses = [sum(float(r["alternative_min"]) < 0.5 for r in rs) for rs in good]
        counts = [len(rs) for rs in good]
        assert (counts, misses) == (([790, 789], [594, 26]) if prefix else ([399, 411], [315, 30]))
        title = ", ".join(f"{labels[i]} {misses[i]} of {counts[i]}" for i in range(2))
        h = f'<svg viewBox="0 0 350 177" role="img" aria-label="{title}"><g fill="#294c45" font-size="14">'
        for j, lab in enumerate(labels):
            y = 24 + 83 * j
            c = ["#ae4612", "#006d59"][j]
            v = misses[j] / counts[j]
            h += f'<text x="10" y="{y}" font-weight="540">{lab}</text><text x="340" y="{y + 2}" text-anchor="end" font-size="19" font-weight="640" fill="{c}">{v * 100:.1f}%</text>'
            h += f'<path d="M10 {y + 22}H340" stroke="#c9ddd5" stroke-width="13"/><path d="M10 {y + 22}H{10 + 330 * v}" stroke="{c}" stroke-width="13"/><text x="10" y="{y + 49}">{misses[j]} out of {counts[j]} spots</text>'
        options.append(
            (("Second" if prefix else "First") + f" test · {n:,} spots", h + "</g></svg>")
        )
    return choice("cavity", "Choose a sample", options)


def paths():
    o = '<svg viewBox="0 0 360 161" role="img" aria-label="A path across a size six grid. Its first segment goes past the dot two units right and one up. Rule 3 forbids that."><g font-size="14" fill="#24463c">'
    for j in range(7):
        for k in range(7):
            o += f'<circle cx="{12 + j * 22}" cy="{145 - k * 22}" r="2.4" fill="#96b4ab"/>'
    o += '<path d="M12 145 L100 101 L144 13" fill="none" stroke="#046857" stroke-width="3.2"/><path d="M12 145H56V123" fill="none" stroke="#b14514" stroke-width="1.5" stroke-dasharray="3 2"/><circle cx="56" cy="123" r="7" fill="#b14514" stroke="#fff" stroke-width="2"/><circle cx="12" cy="145" r="4.5" fill="#046857"/><circle cx="144" cy="13" r="4.5" fill="#046857"/><path d="M56 114V47H168" stroke="#a24213" stroke-width="1.2" fill="none" stroke-dasharray="3 2"/>'
    o += '<g><text x="179" y="24" font-weight="550" fill="#a24213">First dot on this line</text><text x="179" y="51">2 right + 1 up = 3</text><text x="179" y="86" fill="#00634d" font-weight="570">Rule 1 allows this.</text><text x="179" y="113" fill="#a24213" font-weight="570">Rule 3 makes you</text><text x="179" y="134" fill="#a24213" font-weight="570">turn at the dot.</text></g></g></svg>'
    rows = data("paths", "exact")
    large = data("paths", "giant")
    options = []

    def add(title, rule, gap, detail):
        color = "#ad4314" if rule == 3 else "#00664d"
        options.append(
            (
                title,
                f'<p style="color:{color};font-size:1.24rem;line-height:1.25;margin:14px 0 6px;font-weight:600">Rule {rule} wins by {gap}</p><span style="font-size:.87rem;color:#27463d">{detail}</span>',
            )
        )

    for k in [6, 10, 20, 100, 320, 1024]:
        r = rows[k - 1]
        desc = (
            f"Rule 1 gives {int(r['one']):,} paths and Rule 3 gives {int(r['three']):,}."
            if k <= 20
            else "Ratio from exact counts, rounded."
        )
        add(f"{k:,} × {k:,} grid", 3, f"{float(r['three_over_one']):.2f}×", desc)
    assert float(large[2]["log10_ratio_lower"].split(" ")[0][1:]) > 150
    assert float(large[4]["log10_ratio_upper"].split(" ")[0][1:]) < -379
    add(
        "10³⁵ squares per side",
        1,
        "over 10¹⁵⁰×",
        "A lower bound. That’s a factor of at least 1 followed by 150 zeros.",
    )
    add(
        "10³⁷ squares per side",
        3,
        "over 10³⁷⁹×",
        "The lead flips again. This is a lower bound on the ratio.",
    )
    return o + choice("paths", "Compare all paths on a grid", options)


def path(points):
    return "M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in points)


def chart(d):
    if d["plot"] != "flight":
        return other(d)
    scores = list(csv.DictReader((lab / "flight/radial.csv").open()))
    x = lambda v: 43 + v * 79
    y = lambda v: 179 - 148 * v
    s = '<svg viewBox="0 0 390 251" role="img" aria-label="Fraction inside a radius, from 100 percent at zero delay to under 1 percent by four delay units. Points nearly coincide with the prediction."><g font-size="13" fill="#32534c">'
    for a in [0, 0.25, 0.5, 0.75, 1]:
        s += f'<path d="M43 {y(a)}H360" stroke="#cadbd1"/><text x="39" text-anchor="end" y="{y(a) + 4}">{int(a * 100)}%</text>'
    for a in range(5):
        s += f'<text x="{x(a)}" y="198" text-anchor="middle">{a}</text>'
    s += '<text x="202" y="218" text-anchor="middle">Extra travel time in scaled units</text>'
    s += f'<path d="{path([(x(i / 40), y(math.erfc(i / 80))) for i in range(161)])}" fill="none" stroke="#006d59" stroke-width="3"/>'
    for a in scores:
        if float(a["alpha"]) == 0.5 and float(a["T"]) == 1048576:
            s += f'<circle cx="{x(float(a["s_in_kappa_units"]))}" cy="{y(float(a["observed"]))}" r="4.5" stroke="#fff" stroke-width="1.5" fill="#b9531d"/>'
    s += '<path d="M65 240h27" stroke="#006d59" stroke-width="3"/><text x="98" y="244">Prediction</text><circle cx="211" cy="240" r="4" fill="#b9531d"/><text x="222" y="244">Simulation</text></g></svg>'
    return s
