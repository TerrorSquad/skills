---
name: design-review
description: "Use when asked to review, critique or audit how an app or site looks and feels, its screens, layout, dark mode or phone view."
---

# Design review

Judge pictures, not source. A component file says what should render; a picture shows what does, with real text, real
spacing, both themes and the states nobody opens.

## 1. Photograph everything

Use the project's screenshot command if it has one. If not, write a short Playwright script and keep it in the project.

Cover every page, signed out and signed in, light and dark, desktop and a 360 to 390 px phone, plus dialogs, menus,
empty, error and loading states. Walk the pages folder and the dialog triggers against the list of pictures, and add
what is missing **before** reviewing. A review only covers what it can see.

Two traps:

- **Dirty data.** Start from a freshly reset and seeded database. State left by earlier tests shows banners and errors
  that are not real, and they end up in the review.
- **Old pictures.** A snapshot tool that only rewrites images past a tolerance leaves old screens in the set. For a
  review, rewrite all of them.

## 2. Read the design rules first

Compare `DESIGN.md` or the theme file with what the pictures show. A rule that no longer matches the product is a top
finding, because the next person builds from it.

## 3. Read every picture

Both themes; do not skip the one that is not the default. On each screen ask:

- What is the one thing to do here, and is it the most visible?
- Does anything scroll sideways, or sit on top of something else, on the phone?
- Can the text be read on its background, in both themes?
- Is every label, empty state and error there in every language?

## 4. Write it down

`docs/design-review/YYYY-MM-DD.md`, a new file each time so two reviews can be compared:

1. A short verdict: the two or three things that matter most.
2. Findings by screen, most harmful first: what is wrong, why it matters to the person, the smallest fix, the picture's
   file name. Mark each as a defect or as taste.
3. What works well, and why, so it is not broken while fixing the rest.

Do not fix while reviewing. The list comes first, and the owner picks from it.
