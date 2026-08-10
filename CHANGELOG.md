# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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

[1.0.0]: https://github.com/TerrorSquad/skills/releases/tag/v1.0.0
