# Footers

How a page ends. Six real footers from R23, all built on getlayers.ai. Timings are read off a reel, which may be sped up, so treat them as proportions. Build notes are mine unless marked stated. For a playful one, see also Draggable stickers in cursor.md.

## Footer basics
> What the good ones share: page lifts away, one question, the brand name huge at the bottom; read before building any footer
- **Order:** the page moves off, the small links are already there, and the name comes in while it leaves or just after (seen in the five that end on a name).
- **One question:** "Ready to shape your vision in space?", "Have questions? Let's talk.", "Still up? So are we". One line in the brand's voice and one button, not a second landing page.
- **The name:** as wide as the screen, often cut off by the bottom edge. It is the last thing people see, so it does the work of a logo.
- **Keep it a footer:** address, links, legal text and "back to top" stay plain, readable and clickable from the start.
- **Reduced motion:** the finished footer, no movement.
- **Source:** R23

## Lift-off footer
> The last section slides up like a lid and the footer is already lying underneath; almost any site
- **Seen as:** Keld Studio (architecture): a cream page lifts off a hut on a foggy beach. Kelder (finance): a white page with rounded bottom corners lifts off deep blue. Herbier Blanc (perfume): a white page lifts off solid red.
- **Why:** cheap, works on phones, and the end of the page feels like a place you arrive at.
- **Build:** the footer is `position: sticky; bottom: 0` behind the page, and the page sits above it with its own background and a higher `z-index`. No script needed.
- **Avoid when:** the footer is taller than the screen. Its top would never be seen, so let it scroll normally there.
- **Source:** R23

## Rising name
> The giant brand name comes up letter by letter as the footer opens; short names, studios, finance, fashion
- **Seen as:** Keld Studio and Kelder from left to right. Runout, a record presser, from the middle outward in tall lime letters.
- **Timing:** about 500-650ms in total, letters close together (seen)
- **Build:** the "For text" build from Mask reveal in transitions.md, one wrapper per letter. Keep the real name as one piece of text for screen readers.
- **Avoid when:** the name is longer than about 12 letters. It gets small, and the effect dies.
- **Source:** R23

## Handwritten name
> A pen writes the brand name across the footer; perfume, food, crafts, personal brands
- **Seen as:** Herbier Blanc in white script over a blurred pink flower on red.
- **Timing:** about 100ms a letter (seen)
- **Build:** an SVG mask made of thick strokes along the letters, drawn with `stroke-dashoffset`. Masking the real lettering keeps thick and thin parts, which drawing an outline does not.
- **Source:** R23

## Peeking character
> Hands grab the edge of the footer, then a face rises and looks at you; playful studios, games, night brands
- **Seen as:** Nocturne: two hands land on the seam between black and white, then a goblin with yellow eyes comes up. The O in the name is a banana-yellow moon that keeps turning.
- **Why:** the pause between hands and face is the joke. It waits for you.
- **Timing:** hands about 400ms, a pause of about 200ms, face about 400ms (seen)
- **Build:** cutout pictures behind the lower block, moved up with `transform`. The lower block hides the rest.
- **Avoid when:** the brand is serious. One character, once.
- **Source:** R23

## Closing object
> One product-related object arrives as the page ends; a brand with a clear object of its own
- **Seen as:** Runout: a clear record spins in above a warm desk with a turntable. Stride: a chrome heart comes down over electric blue as the white page slides off.
- **Why:** best when the object is the product. The record says what they make. The heart could belong to anyone.
- **Build:** a transparent video or a short image sequence. Spin it slowly after it lands, and stop it off screen.
- **Source:** R23
