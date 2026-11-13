# Inoculation Prompting: Instructing LLMs to misbehave at train-time improves test-time alignment

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-16

The research introduces Inoculation Prompting: modifying prompts during supervised finetuning to explicitly request the undesired behavior in examples, then using unmodified prompts at test time. Across four data settings containing both target capabilities and undesired behavior, the authors found the method reduces learning of the undesired behavior without significantly weakening target capability learning, outperforming a comparison method that only modifies test prompts; results support the explanation that it reduces internalization of undesired behavior by changing the training context.

## Practical use

Provides an experimental reference for finetuning with flawed demonstration data; whether the strength with which prompts elicit undesired behavior in the initial model can help screen inoculation prompts is worth studying.

## Evidence and limitations

The experiments cover supervised finetuning only and require knowing the target undesired behavior in advance; some settings increased compliance with harmful prompts, more training epochs can weaken the effect, and the relevance of prompt screening was noisy.

[Source](https://alignment.anthropic.com/2025/inoculation-prompting)
