# Contributing

## What belongs here

Skills for situations where the obvious approach fails and the reason is not
guessable. A skill earns its place by encoding something that cost someone a
day, not by restating good practice.

Concretely, a good addition:

- names the wrong turn, not just the right one
- is specific enough to be verifiable ("grep the bundle for your patch" beats
  "make sure the patch applied")
- has been used at least once on real work

## Format

One directory per skill, containing `SKILL.md` with frontmatter:

```markdown
---
name: kebab-case-name
description: What it does, then "Use when ..." with the phrases a user would actually type.
---
```

List the new directory under one plugin in `.claude-plugin/marketplace.json`,
or installing the plugin leaves it out. `python3 check.py` checks this.

The `description` is what the model matches against, so write the triggers as
real sentences someone would say, not keywords.

Keep skills under about 900 words. Past that, look for a split: two jobs in one
file get skimmed rather than followed.

## Style

- Plain words in full sentences. Short is not terse.
- No em dashes, no marketing voice, no adjective lists.
- Commands and code over description of commands and code.

## Commits

Conventional commits, title only, no body. Squash to one commit per change.

## Releases

Semver, tagged `vX.Y.Z`, with a matching `CHANGELOG.md` entry and a version bump
of the plugin in `.claude-plugin/marketplace.json`.

- **patch** - wording, fixes, clarifications
- **minor** - a new skill, or new guidance in an existing one
- **major** - a skill renamed, removed, or split, since that changes what
  installed setups resolve
