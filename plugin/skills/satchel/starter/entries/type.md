# Moving type

The final words must be real, readable text. Build notes are mine unless marked stated.

## Text decode
> Letters scramble, then resolve into the headline; tech, security, developer tools
- **Timing:** about 1.2s, resolving left to right while the color goes from pale orange to black (seen)
- **Build:** a monospaced font so nothing shifts; hide the scramble from screen readers. Play once.
- **Source:** R13

## Elastic text
> Letters nearest the cursor stretch far down, then snap back; loud, young brands
- **Seen as:** JUICYLADS in tall white letters on black.
- **Build:** split letters, `scaleY` from the top by distance to the cursor. A variable font looks better than plain scaling.
- **Source:** R15

## Video inside letters
> Each letter plays a different video on hover; art, music, events
- **Seen as:** WARHOL in pale pink on black.
- **Build:** `background-clip: text` for images, SVG mask for video. Load only on hover.
- **Source:** R15

## Kinetic type
> Letters flip and spin into the word; launch films, intros
- **Source:** R7

## Typewriter
> Text appears a character at a time; AI replies, prompt demos
- **Avoid when:** used on headlines. It slows reading and has become a cliche.
- **Source:** R7
