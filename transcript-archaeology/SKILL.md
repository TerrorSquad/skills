---
name: transcript-archaeology
description: Find something from a past Claude Code session - a bug you hit, a decision, a workaround, a thing you said you would do later. Use when the user says "we found a bug in X once", "what did we decide about Y", "didn't we hit this before", "find that conversation where", or refers to work from a session you have no context for.
---

# Transcript archaeology

Sessions live as JSONL under `~/.claude/projects/<slugified-cwd>/`. The user
remembers something happened; your job is to find it without reading 300MB.

## Sweep everything, including subagents

```
~/.claude/projects/<project>/<session-id>.jsonl              top level
~/.claude/projects/<project>/<session-id>/subagents/*.jsonl  delegated work
```

**Subagent transcripts are where careful diagnostic work lives**, because that
is what gets delegated. A sweep that only reads top-level files will miss
findings and report "not found" with false confidence. Count both before
starting:

```bash
find ~/.claude/projects -name "*.jsonl" | wc -l
find ~/.claude/projects -path "*/subagents/*.jsonl" | wc -l
```

## Search strategy

Grep the raw lines first to pick candidate files, then parse JSON only for
those. Full JSON parsing of every file is slow and usually unnecessary.

```python
for line in open(path, errors='replace'):
    if 'keyword' not in line.lower():
        continue          # cheap reject before json.loads
    d = json.loads(line)
    c = d.get('message', {}).get('content')
    if isinstance(c, list):
        c = ' '.join(x.get('text','') for x in c
                     if isinstance(x, dict) and x.get('type') == 'text')
```

Filter out `<system-reminder>`, `<command-name>`, and `Caveat:` blocks. Note
that `type: "user"` includes subagent dispatch prompts, which are not things the
user said.

## Search by symptom, not by label

The biggest failure mode is searching for the word you would use rather than the
word that was written. Nobody writes "upstream bug" in the moment. They write
"silently drops", "only reads env vars", "never fires", "had to work around".

Search several vocabularies at once:

| Looking for | Terms that actually appear |
|---|---|
| A dependency defect | silently, only reads, never consulted, ignores, pre-existing, workaround, shipped without |
| A decision | instead of, decided, going with, rather than, we settled |
| Deferred work | later, for now, not fixed, TODO, revisit, punted |
| An approval | short user replies near the proposal: "yes", "go ahead", "do it" |

**Also grep the working tree, not just transcripts.** A workaround usually ships
with a comment explaining itself. `grep -rn "upstream\|workaround" --include=*.ts
--include=*.vue` over the repo often finds in one command what a transcript
sweep misses, and it proves the thing actually shipped.

## Reporting back

- **Quote the transcript.** The user is checking your memory against theirs.
- **Say which file and roughly when.** It lets them confirm.
- **Separate "we diagnosed this" from "we verified this".** A conclusion written
  mid-session is a hypothesis. Say so rather than presenting it as established.
- **Distinguish shipped from discussed.** Check whether the fix is in the repo.
  "We said we would patch it" and "there is a patch" are different answers.

## When the user says you missed something

They are usually right, and the reason is usually mechanical: you searched
top-level only, or you searched for the label instead of the symptom. Say which
gap it was rather than treating it as a memory dispute. Then widen and re-run.
