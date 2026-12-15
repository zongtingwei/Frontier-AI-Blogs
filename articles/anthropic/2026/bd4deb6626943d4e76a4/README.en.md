# Expanded Microsoft 365 Connectivity in Claude Desktop Third-Party Inference

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-10

The post announced support in Claude Desktop on third-party (3P) for SharePoint lists and HTML pages, OneNote, and sharing links through the built-in Microsoft 365 connector, plus coworker contact lookup in people search. This desktop deployment routed model inference through a provider configured by the organization. Admins controlled availability through the connector's scope setting, and confirmation was requested by default before a SharePoint list or page was changed or published. Enabling OneNote also required version 19.9903.0 on every organizational computer before admins added its new permissions.

## Practical use

Provides third-party inference deployments with a feature list, scope-based permission controls, change-confirmation behavior, and the client-version prerequisite for OneNote.

## Evidence and limitations

The scope was limited to Claude Desktop on third-party inference, with admin-controlled access. OneNote had an organization-wide client-version requirement, and no independent integration testing was reported.

[Source](https://claude.com/changelog/desktop-sharepoint-onenote)
