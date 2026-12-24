# Screens, landing page, social preview

## Screens

- Capture the real app with a script kept in the repo (Playwright), with demo data only, light and dark, so
  releases can retake them. Set the viewport to the area wanted rather than cropping.
- Wait for fonts and for the thing shown, never a fixed time; turn motion off.
- Keep one story across shots: the same project, names and numbers.
- WebP, explicit width and height, `alt`, lazy below the first screen. Look at every file.

## Structure

List the visitor's questions in the order they arise (what is it, is it for me, does it really do X, what does it
cost, what about my data, how do I start). Each section answers one; a section that answers none is cut. For each
section be able to say which fact about this product calls for that form. "That is how landing pages do it" is not
a fact.

Usual spine: the sentence and one button; the product working (a real screen or a small live demo); the one moment
that shows the core mechanic; three to six things, differentiator first; who made it and why; price; questions; the
button again.

- One loud thing per screen: one accent, one moment of motion.
- Motion explains what happens; honour `prefers-reduced-motion`; everything readable without it.
- Compare with ways of working rather than named rivals; if products are named, date it, cite public docs, and
  never send readers to them.
- A waitlist or form has real pending, done and error states, tested from the production domain.

## Public pages

Guide (by task, categorised once it passes a screenful), "What's new" in users' words, roadmap without invented
dates, FAQ, privacy (every outside service named), contact or feedback. Same header, footer and tokens as the app,
sticky header, anchors that land below it.

## Social preview

- 1200x630; a repository preview is 1280x640. Keep the source as HTML beside the PNG and render it:
  `npx playwright screenshot --viewport-size=1200,630 file://$PWD/og.html og.png`
- Mark and name, the sentence, a real screenshot or real output. Legible at 400 px wide; nothing within 60 px of an
  edge. One per language; per-page titles if pages get shared.
- Meta: `og:title`, `og:description`, `og:image` (absolute URL), `og:image:width`, `og:image:height`, `og:url`,
  `twitter:card=summary_large_image`. After deploy, try the link in a preview debugger.
- Feed posts: 1080x1350 (portrait), 1600x900 (landscape), 1080x1080. One idea per image, the product's own canvas.

## Search basics

A unique title and description per page, one `h1`, `robots.txt`, `sitemap.xml`, canonical URLs, a `lang`
attribute that follows the language shown.
