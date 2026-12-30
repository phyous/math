from diagrams import ball, data, figure, green, ink, light, line, muted, rust, text


def signplot():
    c = figure("signs", 160)
    c.setTitle("Survival residuals against the first zeta pair")
    for i, (s, head, lo, hi) in enumerate(
        [("difference", "Four sizes combined", -0.25, 0.25), ("raw", "One size", -0.10, 0.50)]
    ):
        start = 32 + 226 * i
        points = [r for r in data("billiards/signs.csv") if r["series"] == s]
        text(c, start - 23, 148, chr(65 + i) + "   " + head, 9.5, ink, 0, True)
        x = lambda k, start=start: start + 184 * k / 21
        y = lambda t, lo=lo, hi=hi: 32 + 100 * (t - lo) / (hi - lo)
        for v in [0.2, 0.1, 0, -0.1, -0.2] if not i else [0.4, 0.2, 0]:
            line(
                c,
                start - 4,
                y(v),
                start + 188,
                y(v),
                muted if not v else light,
                0.7 if not v else 0.5,
            )
            text(c, start - 7, y(v) - 2.8, "0" if not v else f"{v:.1f}", 7.9, muted, 2)
        for j, r in enumerate(points):
            m = (float(r["low"]) + float(r["high"])) / 2
            line(c, x(j), y(0), x(j), y(m), green, 3.25)
            yy = y(float(r["pair"]))
            ball(c, x(j), yy, 2.65, "#FFFFFF")
            ball(c, x(j), yy, 1.85, rust)
        for j in [0, 6, 13, 21]:
            text(c, x(j), 20, points[j]["index"], 8, muted, 1)
        text(c, start + 92, 7, "Phase index", 8, ink, 1)
    c.save()


def signtex():
    return r"""\begin{figure}[!ht]
\centering
\includegraphics[width=.97\linewidth]{signs-fig.pdf}
\caption{Green bars give finite-time statistics at the midpoints of certified intervals. Orange dots give the contribution of the first conjugate pair of zeta zeros. Panel A uses (15) and panel B uses $N^{3/2}q_N$. The phase indices select different sizes for each panel. All intervals stay on one side of zero.}
\end{figure}
"""
