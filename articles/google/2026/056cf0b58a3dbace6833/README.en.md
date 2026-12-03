# Introducing Tool Retrieval in the Gemini API

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-19

The Gemini API introduces Tool Retrieval in preview within the Interactions API. Setting defer_loading: true on tools and adding a tool_search tool keeps parameter schemas out of context; the model calls tools by name and description as needed, and the API loads the full schema and completes the function call within the same request, with search, loading, and invocation all recorded in interaction.steps. The feature supports server-side search (no self-built index), client-managed retrieval, on-demand loading for remote MCP servers, and is compatible with prefix caching.

## Practical use

Helps agents connected to many tools (tens to hundreds) reduce input tokens, lower latency, and improve tool selection accuracy. Google states there is no separate charge; schemas are billed as standard input tokens, and loaded schemas are billed the same as pre-declared tools, though developers should evaluate based on their own traffic.

## Evidence and limitations

The feature is in preview, applies only to the Interactions API, and requires Gemini 3.6 and later models (including all Gemini 4 models per official reports). Savings depend on the ratio of unloaded to loaded schemas, and the blog recommends users measure this themselves; the example code reflects the documentation at the time of writing.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval)
