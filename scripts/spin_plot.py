def spin_chart(choice, data):
    rates = data("spin", "motion")
    rows = {int(r["p"]): r for r in data("spin", "center") if r["parallel"] == "0"}
    assert len(rows) == 9588
    tabs = []
    for p in [1009, 11, 17, 5351, 36269, 99991]:
        r = rows[p]
        offset = int(r["first"])
        answer = (
            f"Arrives at term {p + offset:,}"
            if offset >= 0
            else f"Absent through term {2 * p - 1:,}"
        )
        s = f'<svg viewBox="0 0 330 126" role="img" aria-label="Prime {p:,}. {answer}."><g fill="#2a4b44" font-size="14" text-anchor="middle">'
        s += '<path d="M30 38H300" stroke="#9ab6a8" stroke-width="2"/>'
        for j in range(5):
            x = 30 + 67.5 * j
            hit = offset == j
            c = "#aa460d" if hit else "#31594e"
            s += f'<circle cx="{x}" cy="38" r="{9 if hit else 5}" stroke="{c}" stroke-width="2.2" fill="{"#ae4a13" if hit else "#ecf3ef"}"/><text x="{x}" y="72" fill="{c}" font-weight="{650 if hit else 440}">{p + j:,}</text>'
            if hit:
                s += f'<path d="M{x - 5} 9h10l-5 9z" fill="#aa460d"/>'
        s += f'<text x="165" y="110" font-weight="630" fill="#005549" font-size="19">{answer}</text></g></svg>'
        tabs.append((f"Prime {p:,}", s))
    out = choice("spin", "Pick a prime", tabs)
    out += '<div class="minor" style="margin-top:8px;border-top:1px solid #b4cec0;padding-top:13px">Chance of measuring spin up</div><svg viewBox="0 0 330 187" role="img" aria-label="At time eight the probability is 12.7 percent with perpendicular pulses and 6.6 percent with parallel pulses."><g font-size="13.5" fill="#294c45">'
    for n in [0, 25, 50]:
        y = 129 - 2.25 * n
        out += f'<text x="36" y="{y + 4}" text-anchor="end">{n}%</text><path stroke="#c3d6ca" d="M42 {y}H319"/>'
    for u in [0, 2, 4, 6, 8]:
        out += f'<text text-anchor="middle" x="{42 + u * 34.5}" y="145">{u}</text>'
    for i, (k, legend, c, x) in enumerate(
        [("crossed", "90° apart", "#006d59", 25), ("parallel", "Parallel", "#ae4a13", 179)]
    ):
        line = "M" + "L".join(
            f"{42 + 34.5 * float(r['time']):.2f} {129 - 225 * float(r[k]):.2f}" for r in rates
        )
        out += f'<path d="{line}M{x} 171h27" stroke="{c}" fill="none" stroke-width="2.6" stroke-dasharray="{"5 3" if i else "none"}"/><text x="{x + 34}" y="176">{legend}</text>'
    return out + "</g></svg>"
