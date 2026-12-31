import itertools


def cadence_chart(choice, data):
    options = []
    for r in data("cadence", "summary"):
        if r["min_events"] != "3" and r["max_period"] != "20":
            continue
        years = "1 year" if r["days"] == "365" else "3 years"
        k = r["min_events"]
        n = int(r["planets"])
        label = f"{years} · {k} {'transit' if k == '1' else 'transits'} · 1–{r['max_period']} d"
        vals = [float(r[tag]) * 100 for tag in ["even", "shift", "close", "random"]]
        maximum = max(vals)

        def pct(v):
            return f"{v:.2f}%" if v >= 0.1 else (f"{v:.3f}%" if v >= 0.001 else "<0.001%")

        h = f'<div class="minor" style="margin-top:14px">{n:,} planets · orbital periods up to {r["max_period"]} days</div>'
        colors = ["#aa460d", "#006d59", "#597269", "#315e78"]
        names = [
            "Every 8 hours",
            "Gaps of 4, 8, 12 hours",
            "Gaps of 1, 11, 12 hours",
            "Random within each block",
        ]
        title = ". ".join(names[i] + " " + pct(v) for i, v in enumerate(vals))
        h += f'<svg viewBox="0 0 330 246" role="img" aria-label="{title}"><g font-size="14.2" fill="#2a4b44">'
        for j, (v, col, tag) in enumerate(zip(vals, colors, names)):
            y = 24 + j * 60
            h += f'<text x="8" y="{y}">{tag}</text><text x="322" y="{y}" font-weight="650" font-size="16.5" text-anchor="end" fill="{col}">{pct(v)}</text><path d="M8 {y + 19}H322" stroke="#d6e4dc" stroke-width="10"/><path d="M8 {y + 19}h{314 * v / maximum:.4f}" stroke="{col}" stroke-width="10"/>'
        options.append((label, h + "</g></svg>"))
    return choice("cadence", "Try another survey", options) + test_boxes(data)


def test_boxes(data):
    import json

    rows = data("cadence", "reversal")
    start = float(data("cadence", "certified")[2]["nominal"])
    vals = [start] + [float(r["remaining_mean_pp"]) for r in rows]
    assert (
        len(vals) == 34
        and all(l > r for l, r in itertools.pairwise(vals))
        and vals[32] > 0 > vals[33]
    )
    return (
        """<div class="boxtrial" style="margin:6px 0 11px;border-top:1px solid #b5c9be;padding-top:15px">
    <p style="font-weight:600;margin:0;color:#153a32;font-size:1rem">Can the ranking flip?</p>
    <p style="margin:4px 0 13px;font-size:.86rem">For the one-year, 3,477-planet test, move the most influential inputs within NASA’s reported error ranges. Each change favors even spacing as much as possible.</p>
    <div class="celltool"><label for="cd-count">Planets adjusted <output id="cd-n" for="cd-count">0 of 33</output></label>
    <input id="cd-count" type="range" min="0" max="33" step="1" value="0"/>
    <div id="cd-win" aria-live="polite" style="margin:4px 0 6px;font-variant-numeric:tabular-nums;font-weight:640;line-height:1.4;color:#00604b">Uneven wins by 0.11277 percentage points</div></div>
    <script>(()=>{const diffs="""
        + json.dumps(vals)
        + """,s=document.getElementById('cd-count'),w=document.getElementById('cd-win'),o=document.getElementById('cd-n');
    s.oninput=()=>{const a=diffs[s.value];o.textContent=s.value+' of 33';s.setAttribute('aria-valuetext',o.textContent+' planets adjusted');
    w.textContent=(a>0?'Uneven':'Even')+' wins by '+Math.abs(a).toFixed(5)+' percentage points';w.style.color=a>0?'#00604b':'#9a3b0d'};
    s.oninput()})()</script></div>"""
    )
