"""Build the review PDF from the TeX body with ReportLab page furniture."""

from io import BytesIO
from pathlib import Path
from subprocess import run
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter

root = Path(__file__).resolve().parent.parent
tmp = root / "tmp" / "pdfs"
out = root / "output" / "pdf"
tmp.mkdir(parents=True, exist_ok=True)
out.mkdir(parents=True, exist_ok=True)
run(["tectonic", "--outdir", str(tmp), str(root / "paper" / "review.tex")], check=True)
body = PdfReader(tmp / "review.pdf")
pages = [
    "Identity",
    "Projection",
    "Radial kernel",
    "Source",
    "Orbit average",
    "Verification",
    "Fixed spin",
    "Precession",
    "Transition tests",
]
assert len(body.pages) == len(pages)
writer = PdfWriter()
writer.add_metadata(
    {
        "/Title": "Leading spin terms in eccentric equatorial Kerr fluxes",
        "/Subject": "B9 research note. Draft for independent review.",
    }
)
for i, (page, name) in enumerate(zip(body.pages, pages), 1):
    block = BytesIO()
    c = Canvas(block, pagesize=(612, 792))
    navy = HexColor("#142E44")
    teal = HexColor("#00726F")
    c.setFillColor(teal)
    c.rect(71.3, 744, 10, 10, fill=1, stroke=0)
    c.setFont("Helvetica-Bold", 9)
    c.drawString(89, 745, "KERR    /    B9     +     " + name.upper())
    c.setFillColor(navy)
    c.setFont("Helvetica", 9)
    c.drawRightString(540.7, 745, "RESEARCH NOTE      29 DEC 2026")
    c.setStrokeColor(HexColor("#99B5BD"))
    c.setLineWidth(0.5)
    for y in (734, 54):
        c.line(71.3, y, 540.7, y)
    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(teal)
    c.drawString(71.3, 37, "DRAFT FOR INDEPENDENT REVIEW")
    c.setFont("Helvetica", 9)
    c.setFillColor(navy)
    c.drawRightString(540.7, 37, str(i) + "   /   " + str(len(pages)))
    c.showPage()
    c.save()
    writer.add_page(page).merge_page(PdfReader(block).pages[0])
    writer.add_outline_item(title=name, page_number=i - 1)
writer.write(out / "Kerr-review.pdf")
