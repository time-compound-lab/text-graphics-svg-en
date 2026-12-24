# Recipes

Numbers are for the font size in the sample SVG (most are 110 to 120). At other sizes, scale strokes, offsets, and blurs with the font size (keep the outermost stroke within 30% of the font size).

## Chapter 3: Lively: Outlines and Stacked Outlines

**Mood**: lively, energetic, readable from a distance.

**Sample**: `svg/stacked.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Color, stroke width |
| --- | --- |
| 1 Outer outline | Navy. Fill + stroke 36 |
| 2 Middle outline | White. Fill + stroke 24 |
| 3 Inner outline | Red. Fill + stroke 12 |
| 4 Fill | Yellow |

### Mood Knobs

The mood of stacked outlines depends on the number of outlines, the steps in their widths, and the order of light and dark.

- **Number of outlines**: one gives clear, readable letters. Three gives lively carnival lettering (where it breaks: line up four or five thin outlines, and the word gets noisy and cheap).
- **Steps in width**: even steps look tidy. Thicker toward the outside looks solid and carries a long way (where it breaks: when the outermost stroke passes 30 percent of the font size, letters turn into lumps; the holes start to close well before that).
- **Order of light and dark**: the more strictly it alternates and the bigger the differences, the crisper and more energetic the word (where it breaks: when neighbors are less than 50 apart, the outlines melt together and look muddy).
- **Outermost color**: white is light and cute, like a sticker. Navy tightens the word up (where it breaks: a white outer outline with no shadow melts into a light background).
- **Letter spacing**: stack on the whole word, and you get a single sign. Stack letter by letter and tighten, and you get energy (where it breaks: with a halfway overlap, the letters look chipped).

When you ask a person or an AI for this mood, give the mood word and add the numbers for the knobs.

> I want a lively headline. Use stacked outlines. Visible widths, from the inside out: red 6, white 6, navy 6 (at font size 120). Order the outlines so that light and dark alternate. Round the stroke corners.

If you ask only for "something lively," the number of outlines, their widths, and the order of the colors are all left to whoever does the work. Give even one number, and they have something to hold to.

## Chapter 4: Light and Elegant: Hollow Letters and Inlines

**Mood**: hollow letters are light, clean, and elegant. Inlines are nostalgic and carefully made, like the lettering on an old sign.

**Sample**: `svg/inline.svg`

### Layer Table (bottom first)

**The Layer Table for Hollow Letters**

| Layer (bottom first) | Color, stroke width |
| --- | --- |
| 1 Edge line | Navy. No fill, stroke 4 |

**The Layer Table for an Inline**

| Layer (bottom first) | Color, stroke width |
| --- | --- |
| 1 Fill | Red |
| 2 Streak of light | White. Stroke 10 (inside the letters only) |
| 3 Edge band | Red. Stroke 6 (inside the letters only) |

### Mood Knobs

- **Stroke width of hollow letters**: the thinner, the more delicate and elegant. A thick stroke has force even when the letters are hollow (where it breaks: when the stroke width reaches the thickness of a stem, the letters fill up and turn back into a mass).
- **Depth of the line (inline)**: near the edge, the letters are crisp. Near the center, the skeleton of the letters stands out (where it breaks: deeper than a third of a stem's thickness, the line breaks up in the thin parts).
- **Number of lines**: a double line gives you classic, carefully made letters (where it breaks: if the cutting line isn't the color of the background, it looks painted on, not cut out).
- **What goes underneath**: a shifted fill makes a retro print (Chapter 10) (where it breaks: right on a photo, the thin lines get lost).

Here are two examples of how to ask.

> I want an elegant, light headline. Font: Yeseva One from Google Fonts, made hollow. The stroke width should be about 3% of the font size (4 for size 120). If you use it small, drop the hollow letters and use one plain outline instead.

> I want lettering like a nostalgic old sign. Heavy red letters in Shrikhand from Google Fonts, with one inline. The white line sits 3 in from the edge and is 2 wide (at font size 120). Put a navy outline underneath.

## Chapter 5: Glossy: Gradients

**Mood**: glossy, plump. Add more stops, and you get a luxurious metal surface.

**Sample**: `svg/gradient.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Contents, stroke width |
| --- | --- |
| 1 Outer outline | Navy. Fill + stroke 30 |
| 2 Inner outline | Gradient, red at the top to yellow at the bottom (opposite to the fill). Fill + stroke 16 |
| 3 Fill | Gradient, yellow at the top to red at the bottom |

