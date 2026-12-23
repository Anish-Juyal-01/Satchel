# Scene and page transitions

Keep page changes short; people came for the next page. Build notes are mine unless marked stated.

## Mask reveal
> Content wipes in from an edge instead of fading; images, headlines, section entrances
- **Timing:** about 550ms from the bottom edge up, caption just after (seen)
- **Why:** gives a real entrance where a fade only appears. The best default upgrade in this library.
- **Build:** `clip-path: inset(100% 0 0 0)` to `inset(0)`, with a strong ease-out.
- **For text:** each line rises from behind an invisible edge: a wrapper with `overflow: clip` and the line moving from `translateY(100%)`. Seen in three of the ten menus in R17.
- **Source:** R14, R7, R17

## Pixel wipe
> Squares fill the screen in a ragged wave, then clear to the next scene; tech, games, racing
- **Build:** a canvas grid with per-cell delay from position plus randomness. Also works as a still edge between sections.
- **Source:** R11

## Color flood
> Color pours out and becomes the next page's background; paint, drinks, cosmetics
- **Seen as:** a tipped paint can whose paint becomes the page.
- **Why:** best when the color comes from the product.
- **Source:** R9, R7 (liquid transition)

## Brushstroke wipe
> Each picture is painted over the last in strokes; travel, art, illustrated stories
- **Build:** a mask made of stroke shapes that sweep across, tied to scroll.
- **Source:** R9

## Grain dissolve
> One image crumbles into another through grain; before/after, human and machine
- **Seen as:** a woman's face becoming her robot twin on orange.
- **Build:** a noise texture with a moving threshold; both images must line up.
- **Source:** R9

## Shape sweep
> Colored shapes sweep across and uncover the next page; hides loading
- **Build:** 2-3 brand-colored panels a moment apart.
- **Source:** R7

## Shape morph
> One shape melts into another; logos, icon changes
- **Source:** R7

## Motion words
> Shared names for effects, for talking about direction; videos and briefs
- **Pop-in:** bounces into view. **Overshoot:** goes slightly past, then settles. **Burst:** lines shoot out on arrival. **Flip:** turns like a card. **Glitch:** breaks up briefly. **Impact shake:** the frame shakes on landing. **Motion trail:** fading copies follow. **Liquid motion:** shapes merge like drops.
- **On websites:** use overshoot freely on small things. Keep glitch and shake for video or games.
- **Source:** R7
