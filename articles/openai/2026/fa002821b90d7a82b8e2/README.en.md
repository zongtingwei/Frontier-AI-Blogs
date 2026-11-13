# Parloa builds service agents customers want to talk to

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-07

The article describes how Parloa uses OpenAI models in its enterprise voice customer-service platform AMP, letting business experts define personas, tools, and boundaries in natural language, then iteratively validate via simulated calls, rule checks, and model-based scoring. The runtime combines retrieval, backend tool calls, modular subagents, and deterministic steps, with latency and quality evaluated separately across the voice pipeline. A customer case self-reports an 80% reduction in requests for human agents at a global travel company, but the full evaluation design is not disclosed.

## Practical use

Gives voice-agent teams a reference for the pipeline from pre-launch simulation to post-launch evaluation, and for combining flexible dialogue with deterministic control of critical steps.

## Evidence and limitations

The benefit is company-reported in a customer case without sample size, baseline, or observation period, and fewer human handoffs does not directly equal higher satisfaction; speech-to-speech models were still being evaluated for production suitability at the time.

[Source](https://openai.com/index/parloa)