### Mood Knobs

- **Direction**: vertical, with light at the top, gives a rounded surface lit from above. Horizontal gives speed. Diagonal gives movement (where it breaks: when the light in the gradient and the light in a shadow or extrusion come from opposite directions, the word looks "off," and viewers can't say why; see Chapter 7).
- **Distance between stops**: far apart is smooth and soft. Two in the same place make a bold two-color split (where it breaks: with the stops at the edges of the text's box, the whole word is mixed colors and looks vague).
- **Number of stops**: four stops that combine a split with smooth blending make polished metal. It looks luxurious.
- **Direction of the outline**: opposite to the fill, the tops and feet of the letters stay crisp (where it breaks: with the outline and the fill in the same direction, the border disappears, and the letters turn into fat lumps).

Here are two examples of how to ask.

> I want a glossy headline in Lilita One from Google Fonts. The fill is a vertical gradient, yellow at the top and red at the bottom. Put the stops near the top and bottom of the letters (0.2 and 0.8). Run the inner outline's gradient in the opposite direction, and add one navy outline outside it. The border between outline and fill should still show in grayscale.

> I want it to look luxurious. Font: Abril Fatface from Google Fonts. The fill is a metal gradient with four stops: light gold at the top of the capitals (0.27), a jump from dark gold to light gold in the middle (0.5), and dark gold at the bottom of the capitals (0.78). The light comes from above.

If you ask only for "a gradient," the direction and the stops are left to whoever does the work. SVG's own default is a horizontal flow, from the left edge of the text's box to the right edge, which has nothing to do with where the light is. Spell out the direction and the positions of the stops.

## Chapter 6: Playful: Patterns and Pictures

**Mood**: playful, lively, made of something you could touch. A pattern gives letters a role to play. A photo turns the word and the scene into one thing.

**Sample**: `svg/pattern.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Contents, stroke width |
| --- | --- |
| 1 Outer outline | Navy. Fill + stroke 20 |
| 2 Inner outline | White. Fill + stroke 8 |
| 3 Fill | Diagonal stripes (red bands on yellow; tile 12, band 6, 45 degrees) |

### Mood Knobs

- **Kind of pattern**: diagonal stripes suggest a carnival or a warning, polka dots are pop and childlike, and checks suggest a racing flag or a picnic. (Where it breaks: a pattern that doesn't fit the meaning of the word puts the letters in the wrong role.)
- **Band width (or dot diameter)**: at about one-tenth of the font size, a pattern looks like a pattern. (Where it breaks: above one-quarter, the letters split; below one-twentieth, the pattern blends into one color.)
- **Difference in lightness between the pattern's two colors**: the bigger the difference, the more it catches the eye. (Where it breaks: the letter edges get lost in the pattern. Make the outline thicker.)
- **Where the pattern goes**: on the faces, it is lively. On the outline, it calls for attention while the faces stay quiet. (Where it breaks: put it on both, and nobody can tell where the letters are.)

Here is an example of how to ask for it.

> I want a playful summer headline. Fill the letters with diagonal stripes, red on yellow. Make each band one-tenth of the font size. Don't restart the stripes for each letter: lay one sheet of stripes over the whole drawing and let it show through the letter shapes. Add two outlines outside, white and then navy.

If you're filling with a photo, always add the name of a thick font, as in "Set it in Titan One, which has thick stems." In thin letters, nobody can tell what the photo shows.

## Chapter 7: Floating: Shadows

**Mood**: floating, pressable, the thing to read first. Drop the shadow inside instead, and the letters look sunken and carved.

**Sample**: `svg/shadow.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Contents, stroke width |
| --- | --- |
| 1 Shadow | Black. Fill + stroke 18. Shifted 8 right and 8 down, blur 4, opacity 0.45 |
| 2 Outline | Navy. Fill + stroke 18, then strokes 16 and 10 to close the holes |
| 3 Fill | Yellow |

### Mood Knobs

- **Blur**: small keeps the letters close to the background, like a button you can press. Large makes them float high. (Where it breaks: if the blur doesn't have enough area to be drawn in, the left and right ends of the shadow are cut off in a straight line.)
- **Offset**: small is restrained, large is high. (Where it breaks: past the thickness of the letters, the shadow looks like a second word.)
- **Strength (opacity)**: faint is quiet and elegant. Strong is the crisp shadow of an old painted sign. (Where it breaks: solid black stands out more than the letters.)
- **Kind of shadow**: a hard shadow is paper cut out and mounted. A long shadow is low light. A shadow on the floor is an object standing there.
- **Where it falls**: outside, the letters float; inside, they sink. (Where it breaks: with light from two directions, the piece looks cheap and nobody can say why.)

Here is an example of how to ask for it.

> I want the headline to float slightly above the paper. Make the shadow from a mass as fat as the outermost outline. Shift it 8 right and 8 down, blur 4, black at opacity 0.45 (for a font size of 120). Light comes from the upper left. If there is a gradient, make the upper left the bright end.

## Chapter 8: Heavy and Solid: Extrusion and Shading

**Mood**: heavy, solid, something you could pick up. A sign, a set of wooden blocks, a bar of gold.

**Sample**: `svg/extrude.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Contents, stroke width |
| --- | --- |
| 1 Extrusion | 6 copies, each 2 more to the right and down (2 to 12). Dark brown at the back to light brown at the front. Fill + stroke 4 |
| 2 Face | Yellow |

### Mood Knobs

- **Depth**: the deeper it is, the more impact and weight. (Where it breaks: well past one-eighth of the font size, the side buries the letter shapes.)
- **Direction of the shading**: darker at the back brings the letters forward. (Where it breaks: one color looks like a fat shadow, and darker at the front can look like a carved hole.)
- **Step and number of copies**: a larger step gives the layered look of stacked boards. (Where it breaks: when the step exceeds the amount the stroke adds, stair steps show along the edge of the side. Do it only if you want them.)
- **Outline around the extrusion**: lay a navy bundle under the brown one, and you get a single mass, like a comic-book sound effect.

Here is an example of how to ask for it.

> I want a heavy, solid headline. Extrude it to the lower right: 6 copies, each shifted 2 more, fill + stroke 4 (for a font size of 120; the depth of 12 is within one-eighth of the font size, which is 15). Shade the side from light brown at the front to dark brown at the back. Light comes from the upper left.

## Chapter 9: Night, Something Special: Neon

**Mood**: night, city, special, excitement. The letters themselves become the light source.

**Sample**: `svg/neon.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Contents, stroke width |
| --- | --- |
| Background | Night navy |
| 1 Far glow | Light blue. Fill + stroke 6, blur 10 |
| 2 Near glow | Light blue. Fill + stroke 3, blur 3 |
| 3 Tube | Light blue that is almost white. Fill only (a thin font) |

### Mood Knobs

- **Color of the glow**: light blue is cold, a city at night. Pink is sweet and playful.
- **Far glow**: the wider it is, the more the air around the word fills with light (where it breaks: with the near glow alone, you get soft-edged letters instead of light).
- **Whiteness of the core**: the closer to white, the brighter it looks, until the color washes out (where it breaks: leave the core in the glow's color, and you get a light blue fog).
- **Where the light is**: put it behind the letters as a halo, and you have a prize or a game title (where it breaks: on a light background, it looks like blur or a stain, not light).
- **A letter left dark**: let just one letter go out, and a story begins.

Here is one way to ask for it.

> I want a headline for a special night event. The background is night navy. Neon in three layers: a far glow (light blue, fill + stroke 6, blur 10), a near glow (light blue, fill + stroke 3, blur 3), and a tube in a light blue that is almost white. These numbers are for font size 120. Use a thin font with rounded ends, Varela Round from Google Fonts. Don't shift the glow layers.

If the background has to stay light, don't ask for neon. Go with the outlined letters in Chapter 3 or the shadows in Chapter 7.

## Chapter 10: Old: Print That Slipped

**Mood**: old, handmade, a time and a story. The glitch is the exception: letters on a broken screen.

**Sample**: `svg/misprint.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Contents, stroke width |
| --- | --- |
| 1 Plate 1 | Light blue fill. Shifted 4 left and 3 up. Multiply |
| 2 Plate 2 | Pink fill. Shifted 4 right and 3 down. Multiply |

### Mood Knobs

- **Size of the shift**: enough to look deliberate, and you get the feel of print (where it breaks: too little looks like a printing error, and more than half a stem looks like two words).
- **Way of stacking**: multiply gives you ink on paper. On a dark background, use screen (where it breaks: stacked normally, it looks like a colored shadow gone wrong).
- **Holes in worn letters**: an old rubber stamp, used for years (where it breaks: past about 20 percent of the letters' area, they crumble like sand).
- **Kind of breaking**: slipped plates are old print, a slice is a blade, a glitch is a bad screen (where it breaks: put two or more on the same word, and it stops being a word).

Here is one way to ask for it.

> I want a headline that looks like old printed matter. Two fills, light blue and pink, shifted 4 left and 3 up, and 4 right and 3 down (for font size 120), stacked with multiply. The font is Alfa Slab One from Google Fonts. The background is light cream. No outline and no shadow.

Ask only for something "retro," and you leave it to the other side to decide among slipped plates, wear, and slices, and how many of them to use. Say that you want one kind of breaking, and say which.

## Chapter 11: Remembered by Shape: Text on a Path

**Mood**: remembered by its shape, signs, badges. Fun on a wave, fast on a slant.

**Sample**: `svg/arch.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Contents, stroke width |
| --- | --- |
| 1 Outer outline | Navy. Fill + stroke 14 |
| 2 Inner outline | White. Fill + stroke 7 |
| 3 Fill | Red |
| Path | An arc of radius 260. The text is centered on it |

### Mood Knobs

- **Shape of the path**: an arch is a storefront or a school crest. A circle is a badge or a stamp. A wave is a fun, joking voice (where it breaks: past one and a half cycles, the words look seasick).
- **Radius of the curve**: the gentler, the calmer (where it breaks: on a smile, the tops of the letters collide. Keep the radius at least 3 times the font size, and add letter spacing of about 15 percent of the font size as well).
- **Receding**: the letters go off into the distance and add depth (where it breaks: if you don't thin the outlines, they swallow the far letters).
- **Angle of the slant**: speed, leaning into a run (where it breaks: past 20 degrees, the letters look stretched sideways).

Here is one way to ask for it.

> I want a headline that people remember by its shape, like a storefront sign. Set the text (font size 50) on an arch of radius 260, centered on the path. Two outlines: white inside, navy outside. Make the path comfortably longer than the text, and check that the first and last letters haven't disappeared.

## Chapter 12: A Double Take: Pictures Made of Letters

**Mood**: playful, clever, makes people stop. A picture from far away, letters up close.

**Sample**: `svg/filled.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Contents, stroke width |
| --- | --- |
| 1 Outline | Navy. Fill + stroke 8 |
| 2 Fill | A small "ha" tile (yellow letters on navy; tile 20×28, font size 12) |

### Mood Knobs

- **Size of the filling letters**: at 1/10 to 1/20 of the outer letters, people can read both the shape and the words (where it breaks: too big, and the outer shape is lost).
- **Shape and meaning**: when the shape says what the words say, the movement of the reader's eye becomes the message (where it breaks: an unrelated shape is just hard to read).
- **The density staircase**: the more steps, the closer to a photograph's shading (where it breaks: forget the proportions of a cell, and a circle becomes an egg).

Here is one way to ask for it.

> I want a headline that makes people look twice. Fill the shape of a big "LOL" with a small "ha," repeated. Make the small letters about 1/16 the size of the big ones, and shift every other row by half a step, like bricks. Put a navy outline around the big letters.

## Chapter 13: Setting the Scene: Backgrounds and Frames

**Mood**: announcing, setting apart, making it official. The letters get a place to be.

**Sample**: `svg/panel.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Contents, stroke width |
| --- | --- |
| 1 Panel | Navy. 340×130, corner radius 14 |
| 2 Inner line | White. Stroke 3. 8 in from the edge of the panel, corner radius 6 |
| 3 Letters | White fill |

### Mood Knobs

- **Padding**: tight is rushed and cheap, roomy is quiet and expensive (it breaks when the padding above and below drops to about a tenth of the font size: the letters seem to touch the edge of the panel).
- **Corner radius**: small is stiff, large is friendly (the limit: on a wide panel, at half the panel's height the two ends become half circles. In SVG, a larger `rx` squashes the ends into ovals, so stop at half the height. In CSS, `border-radius` keeps the half circles however large you make it).
- **Inner line**: add one, and the panel looks more like an official sign (it breaks when the line gets too close to the letters and starts to look like part of them).
- **Difference in lightness within the background**: large is lively, small is calm (it breaks when it gets near the difference between the letters and the background: the letters get buried).
- **Shape of the frame**: a ribbon for a celebration, a speech bubble for a voice, a double frame for a certificate.

Here is an example of how to ask for it.

> I want a wall sign. A navy panel (corner radius 14) with a white inner line (stroke 3, 8 in from the edge, corner radius 6) and white letters. Font size 64. Padding: about half the font size above and below the capitals, and about 1.5 times that on the left and right. Plain background.

## Chapter 14: Blending In: Transparency and Color

**Mood**: cool, deep, all of a piece. The letters and the background share the same air.

**Sample**: `svg/glass.svg`

### Layer Table (bottom first)

| Layer (bottom first) | Contents, stroke width |
| --- | --- |
| Background | Gradient from light blue at the top to navy at the bottom, and a yellow disk |
| 1 Panel | White. 272×124, corner radius 12, opacity 0.75 |
| 2 Letters | Navy fill (solid, not see-through) |

### Mood Knobs

- **Opacity of the panel**: lower is light and cool, higher is clear and firm (it breaks at around 0.3: the background's shapes get in the way of the letters).
- **Color of the panel**: white is daytime air; dark is night, or the captions on a movie.
- **Vividness of the background**: toned down is quiet, turned up is energetic (it breaks when background, surface, and letters are all vivid: nobody is the star).
- **Area of the accent**: the smaller it is against quiet colors, the more it stands out (it breaks when you spread it: it stops being an accent and becomes a second background).

Here is an example of how to ask for it.

> I want an announcement that feels cool and fresh. The background is a photo of the sky. Lay a white panel over it (opacity 0.75, corner radius 12) and put navy letters on the panel. Only the panel is see-through; keep the letters solid. Use a vivid color in one place only. The contrast ratio between the letters and the panel must be at least 4.5, even over the darkest part of the photo.

## Color Codes

These are the color names in the layer tables and the codes you write in `fill` or `stroke`. Lightness is the number you get when you turn the color into grayscale, where 0 is black and 255 is white (Chapter 3). Keep outlines that touch each other at least 50 apart. For shadows, the listings use pure black, `#000000`.

| Color | Code | Lightness |
| --- | --- | --- |
| White | `#ffffff` | 255 |
| Cream | `#fff6e0` | 246 |
| Yellow | `#ffd23f` | 207 |
| Pale yellow | `#ffecb0` | 235 |
| Orange | `#ff9f1c` | 173 |
| Red | `#e63946` | 110 |
| Green | `#2a9d8f` | 121 |
| Dark green | `#0b3d38` | 45 |
| Navy | `#1d3557` | 50 |
| Dark navy | `#0b1a2e` | 24 |
| Night navy | `#14213d` | 32 |
| Dark blue-gray | `#3a5a6a` | 82 |
| Black | `#1a1a1a` | 26 |
| Light brown | `#c27600` | 127 |
| Dark brown | `#5a3300` | 57 |
| Tan | `#c9b48a` | 181 |

The next colors appear only in special places. The golds are in the order of the stops in Chapter 5's metallic gradient. "Glow" marks the neon colors of Chapter 9. "Plate" marks the light blue and the pink of the slipped print and the glitch in Chapter 10. That light blue is also the sky in Figure 14-1.

| Color | Code | Lightness |
| --- | --- | --- |
| Light gold 1 | `#fff4c2` | 242 |
| Dark gold 1 | `#c88a00` | 141 |
| Light gold 2 | `#ffe27a` | 223 |
| Dark gold 2 | `#8a5a00` | 94 |
| Light blue (glow) | `#7df9ff` | 213 |
| Light blue, almost white (tube) | `#e8feff` | 248 |
| Pink (glow) | `#ff6ec7` | 164 |
| Pink, almost white (tube) | `#ffe8f6` | 240 |
| Light blue (plate) | `#3ddcf2` | 175 |
| Pink (plate) | `#f53d7d` | 123 |
