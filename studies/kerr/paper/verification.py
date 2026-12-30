"""Typeset the preprint and generate the vector figure from the archived data."""

from decimal import Decimal as D, localcontext
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from pypdf import PdfReader
import reportlab
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parents[1]
TMP = ROOT / "tmp" / "pdfs"
OUT = ROOT / "output" / "pdf" / "Kerr-verification.pdf"


def polynomial(coefficients, x):
    result = D(0)
    for term in reversed(coefficients):
        q = Fraction(term)
        result = result * x + D(q.numerator) / q.denominator
    return result


def eccentricity_figure(directory):
    """Plot the B9 function, time-domain samples and two truncations."""
    row = json.loads((ROOT / "family/leading.json").read_text())["L"][9]
    series = json.loads((ROOT / "publication/forecast.json").read_text())["L9"]
    points = {}
    for line in (ROOT / "publication/tests.log").read_text().splitlines():
        cols = line.split()
        if len(cols) == 7 and cols[2:4] == ["96", "0.32"]:
            points[D(cols[0])] = D(cols[4])
    assert len(points) == 6 and len(series) == 21

    def model(e):
        x = e * e
        return polynomial(row["P"], x) + (1-x).sqrt()**3 * polynomial(row["Q"], x)

    for e, value in points.items():
        assert abs(value/model(e)-1) < D("1e-11")
    for name, filename in (("Sans", "Vera.ttf"), ("Bold", "VeraBd.ttf")):
        pdfmetrics.registerFont(TTFont(name, str(Path(reportlab.__file__).parent / "fonts" / filename)))
    c = Canvas(str(directory / "eccentricity.pdf"), pagesize=(454, 163), invariant=True)
    c.setTitle("Eccentricity dependence of the ninth-power spin coefficient")
    ink, teal, grey = map(HexColor, ["#15212c", "#01686a", "#d6dce0"])

    def text(x, y, label, size=8, font="Sans", align="center"):
        c.setFont(font, size)
        c.setFillColor(ink)
        {"center": c.drawCentredString, "left": c.drawString, "right": c.drawRightString}[align](x, y, label)

    def line(x1, y1, x2, y2, color=ink, width=.55):
        c.setStrokeColor(color)
        c.setLineWidth(width)
        c.line(x1, y1, x2, y2)

    def curve(coords, color, dashed=False):
        c.setStrokeColor(color)
        c.setLineWidth(1.45)
        c.setDash([4, 2] if dashed else [])
        path = c.beginPath()
        path.moveTo(*coords[0])
        for x, y in coords[1:]:
            path.lineTo(x, y)
        c.drawPath(path)
        c.setDash([])

    def sample(x, y):
        c.setFillColor(white)
        c.setStrokeColor(ink)
        c.setLineWidth(.85)
        c.circle(x, y, 2.3, stroke=1, fill=1)

    for i, left in enumerate((41, 268)):
        width, bottom, top = 174, 31, 139
        text(left, 151, ("(a)   Spin coefficient F(e)", "(b)   Fractional difference")[i], 9, "Bold", "left")
        x0 = (0, .6)[i]
        def xcoord(e):
            return left + width * (float(e) - x0) / (1 - x0)
        def ycoord(y):
            fraction = (float(y)+13)/12 if i else (float(y)+10200)/10400
            return bottom + (top-bottom) * fraction
        for y in (range(-13, 0, 3) if i else range(-10000, 1, 2000)):
            yy = ycoord(y)
            line(left, yy, left+width, yy, grey, .42)
            if i:
                text(left-18, yy-3, "10", 8, align="right")
                text(left-18, yy+.9, str(y).replace("-", "−"), 6, align="left")
            else:
                text(left-5, yy-2.8, str(y).replace("-", "−"), align="right")
        line(left, bottom, left, top)
        line(left, bottom, left+width, bottom)
        for j in (range(6, 11) if i else range(0, 11, 2)):
            xx = xcoord(j/10)
            line(xx, bottom, xx, bottom-3)
            text(xx, bottom-12, f"{j/10:.1f}")
        text(left+width/2, 4, "Eccentricity, e", 8.5)
        if i == 0:
            data = [D(j)/1000 for j in range(0, 1000, 3)]
            curve([(xcoord(e), ycoord(model(e))) for e in data], teal)
            for e, value in points.items():
                sample(xcoord(e), ycoord(value))
            line(left+9, 63, left+23, 63, teal, 1.45)
            text(left+28, 60, "Closed form", align="left")
            sample(left+16, 47)
            text(left+28, 44, "Orbit integral", align="left")
        else:
            data = [D(j)/1000 for j in range(600, 1000)]
            for n, color, dashed, key_y in ((10, ink, True, 128), (20, teal, False, 114)):
                def gap(e):
                    return abs(1-polynomial(series[:n+1], e*e)/model(e)).log10()
                curve([(xcoord(e), ycoord(gap(e))) for e in data], color, dashed)
                curve([(left+9, key_y), (left+25, key_y)], color, dashed)
                text(left+30, key_y-2.5, "Through e", align="left")
                text(left+71, key_y+1, str(2*n), 6, align="left")
    c.showPage()
    c.save()


def main():
    TMP.mkdir(parents=True, exist_ok=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # A clean TeX directory keeps old labels and font settings out of a new run.
    with TemporaryDirectory(dir=TMP) as work:
        directory = Path(work)
        with localcontext() as ctx:
            ctx.prec = 55
            eccentricity_figure(directory)
        shutil.copyfile(ROOT / "paper/verification.tex", directory / "verification.tex")
        subprocess.run(["tectonic", "verification.tex"], cwd=directory, check=True)
        pdf = directory / "verification.pdf"
        doc = PdfReader(pdf)
        if not doc.metadata.author or not doc.outline:
            raise ValueError("Missing author metadata or bookmarks")
        shutil.copyfile(pdf, OUT)
    print(f"Built {OUT.name} ({len(doc.pages)} pages)")


if __name__ == "__main__":
    main()
