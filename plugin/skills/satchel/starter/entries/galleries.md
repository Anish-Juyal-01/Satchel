# Galleries and layouts

Ways to show a lot of work, and page looks worth borrowing. Build notes are mine unless marked stated.

## Draggable wall
> Projects on an endless or curved wall you grab and throw; portfolios, archives, shops
- **Seen as:** Unseen Studio's curved wall on black; garcy.studio's endless product grid.
- **Build:** repeat a fixed set of tiles by wrapping positions, with inertia on release. Add a plain index.
- **Quiet version:** a few small photos far apart on white, so the empty space does the work.
- **Source:** R1, R6, R26

## Carousel depth
> Center card sharp, side cards smaller and blurred; features, albums, plans
- **Timing:** about 350ms per step (seen)
- **Build:** scale about 0.85, blur about 4px and lower opacity on the sides. CSS scroll snap keeps swiping native.
- **Source:** R13

## Rolodex
> Projects fan out in 3D around a center and turn with the mouse; small portfolios, posters
- **Seen as:** titarvl on plain white; premotio.com, where posters spin and then fly into a tilted grid.
- **Around a light:** posters on bent cards circle a white glow on black, and the name at the bottom changes with the front one (Vesper Lager).
- **Source:** R15, R6, R26

## Spiral gallery
> Photos wrap a spiral that spins when dragged; photographers, travel journals
- **Seen as:** pale mint page with a large serif title sitting inside the spiral.
- **Source:** R3

## Image stack intro
> Photos pile up in the middle on load, then fly out to their places; studio homepages
- **Timing:** keep under 1.5s and play once per visit (guess)
- **Source:** R15

## Paper cutout collage
> Torn-paper photo stuffed with 3D objects; comedians, creators, culture, food
- **Seen as:** Trevor Noah: navy page, huge pink name behind a cutout head full of props.
- **Why:** feels handmade, which templates cannot fake. Works as a still, so it is fast.
- **Build:** cutout PNGs with a rough white edge and small parallax.
- **Source:** R1

## Live design file
> The page looks like an open Figma file with frames, handles and named cursors; designers, design tools
- **Seen as:** a portfolio with selection boxes; a page that 20 cursors assemble live.
- **Avoid when:** the audience is not designers, who are the ones who get the joke.
- **Source:** R4, R9

## Type behind the subject
> Giant heavy word with a cut-out person or object in front of it; sport, music, personal brands, products
- **Seen as:** Marcus Vane in red on black, HOT behind the sauce bottle, ALLOY on orange, Trevor Noah in pink.
- **Why:** the most repeated look across this batch. Depth and impact with no motion at all.
- **Build:** three layers: background, text, cutout. Keep the word readable.
- **More:** AERA in wide white capitals behind a woman looking up; MILO REED scrawled in chalk behind a man in leather.
- **Source:** R1, R3, R9, R11, R26

## Desk to explore
> The portfolio is a real desk, and every object on it does something; portfolios, studios, shops with a story
- **Seen as:** a desk at night with an old computer and a stack of CD cases. A case flies out and opens with a few words on the left and a disc on the right. Put the disc in, and the project appears on the old screen.
- **Why:** choosing a project becomes something you do with your hands.
- **Small version:** only the sleeves. A stack of album covers where the front one lets its disc slide out (Red Room). Most of the charm for a tenth of the work.
- **Build:** one pre-rendered picture of the desk with a few moving cutouts beats a live 3D room.
- **Avoid when:** people must guess what is clickable. Label objects on hover and focus, and add a plain project list.
- **Source:** R22, R26

## Book to open
> Projects or stories are pages of a book that opens and turns; portfolios, publishers, photographers, lookbooks, menus
- **Seen as:** Quillon: a black book on a dark desk lifts its cover on hover, then opens on a contents page while the camera moves in. A travel publisher's book with pictures printed across bending pages. Room, a magazine turning in the dark among floating scraps.
- **Why:** everyone knows how a book works, and the contents page is a real menu. Shown in three separate reels.
- **Timing:** opening takes about 500ms (seen)
- **Build:** pages turning with `rotateY` around the spine look stiff but are easy. Bending pages need a mesh in WebGL.
- **Touch:** swipe to turn, one page at a time.
- **Avoid when:** the text is meant to be read at length. Open the story as a normal page.
- **Source:** R22, R25, R26

## Walking guide
> A small person walks along your projects as you scroll, stops, and turns to present one; personal portfolios, studios
- **Seen as:** a man in a white sweater runs while the project strip blurs past. He stops and faces you, the project's name fades in behind him, then he steps aside and the project grows next to him.
- **Why:** the portfolio has a host. On a page this empty, one person is enough.
- **Timing:** stepping aside and growing takes about 450ms (seen)
- **Build:** film or render short loops (run, stop, turn, stand) with a transparent background, and move the strip, not the person. Never use someone's likeness without asking.
- **Source:** R22

## Pictures between letters
> Thin project panels stand between the letters of a name and turn to face you on hover; designers with a short name
- **Seen as:** MARIT in chunky black letters with orange sides. The app screens stand edge-on between them until hovered.
- **Why:** name and work take one screen, with no gallery needed.
- **Timing:** about 300ms to turn (seen)
- **Build:** panels with `rotateY` around 70 degrees going to 0 inside a `perspective` parent. Let the hover area stay still while the panel turns, or it flickers.
- **Touch:** each tap turns the next one.
- **Source:** R28

## Picture ribbon
> Project pictures form a ribbon that draws itself into a shape around the name; agencies with lots of work
- **Seen as:** Kringle: a band of pictures loops into an endless figure eight, then the name fades in through the middle, partly behind and partly in front.
- **Timing:** about 1.2s to draw, then the name (seen)
- **Build:** small pictures placed with `offset-path` and moved with `offset-distance` give the flat version. The twisting one needs WebGL. Fancy Components has the flat one ready-made.
- **Source:** R28, R19

## Living scribbles
> Hand-drawn marks over a photo that keep redrawing themselves into something else; musicians, athletes, street brands, creators
- **Seen as:** Milo Reed: a black and white portrait where a yellow crown becomes a halo, a scribble over the eyes becomes a tear, and a star on the jacket becomes a smiley.
- **Why:** one accent color, one photo, and a personality that changes while you look.
- **Build:** each drawing in 3 slightly different versions, flicked through at about 8 a second, so it looks hand-made (the rate is a guess).
- **Source:** R26
