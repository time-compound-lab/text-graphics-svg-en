# Choose, Remove, Ask, Read, Correct

From Chapters 15, 16, and 18 of the book.

### 15.6 Choosing, on One Page

Here is the whole chapter in one table, ready to pin to the wall.

| Step | Question | What to decide |
| --- | --- | --- |
| 1 | What mood do I want? | Candidates for the main effect (table in Section 15.2, Appendix B) |
| 2 | How big will it be? | Scale strokes and offsets with the size. If it's small, use fewer layers |
| 3 | What will it sit on? | Busy: outlines or a panel (Chapter 13 and Chapter 14). Dark: glow. Light: shadow |
| 4 | Where does the light come from? | Make shadows, extrusions, and gradients agree |

### 16.3 What to Take Away First

When you notice you've added too much, take something away. But which layer goes first? I work in this order.

1. **The second member of the same family.** Patterns, gradients, and polka dots all belong to the paint family. A third outline and an inline both belong to the outline family. If two layers turn the same knob, cut them down to one. In Figure 16-1, that means keeping only one of the stripes, the polka dots, and the gradient outline.
2. **Effects that break.** Layers that alter the letter shapes, such as off-register print, worn print, and hollow letters, are the first to wreck the word when they meet other layers.
3. **Layers that spread around the letters.** That means a glow behind the word, or a second shadow. A glow has no direction, and a second shadow easily ends up pointing a different way from the first. Anything that is hard to match with the light of the other layers is a source of conflict.
4. **Protect the main effect to the end.** Take that away, and the piece loses its core.

Each time you remove something, step back and look at the whole. If it got better, see whether you can remove one more. If it now feels empty, put the last one back. Keep going back and forth until you settle at around three layers.

### 18.2 A Prompt Template

When I ask for a headline, I fill in the table below and hand it over. It is just the four decisions from Section 17.1 with a few more rows. The right-hand column is filled in for the headline in Chapter 17.

You don't have to fill in every row. Even with only the mood, the size, and the background, what comes back will be much closer to what you had in mind than if you had asked with a single mood word. Just remember that the other side fills in whatever you leave blank. We'll see that happen in Section 18.7.

| Line | What to write (the headline in Chapter 17) |
| --- | --- |
| Words | More Fun |
| Mood | fun, but not cheap. You want to pick it up |
| Size | a headline. Font size 76, in a 520×200 frame |
| Background | plain cream (with a frame or a see-through panel, add the padding and the opacity) |
| Light | from the upper left |
| Font | Lilita One from Google Fonts (choose from the table in Section 2.7) |
| Main effect | outlined letters. Visible widths, from the inside out: white 5, navy 6 |
| Supporting effects | a gradient fill, yellow at the top and red at the bottom (stops at 0.2 and 0.8). An extrusion toward the lower right (depth 8) |
| Rules | outlines alternate light and dark. Round the stroke corners. It must stay readable in grayscale and at small sizes |
| Send back | a layer table (bottom layer first) and one HTML file with SVG on top of HTML |

The last four rows matter most.

- **Name the main effect and the supporting effects.** If all you say is "fun," the other side has to start by choosing the effects. Give the names of recipes from Chapters 3 through 14, and they are much less likely to wander off. If you don't know which name you want, look up your mood word in the index in Appendix B.
- **Write down the rules.** The mistakes shown as bad examples in this book won't necessarily be avoided unless you say so. The order of light and dark outlines (Chapter 3), the direction of light (Chapter 7), the depth of an extrusion (Chapter 8): these are obvious to people who know them, and invisible to everyone else until someone says them.
- **Ask for a layer table.** If you get back only code or a picture, the reading in Section 18.4 gets harder. With a table, you can see at a glance which layer was made with what.

Put the sentence "Make a headline as SVG on top of HTML." at the top, write each row as a line, and you have a prompt in the same form as the "Summer" one in the Introduction. Those four pictures are this template, filled in four times.

### 18.4 Read What Comes Back

Even if the piece that comes back looks pretty good, don't say yes right away. I read it in this order.

1. **Take it apart into a layer table.** If there is no table, take it apart yourself, the way we did in Chapter 1. How many layers are there? Which one is the main effect? Can you name the combination in three effects or fewer (Chapter 16)? This is also the time to look for things you didn't ask for. In Figure 0-2 in the Introduction, all four headlines came back with only the layers I had asked for. But the one at the lower left also came with a few lines of script that squeeze the letters together when the word is too wide for the frame. I hadn't asked for that. The reply mentioned it, in a note below the code. If you like an extra, keep it. If you don't, say, "Take out the script that changes the letter spacing."
2. **Read it against the rules.** Do the visible widths of the outlines follow the steps you decided on, either even or thicker toward the outside (Chapter 3)? Does the lightness of the outlines alternate (Chapter 3)? Does the light come from one direction (Chapter 7)? Are the depth and the shifts too big (Chapters 7 and 8)? Are the stroke corners round (Chapter 1)?
3. **Run the three checks.** Grayscale, color vision, and small (Chapter 16).
4. **Look at the mood last.** Step back and see whether it sounds like the mood word you asked for.

There is a reason the mood comes last. A broken rule makes people feel that something is "kind of cheap" or "kind of off" (the piece lit from two directions in Chapter 7 is an example). Unless you fix the rules first, you can't tell why the mood is off: is it the choice of effects, or a broken rule?

### 18.5 Correct It in the Language of Knobs

When you have read it and found something to fix, you correct it. The most important thing here is **not to correct with mood words**.

Say "more elegant," and the other side again receives a word with a wide range, and has to choose all over again whether to add something or take something away. It might get better. Something else might change, too. If what you want to fix is the width of an outline, talk about the width of the outline.

| What you feel | How to correct it |
| --- | --- |
| Too noisy | Cut one layer. Start with a second effect from the same family (Chapter 16) |
| Looks cheap | Make all the light come from one direction. Alternate light and dark outlines (Chapters 7 and 3) |
| Too heavy | Halve the depth of the extrusion. Make the outer outline thinner (Chapters 8 and 3) |
| Looks blurry | Add one outline. Check the glow layers (Chapters 3 and 9) |
| Hard to read | Scale the stroke widths with the font size. If it is small, use fewer layers (Chapter 15) |
| Melts into the background | One light outline and one dark one (Chapter 15) |

Each time you correct something, write down what changed as one row of the layer table. Then, whether it got better or worse, you can always go back one step. It is the "cut, then put back" of Chapter 16, done by two.
