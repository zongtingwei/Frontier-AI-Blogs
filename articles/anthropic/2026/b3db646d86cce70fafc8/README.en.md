# Turn artifacts into Mac and Windows apps

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

Claude introduced the "Install as app" beta, letting users install artifacts as Mac and Windows desktop apps with their own icons and windows, notification support, menu bar/system tray items, and automatic updates after artifact edits. Permissions come in three tiers: default (equivalent to browser capabilities), app permissions, and full computer access; app permission requests require user approval, and Team and Enterprise admins can control the toggle. Anthropic demonstrated example apps including the Linnet image editor, Sift file organizer, and Tern terminal.

## Practical use

Shows how to install frequently used artifacts as desktop apps: after updating Claude for Mac/Windows, choose "Install as app" from the Share menu, with no packaging, signing, or API key required; useful for checking plan availability and permission configuration.

## Evidence and limitations

The feature was in beta: unavailable to HIPAA-ready organizations and hybrid deployments, disabled by default on Enterprise until an owner enables it, and apps require an internet connection and Claude sign-in to open. Claude Docs, Slides, and Sheets cannot be installed; app requests to Claude count against plan usage limits; Anthropic does not review apps, and full computer access is limited to self-built or in-organization apps.

[Source](https://claude.com/resources/articles/install-as-app)
