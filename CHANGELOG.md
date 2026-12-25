# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2026-12-25

### Added

- `app-kickoff`: from an idea to a checked name, a roadmap and a generated project.

## [1.1.0] - 2026-12-25

### Added

- A second plugin, `web`: `web-app-speed`, `product-branding`, `changelog`, `design-review`, `release`, `newcomer`,
  `site-check` and `web-security`.
- `check.py`, which fails when a skill is not listed by exactly one plugin.

### Changed

- `ssr-hydration-debugging` moved from `upstream-skills` to `web`.

### Fixed

- Installing a plugin gave no skills. `marketplace.json` now lists them.

## [1.0.0] - 2026-08-11

### Added

- `upstream-triage` - decide whether a bug is upstream, reproduce it cold, write the fix.
- `upstream-pr` - conventions, commit signing, PR body, and review feedback.
- `ssr-hydration-debugging` - `useId` divergence between server and client render.
- `transcript-archaeology` - find bugs and decisions in past Claude Code sessions.
- Plugin manifests, so the repo installs as a Claude Code plugin.

### Changed

- Split `upstream-contribution` into `upstream-triage` and `upstream-pr`. The
  combined skill was 1575 words covering two distinct jobs.

[1.1.0]: https://github.com/TerrorSquad/skills/releases/tag/v1.1.0
[1.0.0]: https://github.com/TerrorSquad/skills/releases/tag/v1.0.0
