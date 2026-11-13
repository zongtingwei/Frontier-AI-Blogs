# A3: An Automated Alignment Agent for Safety Finetuning

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-11

The article introduces A3, an open-source framework that, starting from one example of undesired behavior, adaptively generates risk hypotheses plus harmful and benign queries, then uses LoRA finetuning, data reweighting, and hyperparameter search to reduce safety failures and false refusals. Experiments mainly on Qwen-2.5-7B Instruct targeted sycophancy, political bias, and nested jailbreaks, reporting better results than fixed-mix baselines on targeted evaluations and improvements on some external benchmarks. Supplementary Llama experiments revealed more severe catastrophic-forgetting constraints.

## Practical use

Provides an open-source pipeline for turning safety audit findings into finetuning data and iterative fixes, emphasizing jointly measuring safety failures, false refusals of benign requests, and general capability.

## Evidence and limitations

Results come mainly from limited models and three target risk categories and cannot be extrapolated to comprehensive safety; scoring relies on Claude Sonnet 4, generated out-of-distribution tests are constrained by hypothesis design, and the small-model-beats-large conclusion applies only to the specified evaluations.

[Source](https://alignment.anthropic.com/2026/automated-alignment-agent)
