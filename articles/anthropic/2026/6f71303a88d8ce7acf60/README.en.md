# Plugins API becomes generally available for enterprise plugin management

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-14

The blog announced general availability of the Plugins API for eligible Claude Enterprise organizations, allowing their own tools to list plugins, publish plugins and versions, select member versions and access, download version files for review, and inspect a Git marketplace before connecting it. A release pipeline could upload a new version and switch members back to their previous version if something broke.

## Practical use

It allowed organizations to incorporate plugin publishing, version pinning, access control, review, and rollback into existing management tools and release workflows.

## Evidence and limitations

Availability was restricted to eligible Claude Enterprise organizations. A primary owner had to create an Enterprise Admin API key under Organization settings > API, with read:plugins for viewing and write:plugins for publishing, setting versions, or changing access.

[Source](https://claude.com/changelog/plugins-api-is-generally-available)
