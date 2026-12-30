# Security policy

## Reporting a vulnerability

Open a [private security advisory](https://github.com/brianpelow/service-catalog-sync/security/advisories/new) rather than a public issue. Expect a first response within seven days.

## Scope

Reads repositories on the local disk and registers entities in Backstage with `BACKSTAGE_TOKEN`. That token can change your catalog; limit it to catalog writes.

## Supported versions

Fixes go to the `main` branch. There are no maintained release branches.
