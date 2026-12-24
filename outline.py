# outline.py: turn a word into an SVG path (outlines)
# Usage (font file, word, size, x, y):
#  python outline.py font.ttf JUICY 120 220 132 middle
# Leave out "middle" if x is the left end of the word.
import sys
import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen


def word_path(font_file, word, size, x, y, middle):
    blob = hb.Blob.from_file_path(font_file)
    font = hb.Font(hb.Face(blob))
    # Scale from font units to the picture
    s = size / font.face.upem
    buf = hb.Buffer()
    buf.add_str(word)
    buf.guess_segment_properties()
    # Pick the glyphs and apply kerning
    hb.shape(font, buf)
    pos = buf.glyph_positions
    if middle:
        x -= sum(p.x_advance for p in pos) * s / 2
    pen = SVGPathPen(None, ntos=lambda v: f"{v:.2f}")
    for info, p in zip(buf.glyph_infos, pos):
        # Flip top to bottom, then place at (x, y)
        flip = (s, 0, 0, -s, x + p.x_offset * s, y)
        font.draw_glyph_with_pen(
            info.codepoint, TransformPen(pen, flip))
        # The next letter starts one advance over
        x += p.x_advance * s
    return pen.getCommands()


if __name__ == "__main__":
    font_file, word = sys.argv[1], sys.argv[2]
    size, x, y = (float(v) for v in sys.argv[3:6])
    middle = "middle" in sys.argv[6:]
    d = word_path(font_file, word, size, x, y, middle)
    print(f'<path id="w" d="{d}"/>')
