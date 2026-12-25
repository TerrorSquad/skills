# skills

Claude Code skills in two plugins. Each one was written after getting it wrong
first, and the mistakes are in the skill.

## `upstream-skills`: fixing bugs in other people's code

| Skill | Use when |
|---|---|
| [upstream-triage](upstream-triage/SKILL.md) | Deciding whether a bug is really in the dependency, then reproducing and fixing it |
| [upstream-pr](upstream-pr/SKILL.md) | Opening the PR: conventions, signing, body, review replies |
| [transcript-archaeology](transcript-archaeology/SKILL.md) | Finding a bug, decision, or workaround from a past session |

`upstream-triage` hands off to `upstream-pr`.

## `web`: web projects

| Skill | Use when |
|---|---|
| [web-app-speed](web-app-speed/SKILL.md) | A web app that loads slowly, serves too much, or stutters |
| [product-branding](product-branding/SKILL.md) | Giving a new product a name, look, logo, social image, landing page and launch post |
| [ssr-hydration-debugging](ssr-hydration-debugging/SKILL.md) | Something works in dev and breaks in a production SSR build |
| [changelog](changelog/SKILL.md) | Finishing a change users will notice, or writing release notes |
| [app-kickoff](app-kickoff/SKILL.md) | Starting a new app from an idea: name check, roadmap, generated project |
| [design-review](design-review/SKILL.md) | Reviewing how an app or site looks, from screenshots |
| [release](release/SKILL.md) | Taking finished work to production and checking what is live |
| [newcomer](newcomer/SKILL.md) | Seeing how the first five minutes go for a new user |
| [site-check](site-check/SKILL.md) | Checking a live site before or after launch |
| [web-security](web-security/SKILL.md) | Adding or reviewing sign-in, access rules, routes or webhooks |

## Install

As a plugin:

```
/plugin marketplace add TerrorSquad/skills
/plugin install upstream-skills@upstream-skills
/plugin install web@upstream-skills
```

To have a project ask for the `web` plugin, put this in its `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "upstream-skills": { "source": { "source": "github", "repo": "TerrorSquad/skills" } }
  },
  "enabledPlugins": { "web@upstream-skills": true }
}
```

Or clone and symlink, which is easier if you want to edit them:

```bash
git clone https://github.com/TerrorSquad/skills
cd skills && for d in */; do
  [ -f "$d/SKILL.md" ] && ln -sfn "$PWD/${d%/}" "$HOME/.claude/skills/${d%/}"
done
```

Skills load at the start of a session, so restart Claude Code after installing.

## Where these came from

Three upstream PRs:

- [docus#1422](https://github.com/nuxt-content/docus/pull/1422) - the sitemap
  emitted relative `<loc>` values because the route read only env vars and
  ignored `site.url` from `nuxt.config`.
- [reka-ui#2866](https://github.com/unovue/reka-ui/pull/2866) - tab triggers
  pointed `aria-controls` at ids that did not exist, because Vue's `useId`
  counter diverged between SSR and hydration.
- [remark-mdc#159](https://github.com/nuxt-content/remark-mdc/pull/159) - an
  unquoted colon in frontmatter silently swallowed every key after it, because
  `parseDocument` collects errors instead of throwing and nobody read them.

Each taught something the hard way:

- **docus** - the fix is usually in the plumbing, not the symptom.
- **reka-ui** - a prior diagnosis is a hypothesis. The first fix passed all 2012
  tests and changed nothing, because the real cause was somewhere else.
- **remark-mdc** - reproduce the exact input you were given. An earlier pass
  called this a non-bug after testing a theory about paragraph wrapping instead
  of the colon that was actually reported.

## Contributing

Issues and PRs welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

[MIT](LICENSE)
