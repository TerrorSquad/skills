# Colours, type, voice, mark

## Colour

- Take hues from the product's world, not a framework's default. Name each by its role: action, selection,
  measurement, danger, success, warning. One job per colour; an accent spread everywhere stops meaning anything.
- Neutrals carry a slight tint of the brand; pure grey reads as unchosen.
- Define tokens once (CSS variables), light and dark each designed, not inverted.
- Test contrast in code: 4.5:1 for text, 3:1 for large text and control edges, in every theme and accent. Check
  text on the accent button, muted text on tinted panels and disabled controls: they fail first.
- Never colour alone: add a word or a shape.

## Type

One family, or two that are clearly different, self-hosted with the needed scripts and diacritics checked. A short
scale with fixed weights. Tabular digits wherever numbers are compared.

## Voice

Plain words, short sentences, the user's vocabulary. One name per action across buttons, messages and help. Errors
say what happened and what to do. Say what is not computed. Write each language on its own rather than translating
word for word.

## Looks generated: remove

Gradient blobs or glows behind the hero; gradient or single-highlighted words in headlines; all-caps or pill
eyebrows; emoji as icons; fake notifications floating over a screenshot; identical rounded cards in threes; fade-up
on every section; invented stat tiles; "seamless", "effortless", "supercharge"; browser chrome around every shot.
The cure is a detail only this product has, not a different ornament.

## Mark

- Brief first: three to five adjectives, the category's clichés (off limits), where it must work.
- Write eight to twelve one-sentence ideas, build the three most different in black only, as clean SVG paths with no
  live text. Judge them at 16, 32 and 64 px, in one colour, reversed and beside competitors. Show three, recommend
  one, then wait.
- Evoke rather than draw the product. If it cannot be explained in a sentence or breaks at 16 px, drop it.
- The **same** mark everywhere: favicon, app icon, header, footer, social images, documents, e-mails.
- Ship: `icon.svg`, `favicon.ico` or `favicon-32.png`, `apple-touch-icon.png` (180), `icon-192.png`,
  `icon-512.png`, a maskable 512 with the mark inside the central 80 %, `manifest.webmanifest`, `theme-color` per
  theme; wordmark lockups for light and dark.
