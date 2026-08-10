---
name: upstream-pr
description: Open a pull request against someone else's repository and get it merged - conventions, commit signing, PR body, and handling review feedback. Use when the user says "open a PR against <repo>", "report this upstream", or after a fix for a third-party project is written and verified.
---

# Upstream PR

The fix is written and verified. This skill gets it merged. Finding and fixing
the bug is [upstream-triage](../upstream-triage).

## Before you push

Check for `CONTRIBUTING.md`. If absent, derive conventions from the CI config
and the titles of recently merged PRs.

Confirm the base branch, it is not always `main`:

```bash
gh repo view O/R --json defaultBranchRef -q .defaultBranchRef.name
```

**Signed commits:** some projects require them, and a bot rejects the PR after
you push rather than before. Signing is global config, so set it once:

```bash
ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519_signing -N ""
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519_signing.pub
git config --global commit.gpgsign true
```

The key must also be registered on the forge **as a signing key**. An auth key
with the same bytes does not count, and GitHub reports `unknown_key` until it
is. Granting the CLI scope is not the same as uploading the key: check
`gh api /user/ssh_signing_keys` actually lists it.

Re-signing existing commits:

```bash
git rebase --exec 'git commit --amend --no-edit -S' <base>
```

That rewrites hashes but changes no content, so diff against the pushed branch
to prove it.

**Forking and pushing is outward-facing.** Confirm before creating a public
fork, pushing a branch, or opening a PR. Approval for one is not approval for
the next.

**Attribution:** ask before adding AI co-authorship trailers. Some maintainers
are indifferent, a few reject on sight. Default to the user's own name.

## Commits

**Conventional-commit title only, no body.** `fix(tabs): point aria-controls at
the rendered content id` is the whole message. The PR body carries the
explanation, and repeating it doubles what reviewers read.

Squash to one commit per logical change. A "fix review feedback" commit
alongside the original is two commits describing one change.

## The PR body

```
## Problem       what breaks, with the offending code quoted
## Reproduction  the smallest thing they can run
## Fix           what you changed and why that is the cause
## Verified      test counts, gates, exit codes
## Breaking      only if it is
```

**Aim for 200-300 words.** A maintainer should get it in thirty seconds. Cut
anything that restates the diff, narrates how you found the bug, or defends a
decision nobody questioned. Evidence earns its space: an id that does not
resolve, a before/after count, a spec line. Prose about the evidence does not.

Short is not terse. Say "the panel keeps its server id" rather than "SSR/CSR id
skew". Plain words in full sentences, just fewer of them. If a reader has to
reread a phrase to parse it, it was compressed too far.

Write it as a person. No em dashes, no marketing voice, no adjective lists.

## Review feedback

Automated reviewers mix real findings with rules that do not apply. Check each
claim against the repo before acting:

- **A finding about behaviour**: verify it is reachable. Write the failing test
  first. If it passes unchanged, the finding is theoretical, and saying so with
  evidence beats machinery nobody needs.
- **A finding citing "coding guidelines"**: check what the code actually does. A
  `CLAUDE.md` naming one test library while 66 files use another means the
  guideline is aspirational. Consistency with the file you are editing usually
  wins, and offering a separate standardising PR is the graceful out.

**Verify against the base branch, not a stash.** Once the fix is committed on
your branch, `git stash` only reverts uncommitted edits, so the "fails without
the fix" check silently becomes a no-op. Use `git show <base>:<path>` instead.

Reply to every point, including the ones you decline, with the reason and the
evidence. A refusal that shows the counts is more persuasive than a fix. Keep
replies to a paragraph per point.

**Do not cite commit SHAs in comments.** A later squash orphans them and the
reply points at a commit nobody can find. Say what changed instead.

Comments are part of the PR's text budget. After rewriting history or trimming
the body, re-read what you already posted: it can contradict the current diff.

## After it lands

The user's local workaround stays until the fix ships in a release their
dependency tree picks up. Say that explicitly. If their workaround has two
halves and you fixed one, name the half that must stay.
