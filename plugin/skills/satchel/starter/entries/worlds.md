# 3D worlds and particles

The heaviest effects here. They need WebGL, real optimization, and a still-image fallback. Choose one only when it IS the idea. Build notes are mine unless marked stated.

## Particle shape
> Tens of thousands of dots form a shape, scatter from the cursor, and reform; AI, science, data, art
- **Seen as:** a statue of 90,000 dots ("Nothing is set in stone"); an orb turning into DNA and then a galaxy; a logo built from a cloud; a portfolio in grey dots on white.
- **Why it can fail:** glowing particle orbs on black are now the standard AI-startup look. The statue and the pale grey version stand out because of what they depict.
- **Build:** points sampled from a mesh or image and moved in the vertex shader. Morph by mixing between two position sets.
- **Fresher uses:** a horse made of white dots over a blurred golden field, and a flower built from lines of characters with one real green bloom at its heart ("Every flower is a signal"). Dots mixed with a photo look new again.
- **Source:** R1, R3, R9, R11, R15, R7, R26

## Particle forest
> A whole landscape made of interactive dots; seasonal launches, product showcases
- **Seen as:** Shopify Editions Spring '26.
- **Source:** R6

## Drivable world
> The site is a small 3D world you drive around; personal portfolios, games
- **Seen as:** Bruno Simon's portfolio.
- **Avoid when:** visitors need information quickly. Also huge work to build. Offer a plain version.
- **Source:** R1

## Walk-in showroom
> The page dissolves and flies you into a 3D space with work on the walls; galleries, event and set builders, fashion
- **Seen as:** True Staging, who build sets, so the space is the product; a white corridor of outfits with a 01/48 counter.
- **Source:** R1, R9

## Isometric flyover
> Camera glides over 3D blocks that rise and reshape for each feature; security, infrastructure, abstract software
- **Seen as:** Crosswire in dusty pink, orange and cobalt.
- **Why:** gives invisible software a place to be, with one visual language for every feature.
- **Source:** R1

## Page flythrough
> One continuous camera move tells the story; travel, cars, property
- **Seen as:** from a plane in the sky down into your seat.
- **Build:** a pre-rendered image sequence is far easier than live 3D.
- **Source:** R9

## Page road
> The page tips flat and becomes a road you drive over into the sunset; rallies, travel, events
- **Build:** CSS `perspective` with `rotateX` on the real page, so no WebGL is needed for the page itself.
- **Source:** R3

## Hyperspace tunnel
> Fly down a tunnel of photos to warp speed; intros, photo apps, year in review
- **Avoid when:** motion sickness is a concern, which is always. Keep it brief and honor reduced motion.
- **Calm version:** a corridor of thin white lines with a few pictures on its walls (Coral Memory). Slow, so it is easier on the stomach.
- **Source:** R3, R9, R7, R26 (zoom through)

## Endless panels
> New panels build themselves forever as you fly through; experimental and data art
- **Source:** R4

## Project spiral
> Projects circle around one glowing column; studios with cinematic work
- **Seen as:** activetheory.net.
- **Source:** R6

## 3D hand
> A 3D hand acts out each section of the site; youth brands, education, playful startups
- **Why:** one character carries through every scene, so wild scene changes still feel like one site.
- **Seen as:** why.zero.university.
- **Source:** R6

## Moving sky
> An illustrated sky with drifting clouds; 404 pages, quiet heroes
- **Why:** calm, cheap and charming: one painting and one slow cloud layer or loop.
- **Source:** R4
