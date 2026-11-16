---
article_id: d746063268ee6d492b79
source_content_hash: ebb29efa2652b6d080828095a214147d876cb3fc5c48d3b6258f621eab37b760
source_summary_hash: 8776179bc0a8cf837511cdc478e0af1e13bcc1c71eab5bb30ae7255c17e7fed6
generated_at: '2026-11-16T11:21:05+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: With this GA release, the API now has a stable schema and
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:05+00:00'
  input_hash: 94e56fd84bf753ff1669625f2314697434e1cf4bf503846a76722ef7dfe69880
---

# Interactions API Becomes the Primary Interface for Gemini Models and Agents

The blog announces general availability of Interactions API with a stable schema, making it Google's primary interface for Gemini models and agents at the time, following its public beta in December 2025. Unified calls support model inference, Managed Agents, and long-running background tasks, alongside updates to tool mixing, Deep Research, media generation, and typed steps. Google states that Flex reduces costs by 50%, while the paid tier retains past interactions for 55 days. Documentation defaults to the new API, with legacy snippet switching and a migration guide.

## Practical use

New projects can use the Python or JavaScript SDKs, or LiteLLM, Eigent, and Agno integrations, to handle inference, agents, and long tasks with a compact interface and field-level migration guidance.

## Evidence and limitations

Gemini Omni was listed as coming soon, not delivered. generateContent remained fully supported and would continue receiving mainline models, but frontier capabilities for long-running models and agents were expected to increasingly be exclusive to Interactions API. The cost reduction is an official claim.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/interactions-api-general-availability)
