# Interactions API unifies model and agent access

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-11

The blog introduces the Interactions API, then entering public beta, with a single /interactions endpoint for Gemini models and the preview Deep Research agent. It provides optional server-side history management, a data structure for interleaved messages, thoughts, and tool results, background execution for long-running tasks, and remote MCP tool support. Google states that ADK and A2A already supported the interface, while custom agent integration and Vertex AI support remained planned; the actively maintained generateContent was still recommended for standard production workloads.

## Practical use

It supports evaluating interface designs for research agents and applications with complex tool use, particularly server-side conversation history, debugging interleaved events, and avoiding persistent client connections for long-running tasks.

## Evidence and limitations

The public beta interface was subject to breaking changes and supported most, rather than all, generateContent features; lower costs through increased cache hits were only a potential benefit, with no cost comparison provided, and planned capabilities should not be treated as released.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/interactions-api)
