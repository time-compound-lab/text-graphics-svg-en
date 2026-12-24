# Code for *Text Effects with AI and SVG*

Typography Recipes by Mood for Graphic Design: Outlines, Gradients, Shadows, 3D, and Neon

All the code from *Text Effects with AI and SVG* by Bella Facude (Time & Compound Lab).

## Get the code

- Click the green **Code** button, then **Download ZIP**.
- Or with git: `git clone https://github.com/time-compound-lab/text-graphics-svg-en.git`

## Run it

Requirements: To open an SVG in a browser, nothing (the fonts load from Google Fonts, so you need to be online). To redraw all the figures, you need Python 3.9 or later, fontTools and uharfbuzz (`pip install fonttools uharfbuzz`; only `outline.py` needs uharfbuzz), and the font files. `python get_fonts.py` downloads them. Tested with Python 3.12 and fontTools 4.68. Install the fonts on your computer; `figures.py` finds them with fontconfig's `fc-match`. If you don't have `fc-match` (on Windows, for example), it uses the font files in the same folder as `figures.py`.

Example:

```
python get_fonts.py   # download the fonts
python figures.py   # draw every figure in the book into images/
```

## Layout

The shortest code from each chapter (`outlined.svg`, `stacked.svg`, and so on), the program that draws the figures (`figures.py`), and `outline.py` are at the top level. `ai/` holds the prompts and the HTML that came back: the four "Summer" headlines from the Introduction (`summer_1` to `summer_4`) and the round trip in Chapter 18 (`more_1` to `more_3`). Two of those pages finish drawing with a script; the files ending in `_drawn.html` are what the browser ended up with. `skill/text-effects-by-mood/` is the skill from Appendix F. Put the folder where your AI keeps its skills, or attach the files.

## License

MIT. Copy it, change it, use it.
