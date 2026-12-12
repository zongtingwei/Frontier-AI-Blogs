# Built-in Browser for Claude Desktop on Third-Party (3P)

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-17

The changelog introduces a built-in browser, off by default, for Claude Desktop on third-party (3P), letting users direct Claude to read pages, click, type, and fill in forms. Once enabled, a Browser pane lets users sign in and approve sites, after which Claude can work on pages as they appear to those users, including pages behind sign-in; admins can choose which sites Claude may open.

## Practical use

It gives enterprise admins a way to configure browser-based work and restrict the sites Claude can access.

## Evidence and limitations

It applied only to the third-party edition, with model inference routed through an organization-configured provider. Enabling it required setting builtinBrowserEnabled to true in managed configuration and restarting the app, or using the Enterprise Admin Console; the post does not establish support in other editions.

[Source](https://claude.com/changelog/desktop-3p-built-in-browser)
