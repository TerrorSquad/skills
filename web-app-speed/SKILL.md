---
name: web-app-speed
description: Make a web app load and respond faster, by measuring first. Use when the user says it is slow, heavy, janky, "optimise performance", "reduce bundle size", "too many bytes", or before calling an app finished. Covers single-page apps with canvas or WebGL, not only documents. For Core Web Vitals auditing in depth, pair it with a Lighthouse-based skill.
---

# Web app speed

Measure, change one cause, measure the same way again. A change without a number is not kept.

## 1. Measure

`node scripts/measure.mjs https://the.site/ /help /app` (needs `@playwright/test` in the project). For each page:
files fetched, JavaScript, CSS, image and font bytes as transferred, first contentful paint, and processor use
while nobody touches it.

- Measure the deployed site, or say that a number is local. Compare only like with like.
- Add the states that matter (a piece open, a chart shown), not only addresses.
- Ask of every page: why does it download this? A text page that fetches the editor is the usual first find.

## 2. Look for these, in this order

| Sign | Usual cause | Fix |
|---|---|---|
| A heavy library on a page that does not use it | a pure helper lives in the same module that imports the library | move the helper to its own module; `import()` the rest when first needed |
| Many files on a simple page | the router prefetches every visible link | prefetch on hover or focus |
| Work while idle | an animation loop, or a view hidden by CSS that still renders | stop the loop, return early when the element has no size, mount on first show |
| Stutter while dragging or typing | a slow calculation recomputed on every step | follow the last change (debounce), memoise; a Worker only if it is still slow |
| Large images | PNG or JPEG at screenshot quality | WebP or AVIF, right size, width and height, lazy below the fold |
| Large entry chunk | locales, icons, SDKs loaded up front | split by route and language; bundle only the icons used |
| Repeat visits download again | missing cache headers | hashed assets `immutable`, pages revalidated |

WASM and instancing are for a measured hot spot, not for a start.

## 3. Keep it

- Run the tests after each change: lazy loading creates races (a key pressed before the view exists).
- A test or a script that fails when a budget is passed, for the one or two numbers that matter.
- Write the numbers, before and after, where the next person will look.

## Testing traps

- Headless Chromium draws WebGL on the processor. On a Mac, `--use-angle=metal --enable-gpu
  --ignore-gpu-blocklist` made a 3D test suite take 3 minutes instead of 8 to 11.
- Parallel agents or jobs each running the whole suite turn timeouts into false failures.
