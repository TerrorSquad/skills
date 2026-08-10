---
name: upstream-triage
description: Work out whether a bug lives in a dependency or in your own code, then reproduce and fix it. Use when the user says "is this a bug in <package>", "can we fix this in the library", or when a workaround is about to be written for someone else's defect. Stops before the PR - see upstream-pr for that.
---

# Upstream triage

Most "upstream bugs" are not. This skill decides whether one is, reproduces it
cold, and writes the fix. Opening the PR is [upstream-pr](../upstream-pr).

Reproduce before you diagnose. Diagnose before you fix. Every step skipped shows
up later as a wrong PR.

## Is it actually upstream?

Four questions, in order. Stop at the first "no".

1. **Is the defect in their code or yours?** Read the dependency's source in
   `node_modules` or the crate registry. Not the docs, the source. Most
   suspected upstream bugs are the caller holding it wrong.
2. **Is it a bug or documented behaviour?** Behaviour you find surprising but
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

## Reproduce cold

Build a minimal project from scratch, outside the user's repo. Not a copy of
their app, the smallest thing that shows the defect.

**Reproduce the user's exact input, not your theory of it.** If they paste two
samples and say one works, diff those two strings and start from the difference.
A repro built from your mental model tests your model, and passing it proves
nothing about their case. This is the cheapest way to be wrong with confidence.

If it does not reproduce minimally, **do not guess at a fix**. Go back to the
real app and instrument it until you know why the minimal case differs. The gap
between them is the actual bug.

Two anti-patterns, both expensive:

- **Trusting a prior diagnosis.** A conclusion from a past session is a
  hypothesis, not a finding. Verify it cold. Plausible diagnoses that are wrong
  on mechanism are common, and a fix built on one passes every test and changes
  nothing.
- **Testing a patch that isn't loaded.** After patching `node_modules`, grep the
  built output for your change before believing the result. Package managers
  keep several copies of the same dependency (pnpm's store, a bundler's
  pre-bundle, a peer's private copy). Patch every copy, clear the build cache,
  and confirm the old code is gone from the bundle.

Get a clean A/B: unpatched fails, patched passes, same command.

## The fix

- **Match the project's idiom.** Find an existing solution to the same class of
  problem in their codebase and copy its shape. A diff that looks like the
  surrounding code needs no defending.
- **Smallest change that fixes the cause**, not the symptom. If you are
  rewriting an attribute after render, you are patching a symptom.
- **Add a regression test, and prove it fails without the fix.** Restore the
  base version of the source file, run the test, watch it fail, put it back. A
  test that passes either way is worth nothing.
- **Write the test in the repo's voice.** Read the neighbouring tests and copy
  three things: the naming pattern (`should render X when Y`, not a prose
  sentence), the fixture vocabulary (if every test says `Hello World` and
  `John Doe`, use those, not strings from the bug report), and what they assert
  on. Carrying your reproduction's fixtures into their suite is the tell that
  the test came from outside.
- **Assert the actual defect, not just the new behaviour.** A spy that fires is
  weaker than a spy that fires plus the mangled output it warns about, which
  documents the bug for the next reader.
- **Run their gates**, whatever CI runs: lint, typecheck, full suite, build.
  Report exit codes, not impressions. `build` often runs `type-check` first and
  is the gate a test-only run misses.
- **Match their comment density.** Measure it rather than guessing: count
  comment lines against code lines in the file you are editing and its
  neighbours. A three-line explanation in a file whose comments are all terse
  one-liners reads as noise, however true it is.
- **Flag breaking changes yourself.** If you changed an exported type or
  signature, say so and offer the non-breaking variant.

Once the fix is written and verified, go to [upstream-pr](../upstream-pr).
