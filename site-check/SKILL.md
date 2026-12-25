---
name: site-check
description: "Use when asked to check a live website before or after launch, whether it is ready, what pages it is missing, or why a shared link looks bare or search does not find it."
---

# Check a live site

Walk the deployed site, not the dev server. Read only: no sign-ups, orders or messages unless the owner agrees.

## Pages

| Page | Plain site | App | Check |
|---|---|---|---|
| Landing | yes | yes | what it is, for whom, a real screenshot, one main button with one verb |
| Privacy | yes | yes | matches what the code does |
| Terms | if it sells or advises | yes | |
| Contact | yes | yes | a real address; a business names its company |
| Not found and error | yes | yes | status 404 or 500, the reader's language, a way back |
| Sign in, up, reset, confirm | | yes | links from email also work in another browser |
| Account | | yes | password, sessions, delete |
| What's new | | yes | the newest entry matches what is live |
| Help | optional | if a task takes over a minute | labels match the app |
| Pricing | if it costs | if it costs | a number or a range |
| Health or version address | | yes | |

## Search and sharing

- `/robots.txt` and `/sitemap.xml` answer. Every `<loc>` is a full address, not a path.
- Each public page has its own title and description.
- `og:image` is a full address and returns an image. Fetch it: a file that silently failed to generate leaves a bare
  link everywhere it is shared.
- There is an icon.
- One host is the real one. The others redirect to it, and links in email use it.

## Honesty

- The text matches the product: no "sign up and start" that ends at a waiting list.
- No invented quotes, user counts or "only 5 places left". No demo accounts or placeholder text left in.
- The privacy page names what is stored, the analytics and outside services actually loaded (look at the network
  requests), and how to delete an account.

## Screens

At 360 px: no sideways scroll, no fixed button over content, the header fits. Both themes. Every page in every
language, and the language switch stays on the same page.

## Report

One table: page or check, result, what is wrong, smallest fix. Worst first. Say what you could not check.
