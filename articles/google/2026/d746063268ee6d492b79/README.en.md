# Interactions API Becomes the Primary Interface for Gemini Models and Agents

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-22

The blog announces general availability of Interactions API with a stable schema, making it Google's primary interface for Gemini models and agents at the time, following its public beta in December 2025. Unified calls support model inference, Managed Agents, and long-running background tasks, alongside updates to tool mixing, Deep Research, media generation, and typed steps. Google states that Flex reduces costs by 50%, while the paid tier retains past interactions for 55 days. Documentation defaults to the new API, with legacy snippet switching and a migration guide.

## Practical use

New projects can use the Python or JavaScript SDKs, or LiteLLM, Eigent, and Agno integrations, to handle inference, agents, and long tasks with a compact interface and field-level migration guidance.

## Evidence and limitations

Gemini Omni was listed as coming soon, not delivered. generateContent remained fully supported and would continue receiving mainline models, but frontier capabilities for long-running models and agents were expected to increasingly be exclusive to Interactions API. The cost reduction is an official claim.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/interactions-api-general-availability)
