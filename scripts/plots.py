import csv
import html
from pathlib import Path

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
