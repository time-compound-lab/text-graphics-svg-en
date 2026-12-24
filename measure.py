"""Measures the sample words: text box, letter heights, stem and hole sizes, longest contour. The numbers in the text come from here.

Usage: python measure.py
"""
import math, re
from pathlib import Path
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.basePen import BasePen
import figures as F

class Flat(BasePen):
    def __init__(s, gs): super().__init__(gs); s.c = []
    def _moveTo(s, p): s.c.append([p])
    def _lineTo(s, p):   # points along straight edges too, so that distances to an edge come out right
        a = s.c[-1][-1]
        s.c[-1] += [(a[0] + (p[0] - a[0]) * k / 24, a[1] + (p[1] - a[1]) * k / 24) for k in range(1, 25)]
    def _curveToOne(s, a, b, c):
        p = s.c[-1][-1]
        for k in range(1, 25):
            t = k / 24; u = 1 - t
            s.c[-1].append(tuple(u**3*p[i] + 3*u*u*t*a[i] + 3*u*t*t*b[i] + t**3*c[i] for i in (0, 1)))
    def _closePath(s): s._lineTo(s.c[-1][0])

def contours(font, ch):
    t = F.ttf(font); gs = t.getGlyphSet(); p = Flat(gs); gs[t.getBestCmap()[ord(ch)]].draw(p); e = t["head"].unitsPerEm
    return [[(x / e, y / e) for x, y in c] for c in p.c]

length = lambda c: sum(math.dist(a, b) for a, b in zip(c, c[1:]))
area = lambda c: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(c, c[1:])) / 2

def holes(font, ch):
    """Widest circle that fits in each hole (counter), as a diameter, with the font size as 1."""
    cs = contours(font, ch); main = max(cs, key=lambda c: abs(area(c))); out = []
    for c in cs:
        if area(c) * area(main) < 0:
            xs, ys = [p[0] for p in c], [p[1] for p in c]; best = 0
            for i in range(1, 40):
                for j in range(1, 40):
                    q = (min(xs) + (max(xs) - min(xs)) * i / 40, min(ys) + (max(ys) - min(ys)) * j / 40)
                    inside = sum((a[1] > q[1]) != (b[1] > q[1]) and q[0] < (b[0]-a[0])*(q[1]-a[1])/(b[1]-a[1])+a[0] for a, b in zip(c, c[1:])) % 2
                    if inside: best = max(best, min(math.dist(q, p) for p in c))
            out.append(round(2 * best, 3))
    return out

if __name__ == "__main__":
    for src in F.CODE_FIGURES:
        s = (F.HERE / src).read_text()
        size = float(re.search(r'font-size="([\d.]+)"', s)[1]); word = re.findall(r">([A-Z][A-Za-z ]+)</text", s) or re.findall(r">([A-Z ]+)</textPath", s)
        word = word[0]; font = F.font_of(word); up, dn = F.line_box(font); cap = F.cap_height(font)
        bs = {c: F.bounds(font, c) for c in word if c != " "}
        top, bot = max(b[3] for b in bs.values()), min(b[1] for b in bs.values())
        H = up + dn
        print(f"{src}: {word} / {font[0]} size {size:g} width {F.width(word, size):.0f} | box up {up:.3f} down {dn:.3f} height {H:.3f} (em)"
              f" | cap {cap:.3f}, letters top {top:.3f} bottom {bot:.3f} | in box: top {(up-top)/H:.2f} cap {(up-cap)/H:.2f} base {up/H:.2f} bottom {(up-bot)/H:.2f}"
              f" | holes(px) " + ", ".join(f"{c}{[round(h*size,1) for h in holes(font, c)]}" for c in dict.fromkeys(word) if c != ' ' and holes(font, c))
              + f" | strokes {re.findall(r'stroke-width=.([0-9.]+)', s)} | longest contour {max(length(c) for ch in word if ch!=' ' for c in contours(font, ch))*size:.0f}")
    print("B hole at 140:", [round(h * 140, 1) for h in holes(F.font_of("B"), "B")], F.font_of("B"))
