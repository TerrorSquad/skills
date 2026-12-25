---
name: release
description: "Use when finished work should reach production, or someone says release, ship, deploy, publish, merge it to main or bump the version."
---

# Release

If the project has a `ship` or `release` script, or its own release notes in `CLAUDE.md`, follow that. This is for what
they leave out, and for projects without one.

## Before anything

- **Find out what a push and a merge set off:** CI workflows, a host that builds every branch, a bot that opens release
  requests. Ask before starting anything that costs money or goes live, unless the project says it is approved.
- **The version is new:** no tag has it yet. Find every place that holds it (a package file, a constant in the source, a
  test that expects it).
- **The changelog is written.** See the `changelog` skill.

## Verify

Run type check, lint, unit and end-to-end tests here, on the finished branch. Read the counts; never report green
without them.

End-to-end tests must run against a build of **this** code. If a server from earlier still holds the port, they pass
against old code. Check the port is free first.

## Ship, stopping at the first failure

1. Pull request, merge, pull the merged branch.
2. **Database first** when the new code needs a new column or table. When something is removed, deploy the code first.
3. Tag, then deploy.
4. If it stopped halfway, after a merge, finish by hand in the same order. Do not start over.

## Look at what is live

A deploy command that exits 0 has not shown that the site works.

- The health or version address reports the **new** version. Allow some seconds.
- Every script and style the home page asks for returns 200.
- Send one real form or POST from a real page. A framework upgrade can break request protection for every POST while
  all pages still load.
- A file that no longer exists returns 404, not the app's page. A page cached under a script's address stays broken for
  as long as the cache lasts.
- Tabs opened before the deploy still ask for the old files. Keep the last version's files, or reload on that error.

## Report

Say the version, the test counts, what was checked live, and anything that was skipped.
