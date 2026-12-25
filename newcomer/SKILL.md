---
name: newcomer
description: "Use when asked how an app, site or game feels the first time, about onboarding, a tutorial, hints, a product tour or the first five minutes, or when new users give up early."
---

# The first five minutes

You know where everything is, so you cannot see what a newcomer sees. Act it out, photograph it, and write it down
**before** fixing anything. Fixing the first thing you notice changes what comes after it.

## Walk it

- Start empty: a new browser profile, no account, no saved data, the language a new visitor gets.
- Do the obvious thing at each step. Read for a moment, not carefully. Take the first or the biggest choice. Close what
  asks to be closed. Never use what you know from the code.
- Take a picture each time something new appears (a screen, a hint, a dialog, a tour step), with the seconds since the
  start.
- Go to the first real result: the first saved item, the first finished level. Then leave and come back.
- Do it again at phone width.

Script it with Playwright when you will want to compare before and after. Keep the script in the project.

## Ask of each picture

1. What is this, and is it for me?
2. What do I do next?
3. Did the last thing I did work?
4. Is this needed now, or could it wait until it is useful?

## Common finds

- A hint appears before the thing it explains is on screen.
- A tour points at a hidden copy of a button, for example the desktop menu while on a phone.
- A tour misses a step that was added later.
- Several messages arrive at once, and all get closed unread.
- An empty screen with no first action.
- No way back to the start.

## Report

A table: seconds, what appeared, what the newcomer would think, the problem. Then the three worst, each with the
smallest fix. Name the time to the first real result, so the next walk has a number to beat.
