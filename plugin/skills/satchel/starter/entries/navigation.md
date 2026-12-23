# Site menus

How a site's main menu opens and closes, all from R17. Timings are read off the recording at 30 frames a second, so allow about 35ms either way. Build notes are mine unless marked stated. First read "Hidden menu" and "Dramatic menu" under Known conflicts in rules.md.

## Menu basics
> What good menus share: panel first, links after, quick close, same button to undo; read before building any menu
- **Order:** the panel moves first. Links follow from top to bottom, 35-70ms apart, starting before the panel has landed (seen in eight of the ten).
- **Background:** six of the ten dim the page behind. The others move the page itself or leave it alone (seen).
- **Speed:** small panels open in 200-500ms and close in about two thirds of that. Big ones (Layered drawer, Menu under the page, Diagonal menu, Page drop) take 400-850ms (seen). Keep those for sites people visit once, not for shops or tools.
- **Close button:** usually sits exactly where the menu button was, so a second click undoes the first (seen).
- **Build:** real links inside `<nav>`, clickable while they are still arriving. For panels over the page, `<dialog>` with `showModal()` handles Escape, focus and blocking the page. For menus that move the page, do it by hand: `aria-expanded` on the button, `inert` on the page, Escape to close, focus back to the button.
- **Reduced motion:** the finished menu fades in, nothing travels.
- **Source:** R17

## Morphing menu panel
> Round menu button swells into a panel, and a clicked link swells a second panel beside it; two-level menus with good pictures
- **Seen as:** Primeasia, a leather tannery. A white panel takes the right half while a logo tile fills the left. Clicking a link covers the left half with two photo tiles and one orange tile.
- **Why:** both levels use the same movement, so you always see where a panel came from.
- **Timing:** panel about 350ms, links about 75ms apart, photo card last, all settled in about 1s. Second panel about 350ms, then its tiles fade in over about 300ms (seen).
- **Build:** lay the panel out at full size and open it with `clip-path: inset(0 0 calc(100% - 40px) calc(100% - 40px) round 20px)` to `inset(0 round 8px)`. Nothing inside gets squashed, as it would with `scale`.
- **Touch:** one full-width panel at a time, with a back button.
- **Avoid when:** there is no second level, or the pictures are weak.
- **Source:** R17

## Top bar menu
> Small centered bar stretches down into the menu card; startups, product sites, up to about 6 links
- **Seen as:** Sunday (home robots): a white bar becomes a card with links on the left and a small playing video on the right. An AI photo site: a black pill stays put while a grey sheet rolls out from under it.
- **Why:** always in view, takes almost no space, and is the easiest here to build.
- **Timing:** Sunday opens in about 300ms with a little bounce (bounce stated) and closes in about 200ms. The pill's sheet drops in about 200ms, links are in by 400ms, and it closes in about 250ms (seen).
- **Build:** one element whose `height` goes to its measured size in px, on the springy curve from micro.md. The `0fr` to `1fr` grid trick cannot overshoot, so it loses the bounce.
- **Source:** R17

## Bottom bar menu
> Bar at the bottom center grows up into the menu card; phone-first sites, apps
- **Seen as:** a dark analytics app: a pale lilac bar becomes a rounded card with 4 links, small print and a Download button. The X appears just below the card.
- **Why:** the bar, the links, the main button and the X all stay within reach of a thumb.
- **Timing:** about 500ms to open, getting slightly narrower as it grows, links in the last 200ms. Closes in about 400ms, links fading first (seen).
- **Build:** like Top bar menu, fixed at `bottom: calc(16px + env(safe-area-inset-bottom))`.
- **Avoid when:** a cookie notice, chat bubble or buy bar already lives there.
- **Source:** R17

## Layered drawer
> Menu drops in as bands of brand color, one chasing the next; brands with strong flat colors
- **Seen as:** Joby (electric aircraft): peach, orange, blue, navy, then the final blue, stopping about 60% down the screen.
- **Why:** it looks rich but is only flat rectangles. The brand's colors do all the work.
- **Timing:** about 850ms until the last band lands, bands 70-100ms apart, links arriving just before the end. Closing plays it in reverse (seen).
- **Build:** 4-5 blocks stacked in one box, each going from `translateY(-100%)` to `0` with the same strong ease-out and a later delay. The last block holds the links.
- **With one brand color:** use two or three shades of it. Do not invent extra colors.
- **Source:** R17

