# Cursor effects

All of these need a mouse. Decide the touch version before choosing one. Build notes are mine unless marked stated.

## X-ray reveal
> Cursor uncovers a second image under the first; before/after, inside/outside, person and persona
- **Seen as:** Lando Norris's portrait with his helmet beneath; a pigeon with its skeleton seen through a scope; a blueprint wiped to the finished house; a hero head that opens to show circuits.
- **Why:** visitors discover the story instead of being told it.
- **Build:** two exactly aligned images; the top one masked with a radial gradient at the cursor. For a trail that heals, paint the mask on a canvas that slowly fades.
- **Touch:** drag to reveal, or drive it with scroll.
- **Avoid when:** the hidden layer holds information people need.
- **Without a cursor:** Aera, a studio, has a blue-tinted portrait with a thin glowing ring circling it. Inside the ring the picture is in full color. It runs by itself, so it also solves phones.
- **Source:** R1, R3, R4, R15, R26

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
- **Seen as:** loose photos dropped with real shadows over a black headline (architecture photographer); overlapping tinted squares across the name Billie Duvalle. This keeps coming back, so make the pictures the point, not the trail.
- **Source:** R4, R15, R19, R25, R28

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
- **Smaller version:** only the tags fall and pile up under the word, and the page itself stays put (Fancy Components).
- **Source:** R3, R19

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
- **Letters that grow:** "come in" written in moss behind foggy window panes, with a tendril still growing beside it.
- **Source:** R11, R26

## Interactive headline
> Hover a word in the headline and the whole background becomes that thing; services, sectors, places, anyone with 2-4 kinds of customer
- **Seen as:** an interiors studio: "We design innovative interiors for high performance retail, workplace, and food & beverage businesses." Each underlined word shows that kind of room.
- **Why:** the headline is also the menu. Visitors find themselves in it at once.
- **The trick:** while a word is hovered, the rest of the sentence nearly disappears, so the text never fights the photo.
- **Timing:** about 200ms cross-fade, photo and sentence together (seen)
- **Build:** real links in the headline, one stacked photo per word, opacity only. Load the photos early or the first hover flashes empty.
- **Touch:** change the word every few seconds by itself, and let a tap open the link. Also trigger it on keyboard focus.
- **Source:** R18

## Moving sunlight
> Patches of leafy sunlight on a wall follow the cursor, as if you held the lamp; calm, warm, human brands, homes, wellness
- **Seen as:** Microsoft AI: "Approachable Intelligence" in cream serif on terracotta, with soft orange light sliding behind it.
- **Why:** makes a technical company feel warm with no object, no picture and no particles.
- **Build:** one blurred leaf-shadow picture larger than the screen, moved with `transform` and a slow lag. No WebGL needed.
- **Touch:** let it drift slowly by itself, like late afternoon.
- **Avoid when:** the text cannot pass contrast on both the lightest and darkest patch.
- **Source:** R18

## Water surface
> The page behaves like water: the cursor leaves waves, a click leaves rings, and the letters bend with it; water, wellness, drinks, bold one-color brands
- **Seen as:** gentlerain: flat orange with a huge cream name that ripples and shows a little color at the edges. A lakeside hotel: "Stay until it's still" over lily pads, with rings from every click.
- **Why:** both name what they do. The hotel's headline is finished by the effect, because the water does go still.
- **Build:** a small ripple simulation in WebGL that shifts the page picture. The headline has to be drawn inside it too, so keep a real copy in the HTML.
- **Touch:** rings from taps work very well.
- **Avoid when:** the text never comes to rest.
- **Source:** R18, R25

## Flashlight
> The page is dark and the cursor is a torch; museums, mystery, horror, night events
- **Seen as:** a sculpture museum: "Bring a torch." A marble face appears as the light crosses it.
- **Different from X-ray reveal:** nothing is swapped. Light finds what was already there.
- **Build:** a dark layer with a radial gradient hole at the cursor. Leave the text about 25% visible, so nobody has to search for the button.
- **Touch:** the light follows the finger, and rests on the subject before the first touch.
- **Source:** R25

## Liquid glass lens
> A drop of clear glass follows the cursor and bends what is under it; flowers, beauty, colorful photos
- **Seen as:** a florist: "Send something alive" over huge petals, with the drop merging into the button when it gets near.
- **Why:** needs a rich, colorful picture behind it. On a plain page there is nothing to bend.
- **Build:** an SVG displacement map used in `backdrop-filter` works only in Chromium browsers. Elsewhere use WebGL, or fall back to plain blur.
- **Avoid when:** it is used for whole panels of text. Glass is for small controls.
- **Source:** R25, R20

## Eyes that follow
> A character or a pair of eyes watches the pointer; agencies, kids, playful brands
- **Seen as:** "LOOK AT ME" in fat red 3D letters with two eyeballs for the Os. Fuzz, a studio: a curly 3D character turns his head to the pointer beside "Brands that turn heads".
- **Why:** in both, the headline says exactly what the effect does. That is what makes it a joke and not a gimmick.
- **Build:** move each pupil toward the pointer and stop it inside the eye. For a head, a short image sequence of about 20 angles picked by pointer position is much lighter than live 3D.
- **Touch:** look at the last tap, blink now and then.
- **Source:** R25, R28

## Clear the panes
> The scene sits behind dull glass, and each pane you touch brings that part to life; launches, reveals, teasers, art
- **Seen as:** Dormant, a concept: a grey astronaut behind twelve panes. Each click burns the grey off one pane, pink crystals light up and a counter climbs from 00/12. At 12 the glass bursts, the word DORMANT has turned into AWAKE and moves behind the helmet, and he says "Good morning. You had him out in 12 seconds."
- **Why:** the visitor does the reveal, there is always a visible next step, and the ending answers them personally.
- **Build:** two lined-up pictures, one grey and one in color. Each pane is a `clip-path` polygon with a mask that spreads from the click. Real buttons for the panes.
- **Touch:** works the same by tapping. Add "Skip" for people who only want the information.
- **Avoid when:** people come back often, or the reward is weaker than twelve clicks.
- **Source:** R21

## Silk page
> The page is a piece of cloth that hangs, waves and catches the light; scarves, fashion, bedding
- **Seen as:** a scarf shop: "Worn like a painting" printed on blue silk with flowers, pinned at the corners.
- **Why:** the page is the product. For anything not made of cloth it means nothing.
- **Build:** a cloth mesh in WebGL with the design as its picture. A looping video of the cloth is far simpler. The real text and button stay above it.
- **Source:** R25
