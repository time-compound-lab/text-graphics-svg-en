"""Draws every figure in "Text Effects with AI and SVG" as SVG, into images/.

Usage: python figures.py
Sample words use the web fonts in FONT_WORDS (python get_fonts.py downloads them). Labels use Noto Sans and Noto Sans Mono.
Install the fonts on your computer: the SVG figures are drawn with installed fonts. The font files are found with
fontconfig's fc-match. If your computer has no fc-match (Windows, for example), also keep the files next to this script.
"""
from __future__ import annotations

import math
import re
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "images" if HERE.name == "code" else HERE / "images"

INK, GRAY, LIGHT, PALE = "#1a1a1a", "#6b6b6b", "#bdbdbd", "#ececec"
SANS, SERIF, MONO = "Noto Sans", "Noto Serif", "Noto Sans Mono"
NAVY, RED, YELLOW, CREAM, WHITE = "#1d3557", "#e63946", "#ffd23f", "#fff6e0", "#ffffff"
GREEN, ORANGE, DARK_NAVY = "#2a9d8f", "#ff9f1c", "#0b1a2e"
NIGHT, CYAN, TUBE, PINK = "#14213d", "#7df9ff", "#e8feff", "#ff6ec7"
CYAN_INK, PINK_INK = "#3ddcf2", "#f53d7d"      # 50+ apart in lightness, so both plates show in grayscale
OSHI_BACK, OSHI_FRONT = "#5a3300", "#c27600"   # back and front of the extruded side
PALE_YELLOW, GOLD_DARK = "#ffecb0", "#c88a00"

# ------------------------------------------------------------------ fonts

# The font is part of the mood, so each sample word gets a font that suits it. All are SIL OFL 1.1, from Google Fonts.
# The same word always uses the same font. Where a figure says "only X changes," its words share one font.
FONT_WORDS = {
    ("Lilita One", 400): ["Fun", "More Fun", "JUICY", "SURF", "SO EXCITING", "Loud", "NEW!", "ha"],
    ("Titan One", 400): ["Pop", "Lively", "PARTY", "Kids", "Big", "LOL"],
    ("Cherry Bomb One", 400): ["Float", "Cute"],
    ("Anton", 400): ["Heavy", "Solid", "Sharp", "Tall", "ALERT"],
    ("Bangers", 400): ["Fast", "FULL SPEED", "BAM!", "Hey!", "WOW"],
    ("Alfa Slab One", 400): ["Old", "SALE"],
    ("Shrikhand", 400): ["Retro"],
    ("Yeseva One", 400): ["Chic", "Breeze", "Award"],
    ("Abril Fatface", 400): ["Move", "Luxe", "Epic"],
    ("Limelight", 400): ["Fine"],
    ("Righteous", 400): ["Mod", "FAR AWAY"],
    ("Fugaz One", 400): ["Race"],
    ("Paytone One", 400): ["Deep", "Eerie"],
    ("Sniglet", 800): ["NOTICE"],
    ("Varela Round", 400): ["Night", "Alone"],
    ("Pacifico", 400): ["Sweet"],
    ("Lobster", 400): ["Tea"],
    ("Patrick Hand", 400): ["spiral"],
}
WORD_FONT = {w: f for f, ws in FONT_WORDS.items() for w in ws}
STYLE = {400: "Regular", 700: "Bold", 800: "ExtraBold", 900: "Black"}


def font_of(word: str) -> tuple[str, int]:
    return WORD_FONT.get(word, (SANS, 900))


def font_file(family: str, weight: int = 400) -> str:
    """Path of a font file. A file next to this script wins."""
    name = f"{family.replace(' ', '')}-{STYLE[weight]}.ttf"
    if (HERE / name).exists():
        return str(HERE / name)
    try:
        path, found = subprocess.run(["fc-match", "-f", "%{file}|%{family}", f"{family}:style={STYLE[weight]}"],
                                     capture_output=True, text=True, check=True).stdout.split("|", 1)
    except (OSError, subprocess.CalledProcessError, ValueError):
        sys.exit(f"fc-match is not available. Put {name} in {HERE}.")
    if family not in found.split(","):   # fc-match quietly returns another font when the one you asked for is missing
        sys.exit(f"Font not found: {family}. Install it, or put {name} in {HERE}.")
    return path


_cache: dict = {}


def ttf(font: tuple[str, int]) -> TTFont:
    if font not in _cache:
        _cache[font] = TTFont(font_file(*font))
    return _cache[font]


def bounds(font: tuple[str, int], ch: str):
    """Edges of one glyph, with the font size as 1 (y goes up)."""
    t = ttf(font)
    gs = t.getGlyphSet()
    pen = BoundsPen(gs)
    gs[t.getBestCmap()[ord(ch)]].draw(pen)
    return [v / t["head"].unitsPerEm for v in pen.bounds]


def width(word: str, size: float = 1, font=None, spacing: float = 0) -> float:
    t = ttf(font or font_of(word))
    cmap, hmtx = t.getBestCmap(), t["hmtx"]
    return sum(hmtx[cmap[ord(c)]][0] for c in word) / t["head"].unitsPerEm * size + spacing * (len(word) - 1)


def cap_height(font: tuple[str, int]) -> float:
    return bounds(font, "H")[3]


def line_box(font: tuple[str, int]) -> tuple[float, float]:
    """How far the browser's text box reaches above and below the baseline, with the font size as 1."""
    t = ttf(font)
    e = t["head"].unitsPerEm
    return t["hhea"].ascent / e, -t["hhea"].descent / e


# ------------------------------------------------------------------ drawing helpers

