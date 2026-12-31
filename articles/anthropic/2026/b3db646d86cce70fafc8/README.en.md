# Turn artifacts into Mac and Windows apps

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

Claude has introduced a beta "Install as app" feature that lets users install frequently used artifacts as Mac or Windows desktop apps with their own icon and window, shareable with others. Apps can send notifications, live in the menu bar or system tray, and update automatically when the underlying artifact is edited. Permissions come in three tiers: default browser-only capabilities, controlled app permissions, and full computer access, with full access limited to apps created by oneself or members of the same organization and requiring re-authorization after each update.

## Practical use

Shows how to turn common artifacts (such as a calendar meeting-prep page or order shipment tracker) into standalone desktop tools: after updating the Claude desktop client, open the artifact and choose "Install as app" from the Share menu, with no packaging, signing, or API keys needed. Anthropic employees' example apps (the Wryneck image editor, the Phosphor file manager, etc.) are available as references.

## Evidence and limitations

The feature rolls out in beta by plan: Team has it on by default with full access off, Enterprise requires owner enablement, and HIPAA-compliant and hybrid deployments are excluded. App requests to Claude count against plan usage limits, opening an app requires being online and logged into Claude, Docs/Slides/Sheets artifacts cannot be installed, and Anthropic does not review apps before installation.

[Source](https://claude.com/resources/articles/install-as-app)
