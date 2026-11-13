# More visibility and control over Claude Enterprise for security teams

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-05

The article describes security and administration updates to Claude Enterprise at the time, including a configurable security center, prompt and tool-call inspection hooks, cross-organization management, plus session sign-out, IP allowlisting, and desktop account restrictions. The security center shows configurations against official recommendations and supports review reports, and local Cowork and unified Claude virtual machines can run supported EDR sensors that report activity to an enterprise security console, with many features in beta.

## Practical use

It helps security teams map which parts of configuration auditing, identity management, data inspection, and endpoint monitoring each control covers, clarifying what enterprise deployment requires.

## Evidence and limitations

The security center is guidance based on Anthropic's recommendations, not a compliance certification; the EDR integration detects but does not block, and it does not cover cloud Cowork sessions. Sign-out does not terminate API keys, already-running cloud sessions, or scheduled tasks.

[Source](https://claude.com/resources/articles/claude-enterprise-security-updates)
