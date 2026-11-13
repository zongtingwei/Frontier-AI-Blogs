# Introspection Adapters: Training LLMs to Report Their Learned Behaviors

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-28

The research proposes introspection adapters: starting from models fine-tuned from a shared base with known behaviors, it jointly trains a LoRA adapter that reports those behaviors in natural language, refined with DPO to improve reporting accuracy. On AuditBench, an investigation agent equipped with the tool achieved 59% average success versus 53% for the next-best method; the approach also identified hidden behaviors in at least one of nine encrypted attack variants in seven cases, but did not reveal the core hidden goal of a reward-sycophancy model.

## Practical use

Offers a researchable auxiliary tool for model auditing, especially for surfacing fine-tuned behaviors that plain questioning misses; the experiments on model scale, training diversity, and DPO also serve as design references.

## Evidence and limitations

Results come from specific models and artificially implanted behaviors, and cannot be equated with comprehensive reliable self-explanation. The method has high false positives and high training cost, failed to reliably identify sandbagging trigger conditions, and its behavior description rates reflect true positives only, not actual audit performance.

[Source](https://alignment.anthropic.com/2026/introspection-adapters)
