# ADR 0001: Infer only what the repository shows

**Status:** Accepted
**Date:** 2026-12-30

## Context

A catalog is trusted because it is assumed to be checked. A guessed owner is worse than a missing one.

## Decision

1. Language and framework come from files in the repository, and an unrecognized language is written as unknown.
2. The owner comes from CODEOWNERS and the project slug from the git remote. Without a remote the slug is left out.
3. Lifecycle is `production` unless the README says this project is deprecated, archived, experimental or alpha.

## Consequences

The default lifecycle is an assumption. Check it when an entry is first created.
