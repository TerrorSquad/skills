---
name: product-branding
description: Give a web app a coherent identity and public face, from facts to a live, checked result - positioning, name, colours and type, logo and icons, social preview images, landing page, guide and release notes, press kit and launch posts. Use when the user says "brand this", "make a logo", "OG image", "landing page", "press kit", "social images", "we are launching", "launch post", or when an app and its site look like two different products. Also for a redesign or an audit of an existing brand.
---

# Product branding

The product decides the form. Two products taken through this skill should not look alike; if they do, it failed.

## How to run it

- **Start from what exists.** Read the README, docs, the app itself, its tokens and assets, git history, and the
  agent's memory of the owner's taste. Ask only what the code cannot tell, at most four questions at a time.
- **One file of record:** `docs/brand.md` (start from [assets/brand-template.md](assets/brand-template.md)). Every
  phase writes its outcome there with a status: draft, approved, shipped.
- **Never invent** a number, quote, customer, logo of a user, or feature. Unknown is an open question.
- **Gates:** the owner approves the sentence, the name and the mark before anything is built on them. Show options,
  recommend one, say its risk.
- **Checklist:** put [assets/checklist.md](assets/checklist.md) into `docs/brand.md` first and work from it. Asked to
  "do the branding", this is the list of what to do; report what stayed open and why.
- **Audit mode:** for an existing product, run `scripts/doctor.py --repo . <url>`, screenshot every public page and the app
  side by side, and report gaps by phase before changing anything.

## Phases

| # | Phase | Leaves | Read |
|---|---|---|---|
| 1 | Facts and positioning | brief and the one sentence | [references/positioning.md](references/positioning.md) |
| 2 | Name | checks and the pick | [references/positioning.md](references/positioning.md#name) |
| 3 | Colours, type, voice | tokens in code with a contrast test | [references/identity.md](references/identity.md) |
| 4 | Mark | SVG masters and the icon set | [references/identity.md](references/identity.md#mark) |
| 5 | Screens of the product | a repeatable capture script, light and dark | [references/pages.md](references/pages.md#screens) |
| 6 | Landing page and public pages | live pages | [references/pages.md](references/pages.md) |
| 7 | Social preview and images | HTML sources and PNGs | [references/pages.md](references/pages.md#social-preview) |
| 8 | Launch | press kit, posts, order of posting | [references/launch.md](references/launch.md) |
| 9 | Verify | `doctor.py` clean, side-by-side screenshots | below |

## Done means

- `python3 scripts/doctor.py --repo . https://the.site/` reports no failures and no open checklist item.
- Every public page, the app and the social image are screenshotted light, dark and phone, and look like one product.
- A stranger can say what it is and for whom after five seconds on the first screen.
- The landing page could not be handed to another product by swapping the name.
- Every claim on it was checked against the running app today.
- The built site has no framework default title or favicon, placeholder text or old working names.

## Companions

If installed, use them for depth and keep the decisions in `docs/brand.md`: a frontend or visual design skill for
phase 6, `logo-design` (kaankiziltug/logo-design-skill) for phase 4, a copy-editing skill for phase 8.
