# Gemini API updates: tool combinations, context circulation and Maps support for Gemini 3

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-17

The blog introduced combining built-in tools such as Google Search and Google Maps with custom functions in a single request, while retaining tool calls and responses so subsequent calls and conversation turns could reuse their context. Each call received a unique ID for matching asynchronous or parallel responses, and Google Maps grounding expanded to the Gemini 3 family to supply place, business and commute information. These features also supported the generateContent API at the time, while Google recommended the Interactions API for its server-side state management and unified reasoning traces.

## Practical use

The search-and-inventory example provides a reference for connecting public information retrieval to internal business functions, while call IDs help diagnose response matching during parallel tool execution.

## Evidence and limitations

Claims about reduced latency, simpler orchestration and more accurate location-aware responses were not accompanied by quantitative evaluations. The code illustrates functionality and does not establish reliability in complex business workflows.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tooling-updates)
