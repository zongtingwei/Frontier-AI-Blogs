# Piloting Claude in Chrome

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-25

The article describes a pilot of a Chrome extension, initially limited to 1,000 Max users, in which Claude browses, clicks, and fills out forms on the user's behalf, with emphasis on testing prompt injection protections. Anthropic reports that after adding permissions, action confirmations, and other safeguards, the attack success rate in autonomous mode dropped from 23.6% to 11.2% across 123 test cases, and from 35.7% to 0% on a set of four browser-specific attack challenges. Later page updates additionally record expanded access, scheduled tasks, multi-tab workflows, and Claude Code integration.

## Practical use

Offers concrete security design references for browser agents, including site-level authorization, confirmation of high-risk actions, and testing against malicious instructions hidden in DOM fields, URLs, and tab titles.

## Evidence and limitations

The figures come from controlled red-team testing, and the 0% result on the challenge set does not mean prompt injection risk is eliminated; the original pilot targeted trusted users in non-sensitive environments. The page mixes initial launch content with later updates, so features and availability should be understood per stage.

[Source](https://claude.com/resources/articles/claude-for-chrome)
