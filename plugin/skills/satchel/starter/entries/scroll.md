# Scroll effects

Tie progress to normal scrolling (`animation-timeline: scroll()` or ScrollTrigger if installed). Never take over the wheel. Build notes are mine unless marked stated.

## Scroll comic
> Each scroll draws the next panel of a story; brand history, launches, spirits, films
- **Seen as:** Santioni Spirits: ink drawings on white, one muted gold, captions in thin boxes.
- **Why:** it reads like a story and not a sales page.
- **Source:** R1

## Exploded view
> Product comes apart as you scroll, then snaps back together; hardware, watches, anything with craft inside
- **Seen as:** a watch on near-black with small labels on each part and the headline "Every part, on show".
- **Build:** a 3D model with parts moved along one axis, or a pre-rendered image sequence, which is easier and more predictable.
- **Source:** R3

## Product spin
> The product turns as you scroll and text sits around it; single-product pages
- **Seen as:** oryzo.ai's cork coaster; a serum box that turns to show its back label; a 3D character in a portfolio hero.
- **Why:** the box flip is the best use: turning it answers a question (what is in it?).
- **Source:** R6, R9, R15

## Flavor spin
> One scroll spins the bottle, swaps the label and recolors the whole page; drinks, sauces, cosmetics, any product with variants
- **Seen as:** a hot sauce going mild yellow, hot orange, reaper dark red, with the heat number changing.
- **Build:** page colors as CSS variables that transition together; swap the label while it faces away.
- **Touch:** works well as a swipe.
- **Source:** R3, R7 (liquid version between drink flavors)

## Letter portal
> Scroll into one letter of the headline and the site is inside it; travel, film, big one-word names
- **Seen as:** "OUTSIDE" filled with a landscape.
- **Build:** pin the section and scale the text mask from the chosen letter's center. Use SVG so it stays sharp.
- **Source:** R3

## Layered image reveal
> Each image opens up inside the last one; editorial, fashion, studios
- **Build:** stacked images with a growing `clip-path`; mask shapes taken from the picture look better than circles.
- **Source:** R4, R7 (mask transition)

## Pull-back reveal
> Starts close on one glowing thing, then the camera pulls back to show where it is; premium launches, perfume, spaces
- **Seen as:** Casa di Solare: a sun that turns out to sit inside a desert temple.
- **Source:** R1

## Stacking sections
> Next section slides over while the old one shrinks; almost any landing page
- **Why:** cheap, reliable, and works on phones.
- **Build:** `position: sticky; top: 0` on each section, scaling the outgoing one to about 0.92 (the scale is a guess).
- **Avoid when:** a section is taller than the screen.
- **Source:** R11

## Horizontal scroll
> A pinned row turns vertical scroll into sideways travel; services, timelines, 4-8 cards
- **Avoid when:** phones; use a normal swipe row there. Keep it short, because people feel trapped.
- **Source:** R11

## Text fill on scroll
> Each letter darkens as you scroll past; one key statement per page
- **Build:** split into words, fade each from about 20% to 100% opacity by scroll position.
- **Avoid when:** more than about 40 words, or used twice on a page.
- **Source:** R11

## Jelly scroll
> Cards bend when you scroll fast and settle when you stop; image grids, travel, shops
- **Build:** `skewY` or a slight curve from smoothed scroll speed, capped low.
- **Source:** R3

## Hand behind the glass
> A blurred hand presses on the glass and drags the page along as you scroll; poetic, quiet, art or fashion
- **Why:** unforgettable, using one black-and-white asset on a very empty page.
- **Source:** R4

## Parallax
> Near layers move faster than far ones; illustrated heroes, landscapes
- **Seen as:** the Firewatch site's layered hills.
- **Build:** 3-6 layers moved with `transform` only.
- **Source:** R7

## Pixel storm
> A ball of images bursts apart on scroll, then pulls back together; agencies with lots of work to show
- **Source:** R15

## Widening window
> A small picture in the middle opens up on scroll until it fills the screen; places, restaurants, property, documentary stories
- **Seen as:** Sons & Daughters: only a door at first, then a yellow restaurant sign, then a man walking past, then the whole street. The lines above and below fade as it grows, and the next section follows.
- **The trick:** the reel calls it scaling up, but the picture hardly grows. The frame widens around it, so each bit of scroll shows something new. Plain scaling shows nothing new.
- **Why:** quiet page, one photo, a real story. Almost free to build.
- **Build:** a tall wrapper with `view-timeline: --open`, a sticky full-size photo inside, and `clip-path: inset(40%)` to `inset(0)` with `animation-timeline: --open; animation-range: contain`. A plain `view()` on the photo itself never opens fully (tested). Without support, show the full photo.
- **Choose the photo:** it needs something worth finding in the center and again at the edges.
- **Source:** R18

## Pour scroll
> The page fills with the product as you scroll; drinks, sauces, paint, bath
- **Seen as:** a hibiscus drink: "Pour me another". A pink stream comes down, ice cubes float up, and the liquid rises past the headline to a line marked with the recipe, Spritz 3:2:1.
- **Why:** filling a glass is something everyone already knows how to read, so scrolling back means pouring out.
- **Different from Color flood:** it rises with the scroll and ends as a useful drawing.
- **Build:** a wavy-topped shape moved up by scroll with the ice as cutouts. Text changes color where the liquid covers it: two copies, one clipped to the liquid and hidden from screen readers.
- **Source:** R25

## Sunset scroll
> Scrolling moves the clock, and the sky, light and words change with it; hotels, restaurants, outdoor places, sleep
- **Seen as:** a cliff hotel: "Stay for the last light" in orange, then "Then stay for the stars" as lamps come on along the path, with the time shown above the headline.
- **Why:** gives a reason to keep scrolling and sells the evening, not the building.
- **Build:** 3-4 lined-up pictures of one view, cross-faded by scroll. Much cheaper than a live sky.
- **Source:** R25
