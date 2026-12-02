# Introducing Tool Retrieval in the Gemini API

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-19

The Gemini API introduces Tool Retrieval in preview within the Interactions API. Developers add a `tool_search` tool and set `defer_loading: true` on tools, so the model sees only deferred tools' names and descriptions while parameter schemas are loaded server-side on demand within the same request, reducing input tokens and latency and improving tool selection accuracy. The feature supports server-side search (no self-built index needed) and client-managed retrieval, works with prefix caching and remote MCP servers, applies to Gemini 3.6 and later models (including all Gemini 4 models), and has no separate charge.

## Practical use

Useful for agents connected to many tools (tens to hundreds) to cut token costs and latency. The post includes Python code examples and the interaction.steps debugging structure, showing how to keep frequently used tools loaded while deferring long-tail ones for server-side or client-side on-demand loading.

## Evidence and limitations

The feature was in preview and limited to the Interactions API. Once loaded, deferred schemas count as input tokens in subsequent turns, so savings depend on actual tool library size and usage patterns; the blog recommends testing with your own traffic.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval)
