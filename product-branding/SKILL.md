---
name: product-branding
description: Give a new product a coherent identity and public face - positioning, name checks, colours and type, logo and icons, social preview image, landing page, release notes and the launch post. Use when the user says "brand this", "make a logo", "OG image", "landing page", "press kit", "we are launching", or when an app and its site look like two different products.
---

# Product branding

Do the steps in order: each one decides the next. Write the outcome of each into one file, `docs/brand.md` in the
product's repo, so nobody (human or agent) decides it twice.

## 1. One sentence

`<Name> - <what it does> for <who>, without <the pain>.` Add the one thing that is different, and what the product
will never do. If the "why this one" part is weak, fix that first: no logo rescues it. Repeat the sentence as is on
the landing page, the social image, the store or repo description and the posts.

## 2. Name

Before anything is created: domains, the code host, package registries, app stores, a web search for products of the
same name, trademark registers. Say the name aloud in every language of the audience. A plain word (the trade, the
material) is friendly but weak to search and to protect: decide that knowingly. A rename after release touches URLs,
ids and data on users' disks.

## 3. Look: decide tokens, not pages

- Take the palette from the subject's own world (its materials, paper, tools), not from a framework's default.
- Give each colour one job (action, selection, measurement, danger) and keep it everywhere.
- One or two typefaces, self-hosted. One radius scale. Light and dark both designed.
- Every text pair passes AA: test it in code, so a new accent cannot break it.
- Look at three sibling products and choose what makes this one unmistakable. Generated-looking defaults (all-caps
  eyebrow labels, gradient words, identical rounded cards) are a reason to stop and redo.

## 4. Mark

One simple shape that reads at 16 px and as a mono silhouette, taken from the subject. The **same** mark in the
favicon, app icon, header, footer, social image and documents: a header square that differs from the app icon is the
commonest miss. Ship: `icon.svg`, `favicon-32.png`, `apple-touch-icon.png` (180), `icon-192.png`, `icon-512.png`,
a maskable version with the mark inside the safe circle, `theme-color` for both themes.

## 5. Voice

Plain words, short sentences, the user's own vocabulary. Name actions the same in buttons, messages and help. Say
what is not computed or not done. No invented numbers, testimonials or "trusted by". Never send readers to a
competitor, and never run one down.

## 6. Social preview (og:image)

1200x630 (repo social preview: 1280x640). Keep its source as an HTML file next to the PNG and render it with a
headless browser. Contents: mark and name, the sentence, a real screenshot or real output of the product. Readable as
a thumbnail; nothing important near the edges. One per language if the site has two; per-page titles if pages are
shared often. Check the real link in a preview debugger after deploy.

## 7. Landing page

In this order: the sentence and one button; the product itself (a real screen or a live demo, not an illustration);
who it is for; three to six things it does, the differentiator first; proof that is true (who built it and why is
enough); price or "free"; questions people actually ask; the button again. Every claim is checked against the app on
each release. Remove anything that reads as a feature brochure.

## 8. The rest of the public face

Guide, "What's new" written for users, roadmap, privacy, contact or feedback, share-worthy empty states. All wear the
same header, footer and tokens as the app. For media: a `press-kit/` with the mark on light and dark, screenshots
with demo data only, and two lines on who to contact.

## 9. Launch post

Problem in the reader's life, what the thing does, one concrete detail that could only come from having built it,
an honest number or two (checked against git, not memory), what it does not do yet, one link, one question.
Screenshot or short clip. Drafts per language are written, not translated word for word. A person posts it.

## Before calling it done

Screenshot every public page, the app and the social image side by side, light, dark and phone. If one looks like a
different product, it is not done. Search the built site for placeholder text, the framework's default favicon and
title, and leftover working names.
