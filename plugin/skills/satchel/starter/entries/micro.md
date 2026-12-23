# Small interactions

Buttons, lists, feedback. Timings are read off demo recordings at 20 frames a second, so allow about 50ms either way. Default spring feel in CSS: `cubic-bezier(.34, 1.56, .64, 1)`. Build notes are mine unless marked stated.

## Toggle squash
> Knob stretches as it slides, then lands round; settings, switches
- **Timing:** about 400ms in total, widest at the middle, track color fades alongside (seen)
- **Build:** widen the knob about 40% mid-way while moving it.
- **Source:** R12

## Hold to confirm
> Hold to fill the button, let go and it drains back; deleting, irreversible actions
- **Timing:** fills steadily in about 1.4s; drains in about 350ms; on completion turns solid and grows slightly (seen)
- **Why:** prevents accidents without a dialog.
- **Build:** a fill layer using `clip-path: inset(0 100% 0 0)`, slow linear on press and fast ease-out on release.
- **Avoid when:** it is the only way. Support holding Space or Enter, and offer another route for people who cannot hold.
- **Source:** R12

## Magnetic button
> Button leans toward the cursor and its label leans further; one main call to action, desktop
- **Why:** the two layers moving by different amounts give it depth.
- **Build:** move the button about 0.25 of the cursor offset and the label about 0.4; spring back on leave (amounts are a guess).
- **Avoid when:** touch, or many buttons in a row.
- **Source:** R12

## Tab pill glide
> Active pill stretches to the new tab: front edge first, back edge catches up; tabs, segmented controls
- **Timing:** front edge about 150ms, back edge about 350ms (seen)
- **Build:** one absolutely placed pill; transition its leading and trailing edges with different durations, and swap them by direction.
- **Source:** R12, R5 (interruptible version), R8

## Skeleton handoff
> The shimmer pass itself uncovers the content; cards, feeds
- **Timing:** about 500ms: image first, then text lines from top to bottom (seen)
- **Why:** no hard swap between loading and loaded.
- **Build:** a moving mask gradient on the real content, timed with the last shimmer; same boxes, so no layout shift.
- **Source:** R12

## Button to progress
> Button thins into a progress bar, then turns back into the next action; uploads, exports, downloads
- **Timing:** rests at 100% for about 300ms, then becomes a button again in about 350ms, label fading in halfway (seen)
- **Why:** the eye never loses the thing it clicked, and the end state offers the next step ("Open file").
- **Build:** animate width, height and radius of one element; keep `role="progressbar"` while loading.
- **Source:** R12

## Origin-aware menu
> Menu grows out of the button that opened it; dropdowns, popovers, context menus
- **Timing:** about 250ms to open, items fading in from the top (seen)
- **Build:** `transform-origin` at the trigger's corner, scale from about 0.9 plus a fade. Close faster than it opens.
- **Bigger version:** a whole site menu growing from its button. See Morphing menu panel and Quiet side drawer.
- **Source:** R12, R5, R17

## Search expand
> Search icon unrolls into the full field; headers, toolbars
- **Timing:** about 350ms with a small overshoot, settled by about 600ms; hint text fades in near 200ms (seen)
- **Build:** animate the width, slide the icon left, focus the input at once.
- **Avoid when:** search is the main task. Then show the field from the start.
- **Source:** R12

## Velocity tilt
> Slider's value bubble swings with drag speed; sliders, draggable cards
- **Timing:** leans up to about 40 degrees, swings slightly past upright and settles in about 300ms (seen)
- **Build:** rotation follows smoothed pointer speed through a spring; pivot at the bubble's tip.
- **Source:** R12

## Liquid heart
> Heart fills like a glass, sloshes, then settles; likes, favorites
- **Timing:** about 500ms to fill, then the outline melts into solid color (seen)
- **Build:** heart-shaped clip with a wave path rising inside it.
- **Avoid when:** feeds where people like dozens of things. See Frequency of use.
- **Source:** R12

## Dark mode wipe
> New theme spreads from the toggle like ink; theme switches
- **Timing:** about 900ms (seen); use 500-600ms in a real product
- **Build:** View Transitions API with a growing circle `clip-path` from the toggle. Ink blobs need an animated mask instead.
- **Source:** R13

## Number odometer
> Digits roll into place with a slight blur; totals, stats, prices that change rarely
- **Timing:** about 900ms, digits starting from the left a moment apart (seen)
- **Build:** one column of 0-9 per digit, moved with `translateY`; tabular digits; give screen readers the plain number.
- **Source:** R13, R11, R7 (count-up is the simpler version)

