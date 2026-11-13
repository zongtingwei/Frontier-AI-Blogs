# Netomi's lessons for scaling agentic systems into the enterprise

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-08

The article describes how Netomi uses GPT-4.1 for low-latency tool calling and GPT-5.2 for complex planning, coordinating cross-system workflows in aviation, payments, and customer service through a governed execution layer. The architecture combines concurrent execution, tool parameter validation, policy checks, sensitive-data masking, and deterministic fallbacks. A company-reported enterprise case says that during high-traffic campaigns, with peaks above 40,000 concurrent customer requests per second, the system kept responses under three seconds and achieved 98% intent classification accuracy.

## Practical use

Provides a concrete reference for enterprise agent architecture: assign models by task, and build concurrency, observability, and fallbacks for uncertain situations into runtime design.

## Evidence and limitations

The performance figures are company self-reported, with no test methodology, latency distributions, or independent verification disclosed. Intent classification accuracy is not equivalent to end-to-end workflow completion and does not prove all business operations are safe and compliant.

[Source](https://openai.com/index/netomi)
