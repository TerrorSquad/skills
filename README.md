# skills

Personal Claude Code skills, written from things that actually went wrong.

| Skill | Use when |
|---|---|
| [upstream-contribution](upstream-contribution/SKILL.md) | A bug looks like it lives in a dependency and might deserve a PR |
| [ssr-hydration-debugging](ssr-hydration-debugging/SKILL.md) | Something works in dev and breaks in a production SSR build |
| [transcript-archaeology](transcript-archaeology/SKILL.md) | Finding a bug, decision, or workaround from a past session |

## Install

Skills are picked up from `~/.claude/skills/`. Symlink them so edits here apply
everywhere:

```bash
for d in */; do
  ln -sfn "$PWD/${d%/}" "$HOME/.claude/skills/${d%/}"
done
```

Or copy `cp -R <skill> ~/.claude/skills/` if you would rather they not move
under you.

## Where these came from

Two upstream PRs and one non-bug:

- [docus#1422](https://github.com/nuxt-content/docus/pull/1422) - sitemap emitted
  relative `<loc>` values because the route read only env vars and ignored
  `site.url` from `nuxt.config`.
- [reka-ui#2866](https://github.com/unovue/reka-ui/pull/2866) - tab triggers
  pointed `aria-controls` at ids that did not exist, because Vue's `useId`
  counter diverged between SSR and hydration.
- `@nuxtjs/mdc` inline code rendering, investigated and **not** a bug. The
  markup was correct; the grey bars were theme CSS.

The last one is why `upstream-contribution` leads with triage. Most suspected
upstream bugs are not upstream bugs.
