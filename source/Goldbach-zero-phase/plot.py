"""Vector plots from the CSV output. No numerical packages needed."""
import csv
from math import sqrt
from pathlib import Path
from statistics import mean
import reportlab
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = Path(__file__).resolve().parent
out = ROOT/"tmp"/"pdfs"
out.mkdir(parents=True, exist_ok=True)
for name in ("Vera", "VeraBd"):
    pdfmetrics.registerFont(TTFont(name, str(Path(reportlab.__file__).parent/"fonts"/(name+".ttf"))))


def read(name):
    with (ROOT/name).open(encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def text(x, y, s, size=9, color="#28485C", bold=False, pos="center"):
    c.setFillColor(HexColor(color))
    c.setFont("VeraBd" if bold else "Vera", size)
    {"center": c.drawCentredString, "left": c.drawString, "right": c.drawRightString}[pos](x, y, s)


def line(x1, y1, x2, y2, color, lw=.5):
    c.setLineWidth(lw)
    c.setStrokeColor(HexColor(color))
    c.line(x1, y1, x2, y2)


def mark(x, y, color, style, size=2.2):
    c.setFillColor(HexColor(color))
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(1.1)
    if style == "dot":
        c.circle(x, y, size, fill=1, stroke=0)
    elif style == "ring":
        c.circle(x, y, size+1.1, fill=0, stroke=1)
    else:
        c.rect(x-size, y-size, 2*size, 2*size, fill=1, stroke=0)


def axes(left, right, bottom, top, xmax, ymax, xt, yt, xlabel, xmin=0, ymin=0):
    x = lambda u: left+(u-xmin)*(right-left)/(xmax-xmin)
    y = lambda v: bottom+(v-ymin)*(top-bottom)/(ymax-ymin)
    for i in xt:
        text(x(i), bottom-13, str(i), size=8)
    for j in yt:
        line(left, y(j), right, y(j), "#CCDCE1" if j else "#83A2B2", .45 if j else .65)
        text(left-6, y(j)-2.6, f"{j:g}", size=8, pos="right")
    text((left+right)/2, 2, xlabel, size=8.4)
    return x, y


navy, teal, rust = "#12334A", "#00776A", "#BD532F"
allrows, bands = read("phase.csv"), read("transfer.csv")
if [r["N"] for r in allrows] != list(range(300, 463)):
    raise ValueError("Reproduce the reference range first.")
c = Canvas(str(out/"targets.pdf"), pagesize=(500, 163), invariant=1, initialFontName="Vera")
text(5, 149, "INDIVIDUAL TARGETS", 9.1, navy, True, "left")
mark(268, 152, teal, "dot")
text(278, 149, "R(N) / N", 8.9, teal, True, "left")
mark(360, 152, rust, "ring")
text(370, 149, "1 + Z(N) / N", 8.9, rust, True, "left")
x, y = axes(22, 488, 33, 137, 432, 4.1, range(396,433,4), range(5), "N", 396, -.14)
for r in allrows:
    if 396 <= r["N"] <= 432:
        mark(x(r["N"]), y(r["R_over_N"]), teal, "dot", 2)
        mark(x(r["N"]), y(r["one_plus_Z_over_N"]), rust, "ring", 2.4)
c.showPage()
c.save()
c = Canvas(str(out/"profile.pdf"), pagesize=(500, 176), invariant=1, initialFontName="Vera")
data = []
for value in sorted({r["c"] for r in bands}):
    rows = [r for r in bands if r["c"] == value]
    if len(rows) != 163:
        raise ValueError("Expected 163 targets")
    data.append((value, rows[0]["profile"], mean(r["spectral"] for r in rows),
                 sqrt(mean(r["transfer_error"]**2 for r in rows))))
text(4, 163, "PARITY WINDOW", 9.6, navy, True, "left")
text(122, 163, "limit", 8.6, rust, True, "left")
line(106, 166, 117, 166, rust, 1.2)
mark(173, 166, teal, "dot", 2.1)
text(181, 163, "mean, 163 targets", 8.6, teal, True, "left")
text(319, 163, "RMS DIFFERENCE", 9.6, navy, True, "left")
x, y = axes(28, 286, 30, 148, 12, 1.4, range(0, 13, 2), [0, .35, .7, 1.05, 1.4], "c")
u, v = axes(351, 490, 30, 148, 12, .020, range(0, 13, 3), [0, .005, .01, .015, .020], "c")
for a, b in zip(data, data[1:]):
    line(x(a[0]), y(a[1]), x(b[0]), y(b[1]), rust, 1.3)
    line(u(a[0]), v(a[3]), u(b[0]), v(b[3]), navy, .8)
for z, limit, obs, err in data:
    mark(x(z), y(obs), teal, "dot", 2.5)
    mark(u(z), v(err), navy, "square", 1.7)
c.showPage()
c.save()
