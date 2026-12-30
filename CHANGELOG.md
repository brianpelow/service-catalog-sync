# Changelog

## [Unreleased]

## 2026-12-30

### Fixed
- JavaScript projects were recorded as TypeScript.
- Any README that mentioned the word "deprecated" or "alpha" changed the lifecycle. It now has to say so about this project.
- The project slug was a guess built from one account name and the folder name. It comes from the git remote.

### Added
- First architecture decision record: infer only what the repository shows.
- Security policy.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.
- The dependency lock file is committed, checked in CI and refreshed.

## [0.1.0] - 2026-04-12

### Added
- Repo scanner — infers language, framework, and tech stack
- Ownership resolver — reads CODEOWNERS and git history
- Backstage entity generator — produces catalog-info.yaml
- GitHub API sync — pushes catalog entries via API
- CLI with scan, generate, and sync commands
- Nightly catalog refresh workflow