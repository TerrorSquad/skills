---
name: app-kickoff
description: Turns an idea into a checked name, a vision, a backlog, a roadmap and a generated project. Use when someone says "I have an idea for an app", "I want to build X", "let's brainstorm app ideas", "plan the roadmap for my new app" or "what should v1 be", before a repository exists. Not for planning a feature of an app that already exists.
---

# App kickoff: from an idea to a project

The person should only have to say what is new about this app. Everything a starter template already decides
(sign-in, languages, themes, accessibility, tests, hooks, changelog, deploy) is not a question.

Files go to `<notes>/<app>/`, where `<notes>` is the owner's private notes repository. Ask where it is if unknown.
Never put them in a public repository.

Ask one question at a time and stop at the end of each stage. When told to decide yourself, still do every stage, and
list each decision under **Owner decides** with your pick and the other choice.

## 1. `vision.md`

1. **For whom**: one person, concretely: what they use today and what annoys them.
2. **Demand**: at least three signals from the last two years, each a link you opened, with its date: people asking
   for such a thing, leaving an incumbent, or missing it on their system. Without web access write **not checked**.
3. **The tasks**: three or four things the app must make effortless, each starting with a verb.
4. **Why better** than the two or three apps they would otherwise use (price, platforms, last release).
5. **Never**: what the app will never do, each one something a test could hold.
6. **The name check**.

Stop here, and say so, when demand has fewer than three signals or a free, maintained app already serves that person
well. A cheap stop is a good outcome.

### The name check

A name ends up in package names, addresses, stored keys and links, so check it before using it anywhere. A name the
owner gave is a candidate. Look up the domains (`.com`, `.app`, `.dev`), GitHub, package registries, app stores, a
web search for `<name> app`, and the trademark registers (EUIPO, USPTO, classes 9 and 42). The same name in the same
space, or a registered mark, rules it out: offer three that pass.

## 2. `backlog.md`

Brainstorm wide, then write each idea as a line the owner ticks:

```
- [ ] **Resume where you left off** (S, ★★): reopening plays from where it stopped; check: quit mid-way, reopen, press play; from: a competitor.
```

Size S (a day), M (days), L (weeks). Stars for how hard it is to copy. Every line has a **check**: what a person does
and sees when it works. Tick in advance only what the tasks need.

## 3. `roadmap.md`

Only ticked lines. Milestones of 5 to 8 items, each with: a goal a person would notice, its items, what it depends
on, decisions its plan must make first, screens that change, and **Done when**.

**M1 is the smallest app the person would actually use for one task**, end to end. A skeleton is part of M1, never a
milestone. End with **Not now**: every unticked line. Name the riskiest unknown and the milestone that settles it.

## 4. The project

Pick what the template needs, state each pick with its reason, and ask only about what is left open:

| Choice | Pick |
|---|---|
| Data | none for a site with nothing to sign in to; D1 for one person or small data on Cloudflare; Supabase for organisations, row rules or live data |
| Host | Cloudflare for none or D1; Vercel for Supabase |
| Features | only what a ticked line or the launch needs |

For a web app or site, from [gstack](https://github.com/TerrorSquad/gstack):

```sh
gh repo create my-app --template TerrorSquad/gstack --private --clone && cd my-app
mise trust && mise install && pnpm install
pnpm run setup --data d1 --host cloudflare --with changelog,feedback,docs --name "My App" --yes
```

Read `SETUP.md` there first: it lists the features. For a desktop app in Rust, use
[gpui-stack](https://github.com/TerrorSquad/gpui-stack). Creating a repository is the owner's click: ask first.

Then put `vision.md`'s **Never** list into the new README, and plan M1.

## Red flags

| Thought | Instead |
|---|---|
| "The owner already named it" | Run the name check. |
| "Obviously people want this" | Show three links from people who said so, or stop. |
| "Which auth and testing library should we use?" | The template decided. Do not ask. |
| "M0: set up the skeleton" | Fold it into M1. |
| "Keep every feature, we can remove later" | Unpicked code misleads the next agent. Pick. |
