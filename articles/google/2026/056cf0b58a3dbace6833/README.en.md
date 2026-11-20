# Introducing Tool Retrieval in the Gemini API

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-19

The Gemini API introduces Tool Retrieval in preview within the Interactions API. Developers add a `tool_search` tool and set `defer_loading: true` on tools they don't want exposed immediately, so the model sees only names and descriptions while parameter schemas stay out of context; when needed, the model requests a tool by name and the API loads the full schema and completes the function call within the same request, with steps recorded in `interaction.steps`. The search runs server-side with no index to build, is compatible with prefix caching and remote MCP servers, and supports client-side retrieval declared via `execution: "client"`. There is no separate charge; enabling the feature adds a small fixed block of input tokens, and loaded schemas are billed as regular input tokens.

## Practical use

Helps agent developers maintaining large tool libraries (tens to hundreds of tools) reduce input token overhead, lower latency, and improve tool selection accuracy; sample code shows both server-side and client-side retrieval implementations.

## Evidence and limitations

The feature was in preview and only supported the Interactions API on Gemini 3.6 and later models (including the Gemini 4 series). Token savings depend on the actual proportion of schemas loaded, and Google recommends benchmarking with your own traffic.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval)
