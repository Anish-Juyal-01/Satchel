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

## Blinds
> The next photo arrives in thin strips, like blinds turning; travel, destinations, large photo sliders
- **Seen as:** Elementis: Asia to the Americas, full screen, with numbered thumbnails at the bottom right.
- **Timing:** about 650ms, starting at the bottom edge, about 30 strips. The old title leaves upward first and the new one rises letter by letter, all settled by about 800ms (seen)
- **Why:** both photos stay readable the whole way through, and a slow zoom inside each photo makes it feel like film.
- **Build:** cut the new photo into strips that each open with `clip-path` from their lower edge, a few milliseconds apart from bottom to top. Do not use `scaleY`, which squashes the photo.
- **Avoid when:** it plays by itself every few seconds. Let people choose with the thumbnails.
- **Source:** R18

## Curved reveal
> The first picture rolls down over the page with a soft curved edge; opening screens, textiles, leather, craft
- **Seen as:** Primeasia, a tannery: two dots swirl and land as the dots of the logo, then a dark leather picture falls in like a hide, a bit stretched, and flattens out. The headline comes after.
- **Timing:** about 600ms to cover most of the screen, another 500ms for the last corner to settle, then the headline over about 450ms (seen)
- **Why:** the curve is what makes it feel like material. A straight edge would be an ordinary wipe.
- **Build:** `clip-path: path()` with the same number of points at start and end, so it can animate. It counts in pixels, so write it from the element's size. Skip the stretched picture; the curve does most of the work.
- **Avoid when:** it plays on every page. Once per visit.
- **Source:** R18

## Glass shatter
> The screen cracks from the click and the pieces fall away; juices, games, launches, bold offers
- **Seen as:** a juice brand's photo bursting into shards, with a whole fruit rolling out.
- **Why:** the most violent change in the library. The fruit coming out gives it a reason.
- **Build:** cut the picture into 40-80 triangles around the click point and throw them with rotation, on a canvas (amounts are a guess).
- **Avoid when:** the brand is calm, or it could look like an error on a page where people pay.
- **Source:** R25, R21

## Torn paper
> The picture rips across and shows another one underneath; music, street fashion, zines, two sides of a person
- **Seen as:** Ruckus: a man in a racing jacket is torn open across the middle, and a red and blue mechanical butterfly shows through.
- **Timing:** about 200ms to tear most of the way (seen)
- **Build:** two pictures and a mask with a rough edge. The white paper rim along the tear is what sells it.
- **Source:** R26

## Ring burst intro
> A ring of light tightens, bursts into dust, and the dust settles as the hero; software, data, infrastructure
- **Seen as:** Antimetal: a thin dotted ring shrinks to a point, explodes, and the pieces become the globe and orbits behind "Handle everything that happens after you deploy".
- **Timing:** about 900ms from burst to settled. The headline is already arriving about 450ms in (seen)
- **Why:** the loading moment and the hero are one thing, and the text does not wait for the show to end.
- **Build:** the points from Particle shape in worlds.md, with a ring as the first shape.
- **Source:** R18
