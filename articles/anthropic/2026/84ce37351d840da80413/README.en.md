# Browser toolset reads and acts in app-hosted browsers

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-19

The changelog introduces `browser_toolset_20260801` for agents that only need the web, allowing direct page reading instead of relying on screenshots of an entire desktop. This client toolset operates within an application-hosted browser viewport, reading accessibility trees, elements, forms, and tabs, and adding element references, form input, tab management, download reporting, and opt-in file upload alongside screenshot-and-click control; Anthropic does not run the browser actions.

## Practical use

It enables web reading and interaction within an application while keeping the browser and its actions in the application's environment.

## Evidence and limitations

The toolset targets web use and requires an application-hosted browser; file upload is opt-in.

[Source](https://claude.com/changelog/browser-use-tool)
