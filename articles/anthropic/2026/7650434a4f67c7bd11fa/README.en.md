# Manage agents as code with ant apply

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-03

Version 1.30.0 of the `ant` CLI introduced `ant apply`, allowing agents, environments, skills, memory stores, and deployments to be described in repository files. Users run the command and approve the printed plan, bringing agent changes into the same review process as code. Committing the generated `claude-lock.json` lockfile makes later local or CI runs update the same resources instead of creating new ones.

## Practical use

It supports version-controlled agent configuration, code review, and CI workflows while reducing duplicate resource creation across execution environments.

## Evidence and limitations

The announcement provides no file syntax, complete configuration examples, migration steps, or error-recovery guidance.

[Source](https://claude.com/changelog/ant-apply)
