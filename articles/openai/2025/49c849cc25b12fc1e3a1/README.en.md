# Developer notes on the Realtime API

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-12

The article outlines key integration points for the Realtime API GA version at the time, including migrating interfaces, adjusting prompts, and controlling behavior after the GA removed the temperature parameter. It covers idle timeouts, 60-minute maximum sessions, context truncation and caching tradeoffs, and introduces async function calling, hosted prompts, tracing, and sideband connections for managing long voice sessions and server-side tool logic.

## Practical use

Useful as a historical migration and architecture reference, especially for understanding how truncation affects caching costs and how sideband connections keep business logic on the application server.

## Evidence and limitations

Features, limits, and regional support correspond to the API version at the time of writing. Truncation does not automatically summarize removed messages; low temperature does not guarantee deterministic audio output, and the article inconsistently names the interface for async call placeholder responses.

[Source](https://developers.openai.com/blog/realtime-api)