def svg(w, h, body: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>\n{body}\n</svg>\n')


def text(x, y, s, size=18, family=SANS, fill=INK, anchor="middle", weight=400, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def save(name: str, content: str) -> None:
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


def mix(c1, c2, t):
    a, b = ([int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (c1, c2))
    return "#" + "".join(f"{round(p + (q - p) * t):02x}" for p, q in zip(a, b))


def gray(c: str) -> int:
    """Lightness in grayscale, 0 to 255 (the weights black-and-white TV used: 0.299, 0.587, 0.114)."""
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return round(0.299 * r + 0.587 * g + 0.114 * b)


class Stack:
    """A stack of layers. The word is written once in <defs>, and each layer reuses it with <use>.
    Add layers from the bottom up. dx and dy are the shift; filter is the id of a blur."""

    _n = 0

    def __init__(self, word, x, y, size, anchor="middle", font=None):
        family, weight = self.font = font or font_of(word)
        Stack._n += 1
        self.id, self.size, self.word = f"w{Stack._n}", size, word
        self.defs = (f'<text data-art="1" id="{self.id}" x="{x:.1f}" y="{y:.1f}" font-size="{size}" '
                     f'font-family="{family}" font-weight="{weight}" text-anchor="{anchor}">{escape(word)}</text>')
        self.layers: list[str] = []

    def add(self, fill="none", stroke=None, sw=0, dx=0, dy=0, filter=None, join="round", blend=None, extra=""):
        a = [f'href="#{self.id}"', f'fill="{fill}"']
        if stroke:
            a += [f'stroke="{stroke}"', f'stroke-width="{sw:g}"', f'stroke-linejoin="{join}"']
        if dx or dy:
            a.append(f'x="{dx:g}" y="{dy:g}"')
        if filter:
            a.append(f'filter="url(#{filter})"')
        if blend:
            a.append(f'style="mix-blend-mode:{blend}"')
        if extra:
            a.append(extra)
        self.layers.append(f'<use {" ".join(a)}/>')
        return self

    def band(self, color, sw, **kw):
        """Fill and stroke in one color: the word, fattened."""
        return self.add(fill=color, stroke=color, sw=sw, **kw)

    def extrude(self, depth, colors, sw=2, step=1):
        """Shifted copies, back to front. colors(t): t = 1 at the back, near 0 at the front."""
        n = round(depth / step)
        for k in range(n, 0, -1):
            self.band(colors(k / n), sw, dx=step * k, dy=step * k)
        return self

    def body(self):
        return '<g data-art="1">' + "".join(self.layers) + "</g>"


class Fig:
    """One figure: collects defs and body, then saves."""

    def __init__(self, w, h, bg=CREAM):
        self.w, self.h, self.defs, self.parts = w, h, [], [f'<rect width="{w}" height="{h}" fill="{bg}"/>']

    def put(self, st: Stack, wrap=None):
        self.defs.append(st.defs)
        self.parts.append(wrap.format(st.body()) if wrap else st.body())

    def add(self, s):
        self.parts.append(s)

    def label(self, x, s, y=None, fill=INK, **kw):
        self.parts.append(text(x, y if y is not None else self.h - 16, s, fill=fill, **kw))

    def save(self, name):
        save(name, svg(self.w, self.h, f'<defs>{"".join(self.defs)}</defs>' + "".join(self.parts)))


X3 = (96, 280, 464)   # centers of three pictures side by side


def lin(gid, stops, x2=0, y2=1, x1=0, y1=0):
    st = "".join(f'<stop offset="{o:g}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{gid}" x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}">{st}</linearGradient>'


def blur(fid, sd):
    return f'<filter id="{fid}" x="-30%" y="-50%" width="160%" height="200%"><feGaussianBlur stdDeviation="{sd:g}"/></filter>'


def stripe(pid, tile, band, a=YELLOW, b=RED, angle=45):
    return (f'<pattern id="{pid}" width="{tile:g}" height="{tile:g}" patternUnits="userSpaceOnUse" '
            f'patternTransform="rotate({angle})"><rect width="{tile:g}" height="{tile:g}" fill="{a}"/>'
            f'<rect width="{band:g}" height="{tile:g}" fill="{b}"/></pattern>')


def dots(pid, tile=14, r=4, a=YELLOW, b=RED):
    ground = f'<rect width="{tile}" height="{tile}" fill="{a}"/>' if a else ""
    return (f'<pattern id="{pid}" width="{tile}" height="{tile}" patternUnits="userSpaceOnUse">{ground}'
            f'<circle cx="{tile / 4:g}" cy="{tile / 4:g}" r="{r}" fill="{b}"/>'
            f'<circle cx="{tile * 3 / 4:g}" cy="{tile * 3 / 4:g}" r="{r}" fill="{b}"/></pattern>')


def checks(pid, tile=16, a=WHITE, b=RED):
    h = tile / 2
    return (f'<pattern id="{pid}" width="{tile}" height="{tile}" patternUnits="userSpaceOnUse">'
            f'<rect width="{tile}" height="{tile}" fill="{a}"/><rect width="{h:g}" height="{h:g}" fill="{b}"/>'
            f'<rect x="{h:g}" y="{h:g}" width="{h:g}" height="{h:g}" fill="{b}"/></pattern>')


STOPS = (0.2, 0.8)
FILL = lin("g_fill", [(STOPS[0], YELLOW), (STOPS[1], RED)])
G = "url(#g_fill)"
GRAY_FILTER = ('<filter id="f_gray" x="-15%" y="-30%" width="130%" height="160%" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="'
               + "0.299 0.587 0.114 0 0  " * 3 + '0 0 0 1 0"/></filter>')


def code_figure(src_name, out_name, bg=CREAM):
    """Draw a listing from the book (a file next to this script) as it is.
    Only the web-font line is dropped, because the figure uses the installed copy of the same font."""
    src = (HERE / src_name).read_text(encoding="utf-8")
    src = re.sub(r"  <style>\n  @import .*?</style>\n", "", src, flags=re.S)
    w, h = map(int, re.search(r'width="(\d+)" height="(\d+)"', src).groups())
    inner = re.sub(r"<!--.*?-->", "", src[src.index(">", src.index("<svg")) + 1: src.rindex("</svg>")], flags=re.S)
    i = inner.index("<use", inner.index("</defs>"))
    inner = inner.replace("<pattern ", '<pattern data-art="1" ')
    i = inner.index("<use", inner.index("</defs>"))
    save(out_name, svg(w, h, f'<rect width="{w}" height="{h}" fill="{bg}"/>{inner[:i]}<g data-art="1">{inner[i:].rstrip()}</g>'))


# ------------------------------------------------------------------ Introduction, Chapters 1 and 2

HERO = dict(depth=14, outer=30, inner=16)


def hero(st: Stack, depth, outer, inner):
    st.extrude(depth, lambda t: DARK_NAVY, sw=outer)
    return st.band(NAVY, outer).band(WHITE, inner).add(fill=G)


def fig0_1():
    f = Fig(560, 230)
    f.defs.append(FILL)
    f.put(hero(Stack("Fun", 273, 160, 150), **HERO))
    f.save("fig0-1_fun.svg")


SUMMERS = ["Lively", "Night, special", "Nostalgic", "Cool, elegant"]


def html_art(name, prefix):
    """The <svg> inside an HTML file the AI sent back, unchanged except that ids and classes get a prefix,
    so that several pictures can share one figure. Returns (viewBox, background, css, inner)."""
    # Two of the pages finish the drawing with a script. For those, NAME_drawn.html holds what the browser ended up with
    path = HERE / "ai" / f"{name}_drawn.html"
    src = (path if path.exists() else HERE / "ai" / f"{name}.html").read_text(encoding="utf-8")
    src = re.sub(r"<!--.*?-->", "", src, flags=re.S)
    css = re.sub(r"/\*.*?\*/", "", "".join(re.findall(r"<style>(.*?)</style>", src, re.S)), flags=re.S)
    css = re.sub(r"@import[^;]*;", "", css)
    tag, inner = re.search(r"(<svg[^>]*>)(.*?)</svg>", src, re.S).groups()
    box = re.search(r'viewBox="([^"]+)"', tag)[1]
    for i in sorted(set(re.findall(r'\bid="([^"]+)"', inner)), key=len, reverse=True):
        inner = re.sub(rf'(id="|"#|url\(#){re.escape(i)}(?=["\)])', rf"\g<1>{prefix}{i}", inner)
        css = re.sub(rf"#{re.escape(i)}\b(?=[^{{}};]*\{{)", f"#{prefix}{i}", css)
    for q in ("'", '"'):
        inner = inner.replace(f"url({q}#", f"url({q}#{prefix}") if f"url({q}#" in inner else inner
    cls = set(sum((c.split() for c in re.findall(r'class="([^"]+)"', inner + tag)), []))
    inner = re.sub(r'class="([^"]+)"', lambda m: 'class="' + " ".join(prefix + c for c in m[1].split()) + '"', inner)
    keep = []
    for sel, decl in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        names = set(re.findall(r"[.#]([\w-]+)", sel))
        if any(n in cls or n.startswith(prefix) for n in names) or re.search(r"\b(use|text)\b", sel):
            last = sel.strip().split()[-1]
            for c in cls:
                last = re.sub(rf"\.{re.escape(c)}\b", f".{prefix}{c}", last)
            keep.append(f"#{prefix}g {last} {{{decl}}}" if not last.startswith(("#", ".")) else f"{last} {{{decl}}}")
    m = re.search(r"background(?:-color)?:\s*(#[0-9a-fA-F]{3,6})", css)
    return box, (m[1] if m else CREAM), "".join(keep), inner


def fig0_2():
    """Four "Summer" headlines, as the AI sent them back (code/ai/summer_N.html)."""
    f = Fig(560, 324, WHITE)
    for i, label in enumerate(SUMMERS, 1):
        box, ground, css, inner = html_art(f"summer_{i}", f"s{i}")
        x, y = 4 + (i - 1) % 2 * 280, 4 + (i - 1) // 2 * 162
        f.add(f'<style>{css}</style><svg x="{x}" y="{y}" width="272" height="126.3" viewBox="{box}">'
              f'<rect data-art="1" width="560" height="260" fill="{ground}"/><g id="s{i}g" data-art="1">{inner}</g></svg>')
        f.label(x + 136, label, y + 148)
    f.save("fig0-2_summer.svg")


PART = dict(depth=5, outer=12, inner=6)   # Figure 1-1: Figure 0-1's layers, made smaller


def fig1_1():
    f = Fig(560, 310)
    f.defs.append(FILL)
    size, bw = 58, 122
    for i, name in enumerate(["Extrusion", "Outer line", "Inner line", "Fill"]):
        x = 16 + i * (bw + 12)
        st = Stack("Fun", x + bw / 2 - 2, 100, size)
        if i == 0:
            st.extrude(PART["depth"], lambda t: DARK_NAVY, sw=PART["outer"])
        elif i == 1:
            st.band(NAVY, PART["outer"])
        elif i == 2:
            st.band(WHITE, PART["inner"])
        else:
            st.add(fill=G)
        f.add(f'<rect x="{x}" y="20" width="{bw}" height="120" rx="6" fill="{LIGHT if i == 2 else WHITE}" stroke="{LIGHT}"/>')
        f.put(st)
        f.label(x + bw / 2, f"{i + 1} {name}", 168)
    f.label(280, "Stack them, starting with 1 ↓", 206, fill=GRAY)
    f.put(hero(Stack("Fun", 277, 278, 72), depth=7, outer=15, inner=8))
    f.save("fig1-1_layers.svg")


def fig1_2():
    f = Fig(560, 210)
    for i, label in enumerate(["Stroke on top: letters thin out", "Stroke underneath: outlined"]):
        st = Stack("Pop", 140 + i * 280, 132, 104)
        if i == 0:
            st.add(fill=RED).add(stroke=NAVY, sw=10)
        else:
            st.band(NAVY, 10).add(fill=RED)
        f.put(st)
        f.label(140 + i * 280, label)
    f.save("fig1-2_order.svg")


def fig1_4():
    f = Fig(560, 210)
    for i, (label, join) in enumerate([("Bad: mitered corners", "miter"), ("Fixed: round corners", "round")]):
        st = Stack("WOW", 140 + i * 280, 140, 116)
        st.band(NAVY, 30, join=join).band(WHITE, 16, join=join).add(fill=RED)
        f.put(st)
        f.label(140 + i * 280, label)
    f.save("fig1-4_miter.svg")


# (name shown on the tile, sample word = the mood the effect gives off)
EFFECTS = [("1 Outline", "Pop"), ("2 Stacked", "Loud"), ("3 Hollow", "Chic"), ("4 Gradient", "JUICY"),
           ("5 Grad. outline", "Fast"), ("6 Pattern", "PARTY"), ("7 Shadow", "Float"), ("8 Extrusion", "Heavy"),
           ("9 Shading", "Solid"), ("10 Neon", "Night"), ("11 Off-register", "Old"), ("12 On a path", "SO EXCITING")]


def neon(st: Stack, col=CYAN, far=True, near=True, core=TUBE):
    if far:
        st.band(col, 6, filter="f_far")
    if near:
        st.band(col, 3, filter="f_near")
    return st.add(fill=core or col)


NEON_DEFS = blur("f_far", 10) + blur("f_near", 3)


def misprint(st: Stack, d, blend="multiply"):
    st.add(fill=CYAN_INK, dx=-d, dy=-d * 0.75, blend=blend)
    return st.add(fill=PINK_INK, dx=d, dy=d * 0.75, blend=blend)


def fig2_1():
    cw, ch, gap = 130, 128, 8   # the height must be a multiple of 8, or the PDF ends in a half-covered row: a gray line
    f = Fig(4 * cw + 5 * gap, 3 * ch + 4 * gap, WHITE)
    f.defs += [FILL, NEON_DEFS, lin("g_line", [(0, RED), (1, NAVY)], x2=1, y2=0), stripe("p_stripe", 8, 4), blur("f_soft", 3),
               '<path id="arch" d="M 10,92 Q 65,14 120,92"/>']
    for i, (name, word) in enumerate(EFFECTS):
        x, y = gap + i % 4 * (cw + gap), gap + i // 4 * (ch + gap)
        dark = "Neon" in name
        f.add(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="6" fill="{NIGHT if dark else CREAM}"/>')
        if "path" in name:
            f.add(f'<g transform="translate({x} {y})" data-art="1"><text font-family="{font_of(word)[0]}" font-size="21" '
                  f'fill="{RED}" stroke="{NAVY}" stroke-width="4" paint-order="stroke" stroke-linejoin="round">'
                  f'<textPath href="#arch" startOffset="50%" text-anchor="middle">{word}</textPath></text></g>')
        else:
            size = min(50, round(104 / width(word)))
            st = Stack(word, x + cw / 2 - (4 if i in (7, 8) else 0), y + 74, size)
            [lambda: st.band(NAVY, 11).add(fill=RED),
             lambda: st.band(NAVY, 15).band(YELLOW, 10).band(WHITE, 5).add(fill=RED),
             lambda: st.add(stroke=NAVY, sw=2),
             lambda: st.band(NAVY, 8).add(fill=G),
             lambda: st.band("url(#g_line)", 13).add(fill=WHITE),
             lambda: st.band(NAVY, 8).add(fill="url(#p_stripe)"),
             lambda: st.add(fill=NAVY, dx=5, dy=5, filter="f_soft", extra='opacity="0.6"').add(fill=RED),
             lambda: st.extrude(8, lambda t: NAVY).add(fill=RED, stroke=NAVY, sw=1.5),
             lambda: st.extrude(8, lambda t: mix(OSHI_FRONT, OSHI_BACK, t)).add(fill=YELLOW),
             lambda: neon(st), lambda: misprint(st, 1.6)][i]()
            if word == "Loud":   # the 5-wide white line leaves a slit of yellow in the middle of the "o"
                st.layers.insert(-1, f'<ellipse cx="194.1" cy="69" rx="3" ry="8" fill="{WHITE}"/>')
            f.put(st)
        f.label(x + cw / 2, name, y + ch - 12, fill=WHITE if dark else INK, size=17)
    f.save("fig2-1_effects.svg")


FACES = [("Alfa Slab One", 400), ("Lilita One", 400), ("Yeseva One", 400), ("Lobster", 400), ("Varela Round", 400), ("Silkscreen", 700)]


def fig2_2():
    f = Fig(560, 270)
    for i, font in enumerate(FACES):
        cx, y = X3[i % 3], 74 + i // 3 * 130
        f.put(Stack("Hello", cx, y, 40, font=font).band(NAVY, 8).add(fill=YELLOW))
        f.label(cx, font[0], y + 46)
    f.save("fig2-2_faces.svg")


# ------------------------------------------------------------------ Chapter 3: outlines

STACKED = [(NAVY, 36), (WHITE, 24), (RED, 12), (YELLOW, 0)]        # bottom to top: color, stroke width
STACKED_BAD = [(NAVY, 36), (GREEN, 24), (RED, 12), (YELLOW, 0)]


def stacked(st: Stack, layers=STACKED, k=1.0):
    for col, sw in layers:
        st.band(col, sw * k) if sw else st.add(fill=col)
    return st


def fig3_2():
    f = Fig(560, 330)
    f.defs.append(GRAY_FILTER)
    for i, (label, layers) in enumerate([("Bad: green next to red", STACKED_BAD), ("Fixed: light and dark alternate", STACKED)]):
        cx = 145 + i * 275
        for row in range(2):
            f.put(stacked(Stack("Lively", cx, 108 + row * 140, 60), layers, 0.5), '<g filter="url(#f_gray)">{}</g>' if row else None)
        f.label(cx, label, 316)
    f.label(14, "Color", 28, fill=GRAY, anchor="start")
    f.label(14, "Grayscale", 168, fill=GRAY, anchor="start")
    f.save("fig3-2_order.svg")


HOLE_STEPS = (12, 36, 66)   # outer stroke; the middle and inner strokes are 2/3 and 1/3 of it


def fig3_3():
    f = Fig(560, 232)
    for cx, outer in zip(X3, HOLE_STEPS):
        f.put(stacked(Stack("B", cx, 150, 140), [(NAVY, outer), (WHITE, outer * 2 / 3), (RED, outer / 3), (YELLOW, 0)]))
        f.label(cx, f"Outer stroke {outer}")
    f.save("fig3-3_holes.svg")


TIGHT, LOOSE = -10, 20


def fig3_4():
    f = Fig(560, 180)
    size = 60
    f.put(stacked(Stack("Pop", X3[0], 104, size), k=0.5))
    f.label(X3[0], "Whole word")
    for cx, sp in ((X3[1], TIGHT), (X3[2], LOOSE)):
        x = cx - width("Pop", size, spacing=sp) / 2
        for ch in "Pop":
            f.put(stacked(Stack(ch, x, 104, size, anchor="start", font=font_of("Pop")), k=0.5))
            x += width(ch, size, font_of("Pop")) + sp
        f.label(cx, f"By letter, {sp}".replace("-", "−"))
    f.save("fig3-4_spacing.svg")


# Visible outline widths, from the inside out
RIMS = [("Pop", "Even steps", [(3, RED), (3, WHITE), (3, NAVY)]), ("Big", "Thicker outside", [(3, RED), (3, WHITE), (6, NAVY)]),
        ("Cute", "White outside", [(4, NAVY), (7, WHITE)])]

RIM_SIZES = (72, 80, 74)


def strokes(rims):
    out, acc = [], 0
    for r, col in rims:
        acc += r
        out.append((col, acc * 2))
    return out


def fig3_5():
    f = Fig(560, 190)
    f.defs.append(blur("f_drop", 2.5))
    for i, (word, label, rims) in enumerate(RIMS):
        st = Stack(word, X3[i], 116, RIM_SIZES[i])
        ws = strokes(rims)
        if i == 2:
            st.band(INK, ws[-1][1], dx=3, dy=4, filter="f_drop", extra='opacity="0.35"')
        for col, sw in reversed(ws):
            st.band(col, sw)
        f.put(st.add(fill=YELLOW))
        f.label(X3[i], label)
    f.save("fig3-5_variants.svg")


# ------------------------------------------------------------------ Chapter 4: hollow letters and inlines

def inline(st: Stack, f: Fig, white, red):
    """white and red are stroke widths. Both are clipped to the inside of the letters."""
    cid = "c" + st.id
    f.defs.append(f'<clipPath id="{cid}"><use href="#{st.id}"/></clipPath>')
    st.add(fill=RED)
    for col, sw in ((WHITE, white), (RED, red)):
        st.add(stroke=col, sw=sw, extra=f'clip-path="url(#{cid})"')
    return st


def fig4_1():
    f = Fig(560, 190)
    f.put(Stack("Chic", 140, 118, 110).add(stroke=NAVY, sw=4))
    f.put(inline(Stack("Retro", 415, 116, 84), f, 7, 4))
    f.label(140, "Hollow")
    f.label(415, "Inline")
    f.save("fig4-1_hollow_inline.svg")


def fig4_3():
    f = Fig(560, 310)
    x = 40
    for size in (96, 48, 24):
        w = width("Chic", size)
        f.put(Stack("Chic", x, 104, size, anchor="start").add(stroke=NAVY, sw=4))
        f.label(x + w / 2, f"Size {size}", 142)
        x += w + 52
    for i, (white, red) in enumerate([(7, 4), (18, 12)]):
        f.put(inline(Stack("Retro", 140 + i * 280, 248, 84), f, white, red))
        f.label(140 + i * 280, f"White {white}, red {red}", 296)
    f.save("fig4-3_too_thin.svg")


def fig4_4():
    f = Fig(560, 190)
    f.put(Stack("Mod", X3[0], 116, 72).add(fill=YELLOW, dx=6, dy=6).add(stroke=NAVY, sw=3))
    f.put(Stack("Fine", X3[1], 116, 72).add(stroke=NAVY, sw=9).add(stroke=CREAM, sw=3))
    f.put(inline(Stack("Retro", X3[2], 112, 54).band(NAVY, 12), f, 4.5, 2.7))
    for cx, s in zip(X3, ["Shifted fill", "Double line", "Outline + inline"]):
        f.label(cx, s)
    f.save("fig4-4_variants.svg")


# ------------------------------------------------------------------ Chapter 5: gradients

STOP_SETS = [("Stops 0 and 1", 0, 1), ("Stops 0.2 and 0.8", *STOPS), ("Stops 0.5 and 0.5", 0.5, 0.5)]


def fig5_2():
    f = Fig(560, 180)
    for i, (label, a, b) in enumerate(STOP_SETS):
        f.defs.append(lin(f"g52{i}", [(a, YELLOW), (b, RED)]))
        f.put(Stack("JUICY", X3[i], 106, 60).band(NAVY, 9).add(fill=f"url(#g52{i})"))
        f.label(X3[i], label)
    f.save("fig5-2_stops.svg")


def fig5_3():
    f = Fig(560, 190)
    f.defs.append(lin("g53", [(0, YELLOW), (1, RED)], x2=1, y2=0))
    size, fnt = 92, font_of("JUICY")
    f.put(Stack("JUICY", 140, 122, size).band(NAVY, 12).add(fill="url(#g53)"))
    x = 420 - width("JUICY", size) / 2
    letters = []
    for ch in "JUICY":     # the navy goes down first for all the letters, so no letter covers its neighbor
        letters.append(Stack(ch, x, 122, size, anchor="start", font=fnt))
        x += width(ch, size, fnt)
    for st in letters:
        f.defs.append(st.defs)
        f.add(st.band(NAVY, 12).body())
        st.layers.clear()
    for st in letters:
        f.add(st.add(fill="url(#g53)").body())
    f.label(140, "Whole word")
    f.label(420, "By letter")
    f.save("fig5-3_units.svg")


def fig5_4():
    f = Fig(560, 320)
    f.defs += [GRAY_FILTER, FILL, lin("g54r", [(STOPS[0], RED), (STOPS[1], YELLOW)])]
    for i, (label, rim) in enumerate([("Bad: same direction", G), ("Fixed: opposite directions", "url(#g54r)")]):
        cx = 145 + i * 275
        for row in range(2):
            f.put(Stack("JUICY", cx, 112 + row * 138, 84).band(NAVY, 22).band(rim, 12).add(fill=G),
                  '<g filter="url(#f_gray)">{}</g>' if row else None)
        f.label(cx, label, 306)
    f.label(14, "Color", 28, fill=GRAY, anchor="start")
    f.label(14, "Grayscale", 166, fill=GRAY, anchor="start")
    f.save("fig5-4_same_dir.svg")


# The outer stops sit at the top (0.27) and bottom (0.78) of Abril Fatface's capitals
GOLD = [(0.27, "#fff4c2"), (0.5, "#c88a00"), (0.5, "#ffe27a"), (0.78, "#8a5a00")]


def fig5_5():
    f = Fig(560, 184)
    f.defs += [lin("g55a", [(0, YELLOW), (1, RED)], x2=1, y2=0), lin("g55b", [(0.2, YELLOW), (0.8, RED)], x2=1, y2=1), lin("g55c", GOLD)]
    for cx, word, label, g in zip(X3, ("Fast", "Move", "Luxe"), ("Horizontal", "Diagonal", "Metal (4 stops)"), "abc"):
        f.put(Stack(word, cx, 112, 66, font=font_of("Luxe")).band(NAVY, 10).add(fill=f"url(#g55{g})"))
        f.label(cx, label)
    f.save("fig5-5_variants.svg")


# ------------------------------------------------------------------ Chapter 6: patterns and pictures

def scene(x, y, w, h, gid, band=0.45, yellow=0.62):
    """A sunset over the sea, standing in for a photo. band: height of the orange band; yellow: where the sky turns yellow."""
    hy = y + h * 0.62
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h * 0.62:.1f}" fill="url(#{gid})"/>',
             f'<circle cx="{x + w * 0.62:.1f}" cy="{hy:.1f}" r="{h * 0.2:.1f}" fill="#fff1a8"/>',
             f'<path d="M {x},{hy:.1f} L {x + w * 0.18:.1f},{hy - h * 0.16:.1f} L {x + w * 0.34:.1f},{hy - h * 0.05:.1f} '
             f'L {x + w * 0.48:.1f},{hy - h * 0.2:.1f} L {x + w * 0.56:.1f},{hy:.1f} Z" fill="#3a1f3d"/>',
             f'<rect x="{x}" y="{hy:.1f}" width="{w}" height="{h * 0.38:.1f}" fill="#1f3b6e"/>']
    for k in range(7):
        ww = w * (0.10 + 0.05 * k)
        parts.append(f'<rect x="{x + w * 0.62 - ww / 2:.1f}" y="{hy + 5 + k * h * 0.05:.1f}" width="{ww:.1f}" height="2.5" fill="{YELLOW}" opacity="0.8"/>')
    return lin(gid, [(0, "#2b2d6e"), (band, "#e8572a"), (yellow, YELLOW)]), "".join(parts)


def fig6_2():
    f = Fig(560, 206)
    for i, label in enumerate(["Picture", "Clipped to letters", "Outlines added"]):
        x0 = X3[i] - 84
        sky, pic = scene(x0, 30, 168, 120, f"sky{i}")
        f.defs.append(sky)
        clip = ""
        if i:
            st = Stack("SURF", X3[i], 122, 72)
            f.defs.append(st.defs + f'<clipPath id="c62{i}"><use href="#{st.id}"/></clipPath>')
            clip = f' clip-path="url(#c62{i})"'
            if i == 2:
                f.add(st.band(NAVY, 14).band(WHITE, 6).body())
        f.add(f'<g data-art="1"{clip}>{pic}</g>')
        f.label(X3[i], label)
    f.save("fig6-2_picture.svg")


STRIPE_BANDS = (2, 5, 14)   # for font size 46; the tile is twice the band


def fig6_3():
    f = Fig(560, 166)
    for i, band in enumerate(STRIPE_BANDS):
        f.defs.append(stripe(f"s63{i}", band * 2, band))
        f.put(Stack("PARTY", X3[i], 92, 46).band(NAVY, 8).add(fill=f"url(#s63{i})"))
        f.label(X3[i], f"Band {band}")
    f.save("fig6-3_scale.svg")


def fig6_4():
    f = Fig(560, 184)
    f.defs += [dots("d64"), checks("k64"), stripe("s64", 8, 4, NAVY, YELLOW)]
    f.put(Stack("Kids", X3[0], 112, 68).band(NAVY, 10).add(fill="url(#d64)"))
    f.put(Stack("Race", X3[1], 112, 68).band(NAVY, 10).add(fill="url(#k64)"))
    f.put(Stack("ALERT", X3[2], 112, 68).band("url(#s64)", 18).band(NAVY, 4).add(fill=WHITE))
    for cx, s in zip(X3, ["Polka dots", "Checks", "Pattern outline"]):
        f.label(cx, s)
    f.save("fig6-4_variants.svg")


# ------------------------------------------------------------------ Chapter 7: shadows

LONG = 32   # copies in the long shadow, one unit apart


def fig7_2():
    f = Fig(560, 184)
    f.defs.append(blur("b72", 3))
    for i, label in enumerate(["Hard shadow", "Soft shadow", f"Long shadow ({LONG})"]):
        st = Stack("Float", X3[i] - (16 if i == 2 else 0), 100, 58)
        if i == 0:
            st.band(NAVY, 6, dx=5, dy=5)
        elif i == 1:
            st.band(INK, 6, dx=6, dy=6, filter="b72", extra='opacity="0.5"')
        else:
            st.extrude(LONG, lambda t: "#c9b48a", sw=6)
        f.put(st.band(NAVY, 6).add(fill=YELLOW))
        f.label(X3[i], label)
    f.save("fig7-2_kinds.svg")


def fig7_3():
    f = Fig(560, 180)
    f.defs += [blur("b73", 3), lin("g73bad", [(0.2, RED), (0.8, YELLOW)], x2=1), lin("g73ok", [(0.2, YELLOW), (0.8, RED)], x2=1)]
    for i, (label, d, b, op, g) in enumerate([("Bad: too far", 18, 0, 0.85, "ok"), ("Bad: two lights", 6, 3, 0.5, "bad"), ("Fixed", 6, 3, 0.5, "ok")]):
        st = Stack("Float", X3[i] - 6, 98, 58)
        st.band(INK, 6, dx=d, dy=d, filter="b73" if b else None, extra=f'opacity="{op}"')
        f.put(st.band(NAVY, 6).add(fill=f"url(#g73{g})"))
        f.label(X3[i], label)
    f.save("fig7-3_bad.svg")


def fig7_4():
    f = Fig(560, 194)
    base = 114
    f.defs += [blur("b74", 3), blur("b74s", 2.5), blur("b74i", 2)]
    st = Stack("Tall", X3[0] - 14, base, 70)
    k, s = 0.35, 0.6   # squash and slant of the shadow on the floor
    st.band(INK, 6, filter="b74", extra=f'opacity="0.35" transform="matrix(1 0 {-s} {-k} {s * base:g} {(1 + k) * base:g})"')
    f.put(st.band(NAVY, 6).add(fill=YELLOW))
    st = Stack("Cute", X3[1], base, 70).band(INK, 16, dx=3, dy=4, filter="b74s", extra='opacity="0.35"')
    st.band(WHITE, 16)
    for sw in (12, 8, 5):   # the browser can leave a dot in the round holes of the "C" and the "e"; thinner lines cover it
        st.add(stroke=WHITE, sw=sw)
    st.layers.append(f'<circle cx="228.5" cy="89.5" r="4" fill="{WHITE}"/>')   # the middle of the "C" is just out of reach of the 16-wide line
    f.put(st.add(fill=RED))
    st = Stack("Deep", X3[2], base, 62).add(fill=YELLOW)
    f.defs.append(f'<clipPath id="c74"><use href="#{st.id}"/></clipPath><mask id="m74"><rect width="560" height="194" fill="white"/>'
                  f'<use href="#{st.id}" x="4" y="4" fill="black"/></mask>')
    st.layers.append(f'<g clip-path="url(#c74)"><g filter="url(#b74i)"><rect width="560" height="194" fill="{INK}" opacity="0.6" mask="url(#m74)"/></g></g>')
    f.put(st)
    for cx, label in zip(X3, ["On the floor", "Sticker shadow", "Inner shadow"]):
        f.label(cx, label)
    f.save("fig7-4_variants.svg")


# ------------------------------------------------------------------ Chapter 8: extrusion and shading

def side(t):
    return mix(OSHI_FRONT, OSHI_BACK, t)


def fig8_2():
    f = Fig(560, 184)
    for cx, (step, n) in zip(X3, [(6, 2), (2, 6), (1, 12)]):
        st = Stack("Heavy", cx - 5, 108, 66)
        for k in range(n, 0, -1):
            st.band(side((k - 1) / (n - 1)), 4, dx=step * k, dy=step * k)
        f.put(st.add(fill=YELLOW))
        f.label(cx, f"Step {step}, {n} copies")
    f.save("fig8-2_steps.svg")


def fig8_3():
    f = Fig(560, 184)
    for cx, label, c in zip(X3, ["One color", "Darker at the back", "Darker at the front"],
                            [lambda t: OSHI_BACK, side, lambda t: mix(OSHI_BACK, OSHI_FRONT, t)]):
        f.put(Stack("Heavy", cx - 5, 108, 66).extrude(12, c).add(fill=YELLOW))
        f.label(cx, label)
    f.save("fig8-3_shade.svg")


def fig8_4():
    f = Fig(560, 200)
    for i, (d, label) in enumerate([(30, "Bad: depth 30"), (9, "Fixed: depth 9")]):
        cx = 140 + i * 280
        f.put(Stack("Heavy", cx - d / 2, 108, 72).extrude(d, side).add(fill=YELLOW))
        f.label(cx, label)
    f.save("fig8-4_depth.svg")


def fig8_5():
    f = Fig(560, 190)
    f.defs += [FILL, blur("b85", 4)]
    f.put(hero(Stack("Loud", X3[0] - 5, 108, 62), depth=9, outer=16, inner=8))
    f.put(Stack("BAM!", X3[1] - 5, 108, 70).extrude(9, lambda t: NAVY, sw=8).extrude(9, side).band(NAVY, 4).add(fill=YELLOW))
    f.put(Stack("Solid", X3[2] - 6, 108, 62).band(INK, 2, dx=16, dy=16, filter="b85", extra='opacity="0.45"').extrude(9, side).add(fill=YELLOW))
    for cx, label in zip(X3, ["From the outline", "Outlined side", "Plus a shadow"]):
        f.label(cx, label)
    f.save("fig8-5_variants.svg")


# ------------------------------------------------------------------ Chapter 9: neon

def fig9_2():
    f = Fig(560, 190)
    f.defs.append(NEON_DEFS)
    for i, (bg, label) in enumerate([(NIGHT, "Night navy background"), (CREAM, "Cream background")]):
        f.add(f'<rect x="{i * 280}" y="0" width="280" height="190" fill="{bg}"/>')
        f.put(neon(Stack("Night", 140 + i * 280, 112, 84)))
        f.label(140 + i * 280, label, 174, fill=INK if i else WHITE)
    f.save("fig9-2_ground.svg")


def fig9_3():
    f = Fig(560, 176, NIGHT)
    f.defs.append(NEON_DEFS)
    for cx, label, kw in zip(X3, ["One glow", "Two glows", "No white core"], [dict(far=False), {}, dict(core=None)]):
        f.put(neon(Stack("Night", cx, 100, 58), **kw))
        f.label(cx, label, fill=WHITE)
    f.save("fig9-3_layers.svg")


def fig9_4():
    f = Fig(560, 180, NIGHT)
    f.defs += [NEON_DEFS, blur("f_halo", 8)]
    f.put(Stack("Epic", X3[0], 104, 68).band(ORANGE, 16, filter="f_halo").band(NAVY, 8).add(fill=YELLOW))
    f.put(neon(Stack("Sweet", X3[1], 102, 54), col=PINK, core="#ffe8f6"))
    font = font_of("Alone")
    x = X3[2] - width("Alone", 58) / 2
    f.put(Stack("A", x, 104, 58, anchor="start", font=font).add(fill="#3a5a6a"))
    f.put(neon(Stack("lone", x + width("A", 58, font), 104, 58, anchor="start", font=font)))
    for cx, label in zip(X3, ["Halo behind", "Pink tube", "One dead letter"]):
        f.label(cx, label, fill=WHITE)
    f.save("fig9-4_variants.svg")


# ------------------------------------------------------------------ Chapter 10: print that slipped

SHIFTS = (0.5, 2, 12)   # Figure 10-2, font size 74


def fig10_2():
    f = Fig(560, 184)
    for cx, d in zip(X3, SHIFTS):
        f.put(misprint(Stack("Old", cx, 112, 74), d))
        f.label(cx, f"Shift {d}")
    f.save("fig10-2_amount.svg")


def fig10_3():
    f = Fig(560, 194)
    for i, (label, blend) in enumerate([("Bad: normal stacking", None), ("Fixed: multiply", "multiply")]):
        f.put(misprint(Stack("Old", 140 + i * 280, 124, 100), 3, blend))
        f.label(140 + i * 280, label)
    f.save("fig10-3_multiply.svg")


WORN = ('<filter id="f_worn" x="0" y="0" width="100%" height="100%">'
        '<feTurbulence type="fractalNoise" baseFrequency="0.35" numOctaves="2" seed="7" result="n"/>'
        '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -9 6.3" result="m"/>'
        '<feComposite in="SourceGraphic" in2="m" operator="in"/></filter>')
GLITCH = [(-0.1, 0.36, 0), (0.36, 0.48, -5), (0.48, 0.74, 2), (0.74, 0.82, 6), (0.82, 1.3, -2)]   # band top, band bottom, shift


def fig10_4():
    f = Fig(560, 184)
    f.defs.append(WORN)
    f.put(Stack("Old", X3[0], 112, 74).add(fill=RED, filter="f_worn"))
    st, base, size = Stack("Sharp", X3[1] - 4, 112, 70), 112, 70
    cut = base - size * 0.40
    f.defs.append(st.defs + f'<clipPath id="cu"><rect width="560" height="{cut:.1f}"/></clipPath>'
                  f'<clipPath id="cd"><rect y="{cut + 3:.1f}" width="560" height="184"/></clipPath>')
    f.add(f'<g data-art="1" fill="{NAVY}"><use href="#{st.id}" clip-path="url(#cu)"/>'
          f'<g transform="translate(9 0)"><use href="#{st.id}" clip-path="url(#cd)"/></g></g>')
    st, size = Stack("Eerie", X3[2], 112, 60), 60
    f.defs.append(st.defs)
    top = 112 - 0.74 * size
    f.add('<g data-art="1">')
    for j, (a, b, dx) in enumerate(GLITCH):
        y0, y1 = top + a * size * 0.72, top + b * size * 0.72
        f.defs.append(f'<clipPath id="cg{j}"><rect y="{y0:.1f}" width="560" height="{y1 - y0:.1f}"/></clipPath>')
        f.add(f'<g clip-path="url(#cg{j})"><g transform="translate({dx} 0)">'
              + "".join(f'<use href="#{st.id}" x="{x}" fill="{c}" style="mix-blend-mode:multiply"/>' for x, c in ((-2, CYAN_INK), (2, PINK_INK))) + "</g></g>")
    f.add("</g>")
    for cx, label in zip(X3, ["Worn", "Sliced", "Glitch"]):
        f.label(cx, label)
    f.save("fig10-4_variants.svg")


# ------------------------------------------------------------------ Chapter 11: text on a path

PHRASE = "SO EXCITING"


def on_path(f: Fig, d, s, size, offset="50%", anchor="middle", rims=(6, 3)):
    Stack._n += 1
    p, t = f"p{Stack._n}", f"t{Stack._n}"
    fam, w = font_of(PHRASE)
    f.defs.append(f'<path id="{p}" d="{d}"/><text id="{t}" font-size="{size:g}" font-family="{fam}" font-weight="{w}">'
                  f'<textPath href="#{p}" startOffset="{offset}" text-anchor="{anchor}">{escape(s)}</textPath></text>')
    f.add('<g data-art="1">' + "".join(f'<use href="#{t}" fill="{c}" stroke="{c}" stroke-width="{r}" stroke-linejoin="round"/>' for c, r in zip((NAVY, WHITE), rims))
          + f'<use href="#{t}" fill="{RED}"/></g>')


def arc(cx, cy, r, a0, a1, sweep=1):
    """Part of a circle from angle a0 to a1, in degrees (0 is to the right, clockwise)."""
    (x0, y0), (x1, y1) = ((cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (a0, a1))
    return f"M {x0:.1f},{y0:.1f} A {r},{r} 0 {1 if abs(a1 - a0) > 180 else 0} {sweep} {x1:.1f},{y1:.1f}"


RING = "SO EXCITING • "


def fig11_2():
    f = Fig(560, 206)
    on_path(f, arc(96, 140, 80, 200, 340), PHRASE, 24, rims=(5, 2.5))
    on_path(f, arc(280, 34, 80, 160, 20, sweep=0), PHRASE, 24, rims=(5, 2.5))
    cx, cy, r = 464, 86, 56
    size = math.floor(2 * math.pi * r / width(RING * 3, 1, font_of(PHRASE)) * 10) / 10
    on_path(f, f"M {cx - r},{cy} A {r},{r} 0 1 1 {cx + r},{cy} A {r},{r} 0 1 1 {cx - r},{cy}", RING * 3, size, "0", "start", (5, 2.5))
    for x, label in zip(X3, ["Arch", "Smile", "Circle"]):
        f.label(x, label)
    f.save("fig11-2_shapes.svg")
    return size


def fig11_3():
    f = Fig(560, 206)
    on_path(f, arc(96, 150, 70, 240, 300), PHRASE, 24, "0", "start")
    on_path(f, arc(280, 72, 40, 212, -32, sweep=0), PHRASE, 24)
    on_path(f, arc(464, 160, 86, 205, 335), PHRASE, 24)
    for x, label in zip(X3, ["Bad: path too short", "Bad: too tight", "Fixed"]):
        f.label(x, label)
    f.save("fig11-3_bad.svg")


def fig11_4():
    f = Fig(560, 180)
    pts = [(12 + 168 * k / 60, 98 - 10 * math.sin(2 * math.pi * k / 60)) for k in range(61)]
    on_path(f, "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts), PHRASE, 24)
    x, y, s, fam = 206, 114, 46, font_of("FAR AWAY")
    f.add('<g data-art="1">')
    for ch in "FAR AWAY":
        if ch != " ":
            for col, sw in ((NAVY, 0.22), (WHITE, 0.11), (RED, 0)):
                f.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{s:.1f}" font-family="{fam[0]}" fill="{col}"'
                      + (f' stroke="{col}" stroke-width="{s * sw:.1f}" stroke-linejoin="round"' if sw else "") + f">{ch}</text>")
        x += width(ch, s, fam) + s * 0.04
        y -= s * 0.1
        s *= 0.85
    f.add("</g>")
    st = Stack("FULL SPEED", X3[2], 104, 34)
    f.put(st.band(NAVY, 6).band(WHITE, 3).add(fill=RED), f'<g transform="translate({X3[2]} 104) skewX(-18) translate(-{X3[2]} -104)">{{}}</g>')
    for cx, label in zip(X3, ["On a wave", "Receding", "Slanted"]):
        f.label(cx, label)
    f.save("fig11-4_variants.svg")


# ------------------------------------------------------------------ Chapter 12: pictures made of letters

RAMP = ".:-=+*#%@"   # light to dark


def ascii_sphere(cols, rows):
    n = math.sqrt(0.5 ** 2 + 0.6 ** 2 + 0.62 ** 2)
    lx, ly, lz = -0.5 / n, -0.6 / n, 0.62 / n          # light from the upper left
    out = []
    for r in range(rows):
        y, line = (r + 0.5) / rows * 2 - 1, ""
        for c in range(cols):
            x = (c + 0.5) / cols * 2 - 1
            if x * x + y * y > 1:
                line += " "
                continue
            light = max(0.0, x * lx + y * ly + math.sqrt(1 - x * x - y * y) * lz)
            line += RAMP[min(len(RAMP) - 1, int((1 - light) * len(RAMP)))]
        out.append(line)
    return out


def fig12_2():
    cols, rows, size = 40, 24, 16
    step = size * 0.6 * cols / rows
    f = Fig(560, int(rows * step + 40), WHITE)
    f.add('<g data-art="1">')
    for i, line in enumerate(ascii_sphere(cols, rows)):
        f.add(text(20, 30 + i * step, line, size, MONO, anchor="start", extra='xml:space="preserve"'))
    f.add("</g>")
    f.label(480, "Light", 30, fill=GRAY)
    for i, ch in enumerate(RAMP):
        f.add(f'<g data-art="1">{text(480, 64 + i * 30, ch, 24, MONO)}</g>')
    f.label(480, "Dark", 68 + len(RAMP) * 30, fill=GRAY)
    f.save("fig12-2_density.svg")


BOX = ["Latte  $5", "Mocha  $6", "Chai   $4"]
NARROW = ("Share Tech Mono", 400)   # a monospaced font with no box-drawing characters


def fig12_3():
    f = Fig(560, 172, WHITE)
    size, cell = 17, 17 * 0.6
    n = max(map(len, BOX))
    lines = ["┌" + "─" * (n + 2) + "┐"] + [f"│ {s:<{n}} │" for s in BOX] + ["└" + "─" * (n + 2) + "┘"]
    for i, fam in enumerate([f"{SANS}, {MONO}", f"{NARROW[0]}, {MONO}", None]):
        x0 = X3[i] - (n + 4) * cell / 2
        f.add('<g data-art="1">')
        for r, line in enumerate(lines):
            y = 34 + r * size * 1.25
            if fam:
                f.add(text(x0, y, line, size, fam, anchor="start", extra='xml:space="preserve"'))
            else:
                for c, ch in enumerate(line):
                    if ch != " ":
                        f.add(text(x0 + (c + 0.5) * cell, y, ch, size, f"{NARROW[0]}, {MONO}"))
        f.add("</g>")
        f.label(X3[i], ["Proportional font", "Two fonts mixed", "Placed on a grid"][i])
    f.save("fig12-3_box.svg")


SPIRAL = "Round and round and down the drain, "


def fig12_4():
    f = Fig(560, 330)
    pts = []
    for k in range(401):
        t = k / 400
        a, r = 2 * math.pi * 3.2 * t, 150 - 128 * t
        pts.append(f"{280 + r * math.cos(a):.1f},{160 + r * math.sin(a) * 0.95:.1f}")
    f.defs.append(f'<path id="spiral" d="M {" L ".join(pts)}"/><text id="sp" font-size="21" font-family="{font_of("spiral")[0]}">'
                  f'<textPath href="#spiral">{SPIRAL * 7}</textPath></text>')
    f.add(f'<g data-art="1"><use href="#sp" fill="{NAVY}"/></g>')
    f.save("fig12-4_calligram.svg")


# ------------------------------------------------------------------ Chapter 13: backgrounds and frames

def panel(cx, cy, w, h, fill, rx=0, extra=""):
    return f'<rect data-art="1" x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" {extra}/>'


def word_at(f: Fig, word, cx, cy, size, fill):
    """Center the capitals on (cx, cy): the baseline sits half a cap height below the center."""
    f.put(Stack(word, cx, cy + cap_height(font_of(word)) * size / 2, size).add(fill=fill))


PADS = [("Tight", 3, 4), ("Just right", 13, 20), ("Roomy", 26, 32)]   # padding above and below, left and right


def fig13_2():
    f = Fig(560, 150)
    size = 26
    for cx, (label, v, h) in zip(X3, PADS):
        f.add(panel(cx, 58, width("NOTICE", size) + 2 * h, cap_height(font_of("NOTICE")) * size + 2 * v, NAVY, 6))
        word_at(f, "NOTICE", cx, 58, size, WHITE)
        f.label(cx, label)
    f.save("fig13-2_padding.svg")


def fig13_3():
    f = Fig(560, 196, WHITE)
    f.defs += [stripe("s133a", 28, 14), stripe("s133b", 28, 14, CREAM, PALE_YELLOW)]
    for i, (label, pid) in enumerate([("Bad: loud background", "s133a"), ("Fixed: quiet background", "s133b")]):
        cx = 146 + i * 268
        f.add(panel(cx, 80, 248, 136, f"url(#{pid})"))
        word_at(f, "SALE", cx, 80, 76, NAVY)
        f.label(cx, label)
    f.save("fig13-3_back.svg")


def fig13_4():
    f = Fig(560, 186)
    cx, cy, bx, fx = 98, 72, 280, 462
    for s in (-1, 1):
        x = cx + s * 82
        f.add(f'<path data-art="1" d="M {cx + s * 52},{cy - 12} L {x},{cy - 12} L {x - s * 11},{cy + 13} L {x},{cy + 38} L {cx + s * 52},{cy + 38} Z" fill="{GOLD[3][1]}"/>')
    f.add(panel(cx, cy, 132, 52, ORANGE))
    f.add(f'<path data-art="1" d="M {bx - 34},{cy + 24} L {bx - 46},{cy + 58} L {bx - 4},{cy + 24} Z" fill="{WHITE}" stroke="{NAVY}" stroke-width="4" stroke-linejoin="round"/>')
    f.add(panel(bx, cy - 2, 148, 68, WHITE, 26, f'stroke="{NAVY}" stroke-width="4"'))
    f.add(f'<path data-art="1" d="M {bx - 32},{cy + 27} L {bx - 43},{cy + 52} L {bx - 7},{cy + 27} Z" fill="{WHITE}"/>')
    f.add(panel(fx, cy, 160, 96, WHITE, 0, f'stroke="{GOLD_DARK}" stroke-width="5"'))
    f.add(panel(fx, cy, 142, 78, "none", 0, f'stroke="{GOLD_DARK}" stroke-width="1.5"'))
    for word, x, y, size in (("NEW!", cx, cy, 38), ("Hey!", bx, cy - 4, 42), ("Award", fx, cy, 36)):
        word_at(f, word, x, y, size, NAVY)
    for x, label in ((cx, "Ribbon"), (bx, "Speech bubble"), (fx, "Double frame")):
        f.label(x, label)
    f.save("fig13-4_variants.svg")


# ------------------------------------------------------------------ Chapter 14: transparency and color

def busy(f: Fig, cx, cy, w, h, gid):
    """The background of Figure 14-1: a gradient from light blue to navy, and a yellow disk."""
    f.defs.append(lin(gid, [(0, CYAN_INK), (1, NAVY)]))
    f.add(panel(cx, cy, w, h, f"url(#{gid})")
          + f'<circle data-art="1" cx="{cx + w * 0.26:.1f}" cy="{cy - h * 0.14:.1f}" r="{h * 0.24:.1f}" fill="{YELLOW}"/>')


def fig14_2():
    f = Fig(560, 176)
    for i, a in enumerate((0.3, 0.6, 0.9)):
        busy(f, X3[i], 74, 168, 124, f"b142{i}")
        f.add(panel(X3[i], 74, 136, 72, WHITE, 8, f'fill-opacity="{a}"'))
        word_at(f, "Breeze", X3[i], 74, 35, NAVY)
        f.label(X3[i], f"Opacity {a}")
    f.save("fig14-2_alpha.svg")


def fig14_3():
    f = Fig(560, 206)
    for i, label in enumerate(["Bad: letters fade too", "Fixed: only the panel"]):
        cx = 146 + i * 268
        busy(f, cx, 86, 248, 150, f"b143{i}")
        f.add('<g opacity="0.5">' + panel(cx, 86, 200, 96, WHITE, 10) if i == 0 else panel(cx, 86, 200, 96, WHITE, 10, 'fill-opacity="0.5"'))
        word_at(f, "Breeze", cx, 86, 52, NAVY)
        if i == 0:
            f.add("</g>")
        f.label(cx, label)
    f.save("fig14-3_group.svg")


def card(f, cx, cy, w, h, size, cols):
    """One layout, painted with four roles: background, surface, letters, accent."""
    ground, face, ink, accent = cols
    f.add(panel(cx, cy, w, h, ground) + panel(cx, cy, w * 0.78, h * 0.68, face, 8))
    word_at(f, "Tea", cx, cy - 6, size, ink)
    f.add(panel(cx, cy + size * 0.5 + 4, size * 1.4, 6, accent))


def fig14_4():
    f = Fig(560, 206, WHITE)
    for i, (label, cols) in enumerate([("Bad: every color shouts", (YELLOW, RED, GREEN, ORANGE)), ("Fixed: one loud color", (CREAM, WHITE, NAVY, RED))]):
        card(f, 146 + i * 268, 86, 248, 150, 68, cols)
        f.label(146 + i * 268, label)
    f.save("fig14-4_roles.svg")


MOODS = [("Quiet", (CREAM, WHITE, "#3a5a6a", "#c9b48a")), ("Energetic", (YELLOW, WHITE, RED, NAVY)), ("Late night", (NAVY, NIGHT, TUBE, CYAN))]


def fig14_5():
    f = Fig(560, 176, WHITE)
    for cx, (mood, cols) in zip(X3, MOODS):
        card(f, cx, 74, 168, 124, 46, cols)
        f.label(cx, mood)
    f.save("fig14-5_moods.svg")


# ------------------------------------------------------------------ Chapters 15 to 18

def fig15_1():
    f = Fig(560, 220)
    for x, size, k in ((160, 120, 1), (384, 40, 1), (500, 40, 1 / 3)):
        f.put(stacked(Stack("Pop", x, 124 if size > 60 else 100, size), k=k))
        f.label(x, f"Size {size}", 188 - 6)
        f.label(x, ", ".join(f"{sw * k:g}" for _, sw in STACKED if sw), 206, fill=GRAY)
    f.save("fig15-1_size.svg")


def fig15_2():
    f = Fig(560, 196)
    f.defs.append(blur("b152", 3))
    for i, label in enumerate(["As is", "Drop shadow", "Outlined"]):
        sky, pic = scene(X3[i] - 88, 8, 176, 150, f"sky15{i}", band=0.6, yellow=0.8)   # the orange band meets the tops of the letters
        f.defs.append(sky)
        f.add(f'<g data-art="1">{pic}</g>')
        st = Stack("SURF", X3[i], 104, 68)
        if i == 1:
            st.add(fill=INK, dx=5, dy=5, filter="b152", extra='opacity="0.7"')
        if i == 2:
            st.band(NAVY, 14).band(WHITE, 6)
        f.put(st.add(fill=WHITE if i == 1 else RED))
        f.label(X3[i], label, 182)
    f.save("fig15-2_ground.svg")


def fig16_1():
    f = Fig(560, 214)
    f.defs += [FILL, blur("b161", 6), dots("d161", 10, 2, None, NAVY), stripe("s161", 8, 4), lin("g161", [(0, RED), (1, NAVY)], x2=1, y2=0)]
    st = Stack("Pop", 140, 128, 96)
    st.band(ORANGE, 34, filter="b161").extrude(10, lambda t: mix(GREEN, "#0b3d38", t), sw=30)
    st.band(NAVY, 30).band(GREEN, 22).band(WHITE, 14).add(fill="url(#s161)", stroke="url(#g161)", sw=8).add(fill="url(#d161)")
    f.defs.append(f'<clipPath id="c161"><use href="#{st.id}"/></clipPath>')
    f.put(st.add(stroke=WHITE, sw=4, extra='clip-path="url(#c161)"'))
    f.put(Stack("Pop", 420, 128, 96).band(NAVY, 22).band(WHITE, 10).add(fill=G))
    f.label(140, "Everything (8 layers)")
    f.label(420, "Pared down (3 layers)")
    f.save("fig16-1_too_much.svg")


# How it looks with deuteranopia (Machado et al. 2009, severity 1.0)
DEUTAN = [(0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881)]
DEUTAN_FILTER = ('<filter id="f_deutan"><feColorMatrix type="matrix" values="'
                 + "  ".join(f"{a} {b} {c} 0 0" for a, b, c in DEUTAN) + '  0 0 0 1 0"/></filter>')


def fig16_2():
    f = Fig(560, 232)
    f.defs += [GRAY_FILTER, DEUTAN_FILTER]
    for c, head in enumerate(["Original", "Grayscale", "Deutan", "Small"]):
        f.label(126 + c * 124, head, 26)
    for r, (label, rim, fill) in enumerate([("Bad", GREEN, RED), ("Fixed", NAVY, YELLOW)]):
        y = 100 + r * 96
        f.label(8, label, y - 14, anchor="start")
        for c, flt in enumerate([None, "f_gray", "f_deutan", None]):
            size = 18 if c == 3 else 48
            st = Stack("Pop", 126 + c * 124, y - (12 if c == 3 else 0), size).band(rim, 14 * size / 48).add(fill=fill)
            f.put(st, f'<g filter="url(#{flt})">{{}}</g>' if flt else None)
    f.save("fig16-2_checks.svg")


def fig17_1():
    f = Fig(560, 300)
    k = 64 / 76
    f.defs += [FILL, blur("b171", 5 * k)]
    for i, label in enumerate(["Letters only", "1 Fill", "2 Inner outline", "3 Outer outline", "4 Extrusion", "5 Shadow"]):
        cx, cy = X3[i % 3], 86 + i // 3 * 148
        st = Stack("Fun", cx - (4 if i >= 4 else 0), cy, 64)
        if i >= 5:
            st.band(INK, 22 * k, dx=12 * k, dy=14 * k, filter="b171", extra='opacity="0.35"')
        if i >= 4:
            st.extrude(8 * k, lambda t: DARK_NAVY, sw=22 * k, step=2 * k)
        if i >= 3:
            st.band(NAVY, 22 * k)
        if i >= 2:
            st.band(WHITE, 10 * k)
        f.put(st.add(fill=G if i else INK))
        f.label(cx, label, cy + 52)
    f.save("fig17-1_steps.svg")


def fig18_1():
    """One round trip with an AI: the headlines from code/ai/more_1 to more_3, as they came back."""
    f = Fig(560, 596)
    y = 10
    for i, label in enumerate(['1  Asked only for "a headline that feels fun"', "2  Asked with the prompt template", "3  Corrected in knob words"], 1):
        box, ground, css, inner = html_art(f"more_{i}", f"m{i}")
        bw, bh = map(float, box.split()[2:])
        h = 152
        w = min(440, h * bw / bh)
        if i == 1:   # this page draws an orange disk behind the letters, in HTML
            inner = f'<circle cx="{bw / 2:g}" cy="{bh / 2:g}" r="475" fill="#ffa62b"/>' + inner
        f.add(f'<rect x="60" y="{y}" width="440" height="{h}" rx="6" fill="{ground}" stroke="{LIGHT}"/><style>{css}</style>'
              f'<svg x="{280 - w / 2:.1f}" y="{y}" width="{w:.1f}" height="{h}" viewBox="{box}"><g id="m{i}g" data-art="1">{inner}</g></svg>')
        f.label(280, label, y + h + 24)
        y += h + 44
    f.save("fig18-1_round.svg")


# ------------------------------------------------------------------ Appendix A

BOLD = (SANS, 700)


def joints(d):
    """The points where one line or curve of the path ends and the next begins, each counted once."""
    pts, x, y = [], 0.0, 0.0
    for op, nums in re.findall(r"([A-Za-z])([^A-Za-z]*)", d):
        v = [float(n) for n in re.findall(r"-?[\d.]+", nums)]
        if op not in "MLHVQCZ":
            raise ValueError(op)
        if op == "Z":
            continue
        x, y = (v[0], y) if op == "H" else (x, v[0]) if op == "V" else v[-2:]
        if (x, y) not in pts:
            pts.append((x, y))
    return pts


def glyph(font, ch):
    t = ttf(font)
    gs, name = t.getGlyphSet(), t.getBestCmap()[ord(ch)]
    pen = SVGPathPen(gs)
    gs[name].draw(pen)
    d = pen.getCommands()
    return d, gs[name].width, joints(d)


def figA_1():
    f = Fig(560, 290, WHITE)
    size, base = 250, 188
    d, adv, pts = glyph(BOLD, "g")
    s = size / ttf(BOLD)["head"].unitsPerEm
    left, right = 140 - adv * s / 2, 420 - adv * s / 2
    f.add(text(left, base, "g", size, SANS, anchor="start", weight=700))
    f.add(f'<path transform="translate({right:.1f} {base}) scale({s} {-s})" d="{d}" fill="{PALE}" stroke="{INK}" stroke-width="{1.2 / s:.2f}"/>')
    for px, py in pts:
        f.add(f'<circle cx="{right + px * s:.1f}" cy="{base - py * s:.1f}" r="2.3" fill="{INK}"/>')
    f.label(140, "A text element", 280)
    f.label(420, f"A path element ({len(pts)} points)", 280)
    f.save("figA-1_text_path.svg")
    return len(pts)


def figA_2():
    f = Fig(560, 290, WHITE)
    size, x0, top = 150, 170, 26
    up, down = line_box(BOLD)
    cap = cap_height(BOLD)
    base = top + up * size
    bottom = base + down * size
    x, advs = x0, []
    lines = []
    for ch in "Agi":
        w = width(ch, size, BOLD)
        advs.append(round(width(ch, 1000, BOLD)))
        d, _, _ = glyph(BOLD, ch)
        s = size / ttf(BOLD)["head"].unitsPerEm
        for ex in ([x, x + w] if ch == "A" else [x + w]):
            lines.append(f'<line x1="{ex:.1f}" y1="{top}" x2="{ex:.1f}" y2="{bottom:.1f}" stroke="{GRAY}" stroke-dasharray="4 3"/>')
        f.add(f'<path data-art="1" transform="translate({x:.1f} {base:.1f}) scale({s} {-s})" d="{d}" fill="{INK}"/>')
        f.label(x + w / 2, str(advs[-1]), bottom + 26, fill=GRAY)
        x += w
    f.parts += lines
    for y, label, dy in [(top, f"Top {round(up * 1000)}", 6), (base - cap * size, f"Cap height {round(cap * 1000)}", 6),
                         (base, "Baseline 0", 6), (bottom, f"Bottom −{round(down * 1000)}", 6)]:
        main = label.startswith("Base")
        f.add(f'<line x1="{x0 - 8}" y1="{y:.1f}" x2="{x + 8:.1f}" y2="{y:.1f}" stroke="{INK if main else GRAY}" stroke-width="{1.8 if main else 1}"/>')
        f.label(x0 - 16, label, y + dy, fill=INK if main else GRAY, anchor="end")
    f.label(x0 - 16, "Advance width", bottom + 26, fill=GRAY, anchor="end")
    f.save("figA-2_metrics.svg")
    return up, down, cap, advs, bounds(BOLD, "g")[1]


def figA_3():
    f = Fig(560, 190, WHITE)
    size = 64
    y1 = round(line_box(BOLD)[0] * size)
    f.defs.append('<clipPath id="c1"><rect x="30" y="24" width="230" height="110"/></clipPath><clipPath id="c2"><rect x="300" y="24" width="230" height="110"/></clipPath>')
    for x, clip, y, label in ((30, "c1", 0, 'Bad: y="0"'), (300, "c2", y1, f'Fixed: y="{y1}"')):
        f.add(f'<rect x="{x}" y="24" width="230" height="110" fill="none" stroke="{GRAY}"/><g clip-path="url(#{clip})">'
              f'<g transform="translate({x + 16} 24)">{text(0, y, "Agility", size, SANS, anchor="start", weight=700)}</g></g>')
        f.label(x + 115, label, 170)
    f.save("figA-3_baseline_bad.svg")
    return y1


def figA_4():
    f = Fig(560, 246, WHITE)
    for i, fam in enumerate([SANS, SERIF, "No Such Font"]):
        y = 34 + i * 76
        f.add(text(20, y, f'font-family="{fam}"', 18, MONO, GRAY, "start"))
        f.add(f'<text x="20" y="{y + 42}" font-family="{fam}" font-size="34" fill="{INK}">Letters are shapes. Ag 123</text>')
    f.save("figA-4_fallback.svg")


CODE_FIGURES = {"outlined.svg": "fig1-3_outlined.svg", "stacked.svg": "fig3-1_stacked.svg", "inline.svg": "fig4-2_inline.svg",
                "gradient.svg": "fig5-1_gradient.svg", "pattern.svg": "fig6-1_pattern.svg", "shadow.svg": "fig7-1_shadow.svg",
                "extrude.svg": "fig8-1_extrude.svg", "neon.svg": "fig9-1_neon.svg", "misprint.svg": "fig10-1_misprint.svg",
                "arch.svg": "fig11-1_arch.svg", "filled.svg": "fig12-1_filled.svg", "panel.svg": "fig13-1_panel.svg",
                "glass.svg": "fig14-1_glass.svg", "finished.svg": "fig17-2_finished.svg"}

if __name__ == "__main__":
    for src, out in CODE_FIGURES.items():
        code_figure(src, out)
    for name, fn in list(globals().items()):
        if re.match(r"fig(\d+|A)_\d+$", name):
            r = fn()
            if r is not None:
                print("  ", name, r)