## Drag lift
> Card lifts and tilts, shadow grows, the list parts around it; reorderable lists, boards
- **Timing:** neighbors move aside in about 200ms (seen)
- **Build:** scale about 1.03, tilt about 3 degrees, larger shadow; animate neighbors with FLIP or a layout-animation library already in the project. Also provide keyboard reordering.
- **Source:** R13

## Avatar fan-out
> Stacked faces spread apart on hover and the hovered one grows; team lists, shared documents
- **Timing:** about 350ms to open, 250ms to close (seen)
- **Avoid when:** touch; open it on tap.
- **Source:** R13

## Toast stack
> Notifications pile up neatly, then expand on hover; save, upload and comment messages
- **Timing:** a new one arrives in about 250ms; the pile opens in about 450ms from the bottom up (seen)
- **Build:** older ones shrink and tuck behind. Pause timers while hovered.
- **Source:** R13

## Swipe actions
> Row slides and the actions stretch in behind it; mail, messages, mobile lists
- **Why:** action width follows the finger, so it feels attached. Labels appear only once there is room.
- **Avoid when:** it is the only way to delete. Keep a visible menu too.
- **Source:** R13, R8

## Checkmark draw
> Circle closes, tick draws, then a soft ring pulses out; payment done, form sent
- **Timing:** circle about 600ms, tick about 300ms, ring about 500ms (seen)
- **Build:** SVG `stroke-dashoffset`, then scale to about 1.1 and back.
- **Source:** R13, R7 (line draw)

## Pulse to confirm
> Button turns green, tick draws, one ring pulses out; saves inside a form
- **Timing:** about 650ms in total, the ring about 300ms of it (seen)
- **Why:** success is felt, not only written. This is the quick everyday version of Checkmark draw.
- **Source:** R14

## Delete collapse
> Row flushes red, folds flat, and the list closes the gap; lists, files
- **Timing:** red for about 350ms, then folds in about 500ms (seen); halve both for frequent use
- **Build:** `grid-template-rows: 1fr` to `0fr`, with an optional `rotateX`. Offer undo.
- **Source:** R13

## Expand the same element
> The card itself grows into the detail view; cards, thumbnails, project tiles
- **Timing:** closing: contents fade in about 100ms, then the box shrinks in about 300ms (seen)
- **Why:** the eye never loses the object.
- **Build:** View Transitions with a shared `view-transition-name`, or `layoutId` if Motion is already installed (the demo names shared layoutId).
- **Source:** R14, R5 (shared element transition)

## Icon blur swap
> Icons cross-fade with blur and scale, so a swap looks like a morph; copy to tick, play to pause
- **Timing:** about 150-200ms (seen)
- **Build:** both icons stacked; the old goes to scale 0.8, blur 4px and opacity 0 while the new does the reverse (amounts are a guess).
- **Source:** R14

## Rubber band edge
> Pulling past the end resists, then springs back; mobile lists, sheets, carousels
- **Timing:** springs back in about 150ms (seen)
- **Build:** native scrolling already does this on iOS. Only build it for custom drags: divide the extra distance down the further it goes.
- **Source:** R14

## Light sweep
> A band of light glides across a surface; premium cards, badges, one hero object
- **Avoid when:** looping forever. Run it once, or on hover.
- **Source:** R7

## Stagger
> Items appear one after another; grids, lists, menus
- **Timing:** 35-70ms apart in eight different menus, with the longer gap in the bigger, slower ones (seen, R17). Cap the total near 400ms (guess)
- **Source:** R5, R17

## App patterns to reach for
> Standard controls people already know; app screens, before inventing anything
- **Command palette:** type what you want and the app does it; power users.
- **Combobox:** a field that filters a list; more than about 7 options.
- **Segmented control:** 2-5 views of the same thing.
- **Bottom sheet:** mobile menus and quick details, within thumb reach.
- **Floating action button:** one main mobile action.
- **Pull to refresh:** feeds. **Badge:** unread counts. **Breadcrumbs:** deep hierarchies.
- **Hamburger menu:** hides navigation, so use it only when the items truly do not fit. Ways to open one are in navigation.md.
- **Infinite scroll:** browsing only. It buries the footer and loses people's place.
- **Truncation:** keep the full text reachable. **Above the fold:** purpose and main action visible without scrolling.
- **Source:** R8, R5 (advice is mine)
