# Evaluating Gemini API Docs MCP and Developer Skills for coding agents

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-01

The blog introduced two complementary tools to address outdated Gemini API code caused by coding agents' training-data cutoffs: Docs MCP connected agents to the documentation, SDKs and model information current at the time, while Developer Skills supplied best practices, resource links and SDK usage patterns. Google reported that combining them achieved a 96.3% pass rate on its evaluation set and consumed 63% fewer tokens per correct answer than vanilla prompting.

## Practical use

The approach provides a reference for maintaining Gemini API integrations: supply coding agents with both updated technical information and explicit implementation guidance, then assess task pass rates and token consumption per correct answer.

## Evidence and limitations

The results came from Google's own evaluation set. The source did not specify sample size, task composition, model configuration or statistical uncertainty, so equivalent gains cannot be inferred for all codebases.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-docsmcp-agent-skills)
