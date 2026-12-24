---
name: text-effects-by-mood
description: Make or fix text effects (outlined letters, stacked outlines, hollow letters, inlines, gradients, patterns, shadows, extrusion, neon, off-register print, text on a curve, pictures made of letters) for headlines, posters, logos, and banners as SVG, along with backgrounds, frames, see-through panels, and color, starting from mood words such as "lively," "elegant," "retro," "neon," or "heavy." Translates the mood into a layer table and knob values, writes the SVG, and checks it against the rules.
---

# Text Effects by Mood (SVG)

Lookup tables from the book "Text Effects with AI and SVG" (Bella Facude, Time & Compound Lab): from mood words to SVG recipes. "Chapter 3" and so on in these files are chapters of that book.

## The three ideas that matter most

1. Any text effect is the same letters stacked in layers of fills and strokes. In SVG, write the letters once as a `<text>` inside `<defs>`, then stack layers with `<use>`, **bottom layer first**. A stroke is half inside the letter's edge and half outside, so a stroke under the fill becomes an outline. The visible width of an outline is the difference between half-strokes.
2. People see decorated letters as things made of something: a sticker, a sign, a glowing tube, a printed sheet. The mood comes from the thing. So a mood word can be translated into numbers for the four knobs on a layer: stroke width, paint, offset, and blur.
3. The person asking decides the mood. Your job is to translate it into a layer table and numbers, write the code by the rules, and report what you changed as a table.

## Steps

1. **Fill in the prompt template** (`workflow.md`). If the mood, size, background, or direction of light is missing, ask before you make anything. Unless there is a reason, light comes from the upper left.
2. **Choose the font.** The font is the bottom-most mood. If none is named, pick one web font that suits the mood from the font table in `impressions.md`. Don't fall back on the usual bold sans. Match the thickness of the letters to the effect: heavy for patterns, photos, and inlines; thin for neon.
3. **Look up the mood** in `impressions.md` to get the recipe chapter and the first knob. If the word isn't there, decide which way to move on which of the six scales.
4. **Read the recipe** in `recipes.md` (layer table and mood knobs), and start from the sample in `svg/`. The numbers are for the font size in that sample (check its `font-size`; most are 110 to 120). At another size, scale strokes, offsets, and blurs by the same ratio. "Blur" is SVG's `stdDeviation`; for CSS `text-shadow`, double it.
5. **Combine at most three effects**: one main effect and up to two supporting ones. If you can't name the piece in three, it has too many.
6. **Send back** a layer table (bottom first) and the complete SVG. If one HTML page holds two or more SVGs, give each its own `id` names (`w`, `fill`, `blur`). An `id` is shared across the whole page, so a repeated name makes the second picture show the first one's letters or colors.
7. **Check it** ("Read What Comes Back" in `workflow.md`): do the visible outline widths follow the intended steps, do outlines alternate light and dark (neighbors at least 50 apart in lightness), does the light come from one direction, is the depth or shift too large, are stroke corners round (`stroke-linejoin="round"`), and is it readable in grayscale, with color-blind vision, and small?
8. **When correcting**, use knob words, not mood words ("Correct in Knob Words" in `workflow.md`). Note each change as one row of the layer table.

## Files

- [impressions.md](impressions.md): mood word (alphabetical), recipe chapter, first knob to turn. The six scales. Fonts by mood.
- [recipes.md](recipes.md): twelve recipes with mood, layer table, sample SVG, and mood knobs.
- [workflow.md](workflow.md): how to choose, what to remove, the prompt template, how to read what comes back, how to correct it.
- `svg/`: the samples. They load fonts from Google Fonts with `@import`, so without a network connection the letters look different. When you put the SVG directly in an HTML page, load the font with a `<link>` in `<head>`.
