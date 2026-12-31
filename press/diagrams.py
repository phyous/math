import csv
from pathlib import Path

from reportlab.lib.colors import HexColor as C
from reportlab.pdfgen.canvas import Canvas

root = Path(__file__).resolve().parent.parent
tmp = root / "tmp/pdfs"
ink = "#18352F"
green = "#006750"
rust = "#AA4517"
light = "#C5D3CE"
muted = "#526964"
cream = "#EEF4F1"


def text(c, x, y, t, size=9, col=ink, align=0, bold=False):
    c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    c.setFillColor(C(col))
    (c.drawString, c.drawCentredString, c.drawRightString)[align](x, y, t)


def line(c, x, y, x1, y1, col=light, w=0.55):
    c.setStrokeColor(C(col))
    c.setLineWidth(w)
    c.line(x, y, x1, y1)


def data(name):
    return list(csv.DictReader(open(root / "studies" / name)))


def figure(k, h):
    c = Canvas(str(tmp / (k + "-fig.pdf")), pagesize=(450, h), invariant=1)
    c.setTitle("Comparing two rules for lattice paths")
    c.setAuthor("OpenAI Codex")
    return c


def ball(c, x, y, r, col):
    c.setFillColor(C(col))
    c.circle(x, y, r, fill=1, stroke=0)
