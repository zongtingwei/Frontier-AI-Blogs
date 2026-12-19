# Introducing GPT-5.4

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-05

OpenAI released GPT-5.4, available in ChatGPT (GPT-5.4 Thinking), the API, and Codex, combining the coding ability of GPT-5.3-Codex with reasoning and professional work capabilities, plus native computer use for a general model for the first time; Codex experimentally supports up to 1M token context. The model scores 83.0% win-or-tie rate on GDPval (vs. 70.9% for GPT-5.2), 75.0% on OSWorld-Verified, and 87.3% average on an internal investment banking modeling task; factual error rate per statement drops 33% versus GPT-5.2, and a tool search configuration cuts token usage by 47% across 250 MCP Atlas tasks. API pricing is $2.50/M input tokens and $15/M output tokens, with the Pro tier at $30/$180.

## Practical use

Readers can learn how to use new features like mid-conversation steering, tool search, and original-resolution image input detail levels, when each applies, and how to weigh pricing, context windows, and benchmark scores when choosing between API, Codex, or ChatGPT model versions; developers can also review the CoT controllability assessment to understand safety features.

## Evidence and limitations

Benchmarks were run in research settings (reasoning effort set to xhigh unless noted) and may differ slightly from production; GPT-5.2 used a lower reasoning effort in the GDPval comparison, BrowseComp scores are not fully comparable due to differing test dates and blocklists, and GPT-5.3-Codex's OSWorld score relies on a new API parameter that preserves original image resolution. Latency figures are offline simulated estimates influenced by many factors, and token efficiency comparisons are based on specific dataset samples.

[Source](https://openai.com/index/introducing-gpt-5-4)
