# Rules

Principles that hold in every design. Check these before adding any effect.

## One signature moment
> Pick one big effect per page and keep everything else quiet; every landing page
- **Why:** the strongest sites in the reels are each remembered for a single thing (the helmet reveal, the drivable world, the liquid gradient). R1 says it outright about the gradient: one effect carries the whole page.
- **Do:** name the one moment in the design direction. Everything else gets small, fast motion or none.
- **Source:** R1, R4, R9, R15

## Frequency of use
> The more often something is used, the less it animates; apps, menus, keyboard actions
- **Why:** a nice animation seen 50 times a day becomes a delay.
- **Do:** instant for keyboard navigation, command palettes and list highlights. Short for daily actions. Save the show for rare moments such as first run, success and landing pages.
- **Source:** R14 (stated)

## Effect must mean something
> Tie the effect to what the product is; choosing between effects
- **Why:** the good examples say something: an architect's blueprint wipes to the finished house, a watch explodes into its parts, a juice brand's page falls like fruit.
- **Do:** finish the sentence "this effect shows that the product ...". If you can't, choose another.
- **Source:** R3, R1 (my reading of the examples)

## Respond within 400ms
> Something visible must happen within 400ms (Doherty threshold); every action
- **Do:** react to the press at once, then load. If the wait is longer, show progress or a skeleton.
- **Source:** R14 (stated)

## Optimistic update
> Show the result before the server confirms, undo if it fails; likes, saves, toggles, reordering
- **Do:** update at once, sync behind it, and roll back with a message on failure.
- **Avoid when:** payments, or anything that cannot be undone.
- **Source:** R5, R8, R14

## Big and close targets
> Important targets are large and near the pointer or thumb (Fitts's law); buttons, dialogs
- **Do:** a full-width main button beats a tiny corner X. At least 44px on touch.
- **Source:** R14, R5 (the 44px figure is mine)

## Fewer choices
> Every extra option slows people down (Hick's law); menus, pricing, onboarding
- **Do:** show the 3 common actions and put the rest behind "More" (progressive disclosure).
- **Source:** R14, R5

## Stage the focus
> Dim and blur everything behind the thing that matters; dialogs, spotlights
- **Timing:** about 300ms, dialog and dimming together (seen)
- **Build:** backdrop with a dark tint and a light blur. The demo also darkens the cards behind.
- **Avoid when:** the user needs to read what is behind it.
- **Source:** R14, R17

## Concentric corners
> Nested panels share the same corner curve; cards with images, buttons in bars
- **Do:** inner radius = outer radius minus the padding between them.
- **Source:** R10

## Optical alignment
> Center by eye, not by math; play icons, icons in circles, text in buttons
- **Do:** push a play triangle slightly toward its point. Check by squinting, not by measuring.
- **Source:** R10, R5

## Logo balance
> Size logos by visual weight, not equal height; "trusted by" rows
- **Do:** make wide wordmarks shorter and compact symbols taller until they feel equal.
- **Source:** R10

## Line length
> Keep text columns narrow; articles, descriptions, hero copy
- **Do:** `max-width: 65ch` for body text.
- **Source:** R10, R5 (the 65ch figure is mine)

## Tabular numbers
> Digits share one width so changing numbers don't jitter; timers, prices, tables, stats
- **Build:** `font-variant-numeric: tabular-nums`
- **Source:** R5, R10

## Fine type details
> Small type fixes that separate polished from generic; headlines, quotes, posters
- **Do:** tighten tracking on large headlines; fix kerning on logos and big words; more leading for longer lines; `text-wrap: balance` for headings and `pretty` for paragraphs to avoid widows; hang quote marks outside the text edge.
- **Also:** x-height decides how large a font feels, so compare fonts by x-height and not point size. Ink traps are notches cut into letters for tiny print; at large sizes they become a style choice.
- **Source:** R5, R8

## OKLCH color
> Build palettes in OKLCH so equal lightness looks equal; color systems, charts, tags
- **Build:** hold L and C steady and turn H: `oklch(0.7 0.15 <hue>)`.
- **Source:** R5

## No layout shift
> Nothing jumps while loading; images, ads, buttons, fonts
- **Do:** reserve space with `width`/`height` or `aspect-ratio`. A shifting button causes wrong taps.
- **Source:** R5, R8

## Interruptible animation
> Motion can change course halfway; tabs, menus, drawers, drags
- **Build:** CSS transitions or springs, which restart from the current position. Avoid fixed keyframes for anything the user controls.
- **Source:** R5

## Safe area
> Keep controls clear of the notch and home bar; mobile bottom bars, full-screen pages
- **Build:** `padding-bottom: env(safe-area-inset-bottom)`
- **Source:** R5

## Clear affordance
> Things look like what they do; buttons, links, drag handles
- **Do:** clickable things look clickable without hovering. Hover does not exist on phones.
- **Source:** R5

## Useful empty state
> An empty screen tells you what to do next; new accounts, no results
- **Source:** R5 (caption)

## Dark pattern
> NEVER use: design that tricks people into clicking; here only to recognize it
- **Example:** a huge "Yes, continue" over a nearly invisible "no thanks". Give both choices a fair look.
- **Source:** R8

## Known conflicts
> Pairs in this library that fight each other, with the default winner; read for every design
- **Any cursor effect vs phones:** there is no cursor. Give touch its own version (tap, scroll or slow autoplay) or drop it. Never hide content behind hover.
- **Scroll-driven scene vs native scroll:** tie progress to normal scrolling. Do not trap or slow the wheel.
- **3D or particle hero vs speed:** paint the headline and button as normal HTML first and load the scene after. Pause it off screen. Show a still image on weak devices.
- **Big effects vs reduced motion:** with `prefers-reduced-motion`, swap movement for a plain fade or a still.
- **Animated text vs readability:** the final text must be real text in the page, readable by screen readers, and settled within about a second.
- **Odometer vs frequency:** roll numbers that change rarely. For live numbers, use tabular digits and no roll.
- **Two effects on the cursor:** choose one. Magnetic button plus trail plus reveal reads as noise.
- **Infinite canvas vs finding things:** always add a normal list or index next to it.
- **Hidden menu vs finding things:** on a wide screen with about 5 links or fewer, show the links. Hide them behind a button when the page is a story, a portfolio or one big picture, or when they do not fit. Most menus in R17 hide only 4 or 5 links, which suits a showpiece and costs a shop.
- **Dramatic menu vs hero effect:** Layered drawer, Diagonal menu and Page drop each count as the one big moment. With a strong hero, use Top bar menu or Quiet side drawer.
- **Source:** my judgment, from comparing the reels
