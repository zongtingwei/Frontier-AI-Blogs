# Introducing gpt-oss-safeguard

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-29

The article introduces gpt-oss-safeguard-120b and 20b, released at the time as research previews under Apache 2.0, which can read developer-provided policies at inference time to classify messages, responses, or full conversations with stated reasons. In official evaluations, both models outperformed gpt-5-thinking on simultaneous multi-policy judgment tasks but slightly underperformed it and the internal Safety Reasoner on ToxicChat, reflecting a trade-off between policy flexibility and compute cost.

## Practical use

Useful as a reference for the policy-plus-content classification design, especially for moderation workflows with frequently changing rules, scarce labeled examples, or a need for explained verdicts.

## Evidence and limitations

This was a research preview at the time; specialized classifiers trained on high-quality large-scale labeled data may be more accurate, and inference latency and compute cost limit full-scale use. Some evaluation differences were not statistically significant.

[Source](https://openai.com/index/introducing-gpt-oss-safeguard)
