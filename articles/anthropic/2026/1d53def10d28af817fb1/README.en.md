# Compliance API coverage extends to Claude Cowork and Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-11

The article describes new session endpoints in the Compliance API that consolidate Cowork and Claude Code prompts, replies, tool activity, and metadata such as identity and timestamps into server-hosted records for enterprise audit and e-discovery. At publication the feature was in public beta, with an August 26 update noting full availability for Cowork desktop, web, and mobile and Claude Code CLI and desktop, while the Microsoft 365 plugin and Claude Science remained in testing. The new endpoints reuse existing access keys and can run alongside OpenTelemetry.

## Practical use

It helps enterprise compliance teams determine which session content, identity information, and product endpoints can be centrally exported, reducing the need to build separate logging systems for each interface.

## Evidence and limitations

The main text's beta scope explicitly excluded Claude Code on the web, Code used via Claude Platform, and Bedrock, Vertex AI, and Foundry sessions. The update banner does not explicitly modify these exclusions, so coverage across all channels cannot be inferred.

[Source](https://claude.com/resources/articles/compliance-api-cowork-and-claude-code)
