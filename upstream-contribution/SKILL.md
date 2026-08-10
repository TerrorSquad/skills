---
name: upstream-contribution
description: Turn a bug you hit in a third-party dependency into a merged upstream fix. Use when the user says "report this upstream", "can we fix this in the library", "open a PR against <package>", "is this a bug in <dep>", or when a workaround is about to be written for someone else's defect. Covers triage (is it really upstream?), reproduction, the fix, and the PR.
---

# Upstream contribution

Most "upstream bugs" are not. The ones that are get merged when they arrive with
a reproduction the maintainer can run and a diff that matches the project's own
idiom. This skill is the path from symptom to merged PR.

## The order that matters

Reproduce before you diagnose. Diagnose before you fix. Fix before you write
prose. Every step skipped shows up later as a wrong PR.

## Phase 1 — Is it actually upstream?

Four questions, in order. Stop at the first "no".

1. **Is the defect in their code or yours?** Read the dependency's source in
   `node_modules` / the crate registry. Not the docs, the source. Most
   suspected upstream bugs are the caller holding it wrong.
2. **Is it a bug or documented behavior?** Behavior you find surprising but
   that matches the docs is a docs issue at best. Filing it as a bug gets it
   closed.
3. **Does it still exist on latest?** Diff the relevant source between the
   installed version and latest. If the file is byte-identical, upgrading will
   not help the user either, and that is worth telling them.
4. **Has someone already reported it?** `gh issue list --repo O/R --search
   "<terms>" --state all`, and the same for PRs. Read the closed ones too: a
   closed issue on the same code path often contains the fix that introduced
   your regression.

**Design decisions are not bugs.** "Library only supports X, we need Y" is a
feature request needing maintainer buy-in before any code. Say so rather than
filing it as a defect.

## Phase 2 — Reproduce cold

Build a minimal project from scratch, outside the user's repo. Not a copy of
their app, the smallest thing that shows the defect.

**Reproduce the user's exact input, not your theory of it.** If they paste two
samples and say one works, diff those two strings and start from the difference.
A repro built from your mental model of the bug tests your model, and passing it
proves nothing about their case. This is the single cheapest way to be wrong
with confidence.

If it does not reproduce minimally, **do not guess at a fix**. Go back to the
user's real app and instrument it until you know why the minimal case differs.
The gap between them is the actual bug.

Two anti-patterns, both expensive:

- **Trusting a prior diagnosis.** A conclusion from a past session (yours or a
  transcript's) is a hypothesis, not a finding. Verify it cold. Plausible
  diagnoses that are wrong on mechanism are common, and a fix built on one
  passes every test and changes nothing.
- **Testing a patch that isn't loaded.** After patching `node_modules`, grep the
  built output for your change before believing the result. Package managers
  keep several copies of the same dependency (pnpm's store, a bundler's
  pre-bundle, a peer's private copy). Patch every copy, clear the build cache,
  and confirm the old code is gone from the bundle.

Get a clean A/B: unpatched fails, patched passes, same command.

## Phase 3 — The fix

- **Match the project's idiom.** Find an existing solution to the same class of
  problem in their codebase and copy its shape. A diff that looks like the
  surrounding code needs no defending.
- **Smallest change that fixes the cause**, not the symptom. If you are
  rewriting an attribute after render, you are patching a symptom.
- **Add a regression test, and prove it fails without the fix.** Stash the fix,
  run the test, watch it fail, unstash. A test that passes either way is worth
  nothing.
- **Run their gates**, whatever CI runs: lint, typecheck, full suite, build.
  Report exit codes, not impressions. `build` often runs `type-check` first and
  is the gate a test-only run misses.
- **Match their comment density.** Measure it rather than guessing: count
  comment lines against code lines in the file you are editing and its
  neighbours. A three-line explanation in a file whose comments are all
  single-line terse one-liners reads as noise, however true it is.
- **Flag breaking changes yourself.** If you changed an exported type or
  signature, say so in the PR and offer the non-breaking variant.

## Phase 4 — The PR

Check for `CONTRIBUTING.md` first. If absent, derive conventions from CI config
and the titles of recently merged PRs. Confirm the base branch: it is not always
`main` (`gh repo view O/R --json defaultBranchRef -q .defaultBranchRef.name`).

Body structure that works:

```
## Problem       what breaks, with the offending code quoted
## Reproduction  the smallest thing they can run
## Fix           what you changed and why that is the cause
## Verified      test counts, gates, exit codes
## Breaking      only if it is
```

Write it as a person. No em dashes, no marketing voice, no bullet lists of
adjectives. Short sentences that a maintainer can skim in thirty seconds.

**Attribution:** ask before adding AI co-authorship trailers. Some maintainers
are indifferent; a few will reject on sight. Default to the user's own name.

**Forking and pushing is outward-facing.** Confirm before creating a public
fork, pushing a branch, or opening a PR. Approval for one is not approval for
the next.

## Phase 5 — Review feedback

Automated reviewers (CodeRabbit and friends) mix real findings with rules that
do not apply. Check each claim against the repo before acting:

- **A finding about behaviour**: verify it is reachable. Write the failing test
  first. If it passes unchanged, the finding is theoretical, and saying so with
  evidence is a better answer than machinery nobody needs.
- **A finding citing "coding guidelines"**: check what the code actually does.
  A `CLAUDE.md` naming one test library while 66 files use another means the
  guideline is aspirational. Consistency with the file you are editing usually
  wins, and offering a separate standardising PR is the graceful out.

**Verify against the base branch, not a stash.** Once the fix is committed on
your branch, `git stash` only reverts uncommitted edits and your "fails without
the fix" check silently becomes a no-op. Use `git show <base>:<path>` instead.

Reply to every point, including the ones you decline, with the reason and the
evidence. A refusal that shows the counts is more persuasive than a fix.

## Phase 6 — After

The user's local workaround stays until the fix lands **and** ships in a release
their dependency tree picks up. Say that explicitly. If their workaround has two
halves and you fixed one, name the half that must stay.