## Menu under the page
> The whole page slides away and uncovers the menu lying beneath it; story-led sites, full-screen photos
- **Seen as:** sideways on Inversa (leather from invasive species): the page slides half off to the left and darkens, uncovering big links on near-black with one lime accent. Downward on Cominvi (mining): the page drops halfway and shrinks about 3%, uncovering three columns of links.
- **Why:** the page feels like a real sheet with something under it, and half of it stays visible, so nobody gets lost. The downward one is among the reel author's favorites (stated).
- **The trick:** on Inversa the menu text travels half as far as the page's edge (seen). That is what makes it look uncovered and not pushed in.
- **Timing:** sideways about 800ms. Downward about 550ms, and 500ms back. Links rise from behind an invisible edge (seen).
- **Build:** menu fixed behind, page in a wrapper moved with `transform`. Keep the header outside the wrapper: anything `position: fixed` inside a moved wrapper stops being fixed.
- **Touch:** downward works as it is. Sideways, leave only a sliver of the page showing.
- **Source:** R17

## Quiet side drawer
> Narrow white column of serif links grows from the menu button while the page darkens and blurs; luxury, fashion, hotels, restaurants
- **Seen as:** Brunello Cucinelli: a third of the screen, seven large serif links with generous spacing and tiny print at the bottom, over a hill town at dusk.
- **Why:** the elegance is restraint. Black on white, lots of space, and nothing bounces.
- **Timing:** column about 350ms, links about 65ms apart, all in by about 600ms. Closes in about 200ms (seen).
- **Build:** the `clip-path` opening from Morphing menu panel, plus the backdrop from Stage the focus.
- **Touch:** full width.
- **Source:** R17

## Diagonal menu
> Page tips and drops off the screen while a full-screen menu follows it in at the same angle; studios, portfolios
- **Seen as:** Exo Ape: a huge white headline falls away and a near-black menu lands with one portrait and four links.
- **Why:** about 3 degrees of tilt turns a plain slide into a heavy object falling.
- **Timing:** about 400ms, tilting as it falls while the menu levels out as it lands. Links are in by about 800ms. About 500ms back (seen).
- **Build:** turn the page around the middle of the visible screen, not the middle of the whole page, or a long page swings far sideways: `transform-origin: 50% calc(var(--scroll-y) + 50vh)`. Make the menu a little bigger than the screen so the tilted corners never show a gap.
- **Avoid when:** people open the menu often. It takes the page away completely every time.
- **Source:** R17

## Page drop
> The page shrinks and drops to the bottom edge while the other sections rise behind it as tall cards; 3-5 clear sections or collections
- **Seen as:** Realevate (property): "Our Selection" turns the page into a small card at the bottom, and four tall cards rise behind it: By The Sea, Evergreen, Urban Living, Rare Gems. Each has its own dark color, a sideways title and a photo. Clicking the small page brings it back.
- **Why:** the page and its menu become the same kind of object, so going back explains itself. The small page stays alive: its headline keeps moving.
- **Timing:** about 650ms down to about 45% width, cards a moment apart from left to right, settled by about 850ms. About 600ms back (seen).
- **Build:** freeze the view first: a wrapper the size of the window with `overflow: clip`, and the page inside it shifted up by the scroll position. Then scale and move the wrapper. Make the small page a real button labelled "Back to page".
- **Touch:** cards in a two-by-two grid or a swipe row.
- **Avoid when:** there are more than about 5 sections, or people come to finish a task.
- **Source:** R17

## Menu link hovers
> Five small reactions for links in a menu; pick one per site
- **Others fade:** the hovered link stays dark and the rest go pale (Brunello Cucinelli). The quietest and simplest: `nav:has(a:hover) a:not(:hover) { opacity: .4 }`.
- **Picture per link:** one picture beside the list changes with the link (Exo Ape). In Hover index the picture follows the cursor instead.
- **Letter roll:** letters roll upward one after another in about 250ms (the AI photo site).
- **Icon nudge:** a small orange arrow tile slides in and pushes the word aside (Cominvi).
- **Accent color:** the link turns the one bright color on the page (Inversa).
- **Touch:** phones have no hover, so the menu must be complete without these. Trigger them on keyboard focus too.
- **Source:** R17 (seen, not mentioned in the reel)
