# Structured outputs on the Claude Developer Platform

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-14

The article introduces Claude structured outputs, which constrain response formats via a predefined JSON Schema or tool specification, aiming to reduce data-parsing errors, tool-call failures, and retries for data extraction, multi-agent communication, and complex search. The initial beta supported Sonnet 4.5 and Opus 4.1; a later update in the article states that by February 2026 GA support covered Sonnet 4.5, Opus 4.5, and Haiku 4.5 on the Claude Developer Platform and Amazon Bedrock, with expanded complex-schema support.

## Practical use

Useful for understanding the two integration approaches—JSON output and tool parameter constraints—and for reducing format validation and retry overhead in applications that depend on stable data formats.

## Evidence and limitations

Conformance to a schema does not mean the content is factually correct or that tool execution succeeds; claims about unchanged performance and workflow reliability come from the vendor and customers, with no quantitative tests in the article. Supported model scope should be read per the updates at different times.

[Source](https://claude.com/resources/articles/structured-outputs-on-the-claude-developer-platform)
