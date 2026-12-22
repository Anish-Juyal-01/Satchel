# Cursor effects

All of these need a mouse. Decide the touch version before choosing one. Build notes are mine unless marked stated.

## X-ray reveal
> Cursor uncovers a second image under the first; before/after, inside/outside, person and persona
- **Seen as:** Lando Norris's portrait with his helmet beneath; a pigeon with its skeleton seen through a scope; a blueprint wiped to the finished house; a hero head that opens to show circuits.
- **Why:** visitors discover the story instead of being told it.
- **Build:** two exactly aligned images; the top one masked with a radial gradient at the cursor. For a trail that heals, paint the mask on a canvas that slowly fades.
- **Touch:** drag to reveal, or drive it with scroll.
- **Avoid when:** the hidden layer holds information people need.
- **Source:** R1, R3, R4, R15

## Liquid ink reveal
> Ink spills under the cursor with a picture moving inside it; bold type-led heroes, studios
- **Seen as:** a white page with a huge black "HALFTONE" and colored ink flowing through the letters.
- **Build:** a fluid or metaball shader used as the mask; needs WebGL.
- **Source:** R9

## Liquid gradient
> The whole background is a pool of color that bends around the mouse; agencies, brand pages
- **Seen as:** monopo london: black, deep blue and orange with plain white text. A small lens swaps the headline to Japanese.
- **Why:** one effect carries the entire page, and the text stays simple.
- **Build:** a full-screen fragment shader using noise plus smoothed pointer position. CSS gradient fallback.
- **Avoid when:** text contrast fails at any moment of the movement.
- **Source:** R1

## Frosted glass glow
> A glow follows the cursor behind glass tiles and lights the nearby ones; logos, feature grids, dark or grey minimal pages
- **Build:** radial gradient at the cursor under tiles with `backdrop-filter: blur()`.
- **Source:** R4

## Image trail
> Cursor leaves a trail of photos or 3D objects; portfolios, fashion, creative studios
- **Timing:** each one shrinks away about a second later (stated, R15)
- **Build:** reuse a pool of 8-12 elements and drop one per 80-100px moved (amounts are a guess).
- **Avoid when:** there is text to read underneath.
- **Source:** R4, R15

## Pixelate on move
> Photo breaks into pixels as the mouse crosses it, then sharpens on the way back; portraits, about sections
- **Build:** draw the image to a small canvas and scale it up with smoothing off; cell size follows the cursor.
- **Source:** R4

## Motion blur trail
> The video smears along the cursor's path; sport, cars, speed
- **Build:** shader passes that keep and stretch the previous frame (shader passes stated).
- **Source:** R11

## Displacement hover
> Photo ripples and warps while hovered; portraits, project tiles
- **Build:** an SVG filter (stated): `feTurbulence` plus `feDisplacementMap`, animating the scale from 0.
- **Avoid when:** large images on weak devices.
- **Source:** R11

## Hover index
> A big text list where the hovered row fills black and its photo follows the cursor; services, project lists
- **Why:** stays readable and fast, with pictures on demand. The most practical effect in this file.
- **Build:** plain links, background fill, one floating image moved with `transform`.
- **Touch:** show small thumbnails in the rows. Also trigger it on keyboard focus.
- **Source:** R15

## Gravity page
> One click and every element falls, then you can throw it around; playful brands, 404 pages, easter eggs
- **Build:** a physics library such as Matter.js moving the real elements. Include a clear reset.
- **Avoid when:** it can fire by accident on a page people are using.
- **Source:** R3

## Throwable object
> Throw the hero object and it swings back; games, playful launches
- **Seen as:** an astronaut on a tether who bumps the letters of "DRIFT".
- **Source:** R9

## Draggable stickers
> Footer full of stickers people can pick up and move; footers, travel, community
- **Why:** a reward at the end of the page that costs nothing if ignored.
- **Build:** pointer events and `transform`; raise the held one and give it a shadow.
- **Source:** R4

## Living nature
> Grass bends, seeds blow, then everything settles; calm, natural, nostalgic brands
- **Seen as:** 320,000 blades of grass around a glowing TV; a click sends a gust through 210 seeds (stated).
- **Build:** instanced geometry bent in the vertex shader. Cut the count sharply on phones.
- **Source:** R11
