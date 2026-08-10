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
- **Add a regression test, and prove it fails without the fix.** Restore the
  base version of the source file, run the test, watch it fail, put it back. A
  test that passes either way is worth nothing.
- **Write the test in the repo's voice.** Read the neighbouring tests first and
  copy three things: the naming pattern (`should render X when Y`, not a prose
  sentence), the fixture vocabulary (if every test says `Hello World` and
  `John Doe`, use those, not the strings from the bug report), and what they
  assert on. Carrying your reproduction's fixtures into their suite is the
  tell that the test came from outside.
- **Assert the actual defect, not just the new behaviour.** A spy that fires is
  weaker than a spy that fires plus the mangled output it warns about, which
  documents the bug for the next reader.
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

**Keep it short.** Aim for 200-300 words. A maintainer should get it in thirty
seconds. Cut anything that restates the diff, narrates how you found the bug, or
explains a decision nobody questioned. Evidence earns its space: an id that does
not resolve, a before/after count, a spec line. Prose about the evidence does
not.

Short is not terse. Say "the panel keeps its server id" rather than "SSR/CSR id
skew" — plain words in full sentences, just fewer of them. If a reader has to
reread a phrase to parse it, it was compressed too far.

Write it as a person. No em dashes, no marketing voice, no adjective lists.

**Commits: conventional-commit title only, no body.** `fix(tabs): point
aria-controls at the rendered content id` is the whole message. The PR body
carries the explanation, and repeating it in the commit just doubles what
reviewers read. Squash to one commit per logical change rather than shipping a
"fix review feedback" commit alongside the original.

**Signed commits:** some projects require them. Check before pushing rather
than after a bot rejects the PR. Signing is global config, so set it once:

```bash
ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519_signing -N ""
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519_signing.pub
git config --global commit.gpgsign true
```

The key must also be registered on the forge **as a signing key**; an auth key
with the same bytes does not count, and GitHub reports `unknown_key` until it
is. Re-signing existing commits is
`git rebase --exec 'git commit --amend --no-edit -S' <base>`, which rewrites
hashes but changes no content, so diff against the pushed branch to prove it.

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
evidence. A refusal that shows the counts is more persuasive than a fix. Keep
replies to a paragraph per point.

Do not cite commit SHAs in comments. A later squash or amend orphans them, and
the reply then points at a commit nobody can find. Say what changed instead.

Comments are part of the PR's text budget. When you rewrite history or trim the
body, re-read what you already posted: it can contradict the current diff or
reference commits that no longer exist.

## Phase 6 — After

The user's local workaround stays until the fix lands **and** ships in a release
their dependency tree picks up. Say that explicitly. If their workaround has two
halves and you fixed one, name the half that must stay.
