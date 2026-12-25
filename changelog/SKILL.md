---
name: changelog
description: "Use when a change that users will notice is being finished or shipped, or when someone asks for a changelog, release notes or a What's new entry."
---

# Changelog for users

A project often has two changelogs, and mixing them loses work.

| | For | Written by |
|---|---|---|
| `CHANGELOG.md` | developers, by version | often a tool (release-please, changelogen) |
| "What's new" in the app or site | the people using it, by date | you |

Before editing either one, look for the tool: a release-please config, `changelogen` in the release script, a bot's open
release request. A hand edit to a generated file is overwritten at the next release. Then find the feed users see by
searching for `changelog` or "What's new". If there is none, ask before adding one.

In some projects `CHANGELOG.md` is the hand-written one that the app shows. Read how the page gets its text.

## What earns an entry

A new page or action, a visible change to an existing one, a bug the person could have hit. Not tests, refactors,
tooling, or speed work nobody can feel. Write it in the same change: a user-facing commit is not done without it.

## How to write it

- What the person can now do or sees, in their words. "Files now download side by side", not "jobs run per host".
- A fix says what was wrong from their side and that it is right now.
- Short sentences, second person. No commit hashes, ticket numbers or version numbers in a dated feed.
- Every language the app has, in the same change.

## Traps

- **One entry per date.** If today has one, add to it. A page that prints a date per entry shows the date twice.
- **Today's real date**, never ahead. Check the shown date with a day above 12, so a swapped day and month is visible.
- **A top block that sets the version.** If the app reads its current version from the newest block, an `Unreleased`
  heading breaks it. Search the tests for the version before changing the heading.
- **No "show me" links** to places in the interface. The interface moves and old entries keep pointing.

## What goes with it

If the project has a roadmap page, move the item to shipped. If the change adds or moves something people have to find,
update the help page that names it.
