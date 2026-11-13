# Do reasoning models use their scratchpad like we do? Evidence from distilling paraphrases

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The study took 10,000 correct math reasoning scratchpads from an early Claude 3.7 Sonnet checkpoint, paraphrased them with Claude 3.5 Sonnet, and fine-tuned the same base model on either the originals or the paraphrases. Both groups achieved similar single-response accuracy on MATH, providing evidence that this checkpoint's math ability does not significantly depend on hidden encodings in scratchpad wording or format. Chunked paraphrasing and random word deletion can reduce performance, while empty scratchpads and padded-token-count baselines performed worse.

## Practical use

Offers an experimental reference for studying the role of reasoning scratchpads: paraphrasing during training reduces distribution shift caused by direct intervention, supplemented by comparisons using empty scratchpads, padded text, and base models of different sizes.

## Evidence and limitations

Conclusions are limited to the tested early checkpoint and math tasks, and do not prove all chains of thought are faithful or that no hidden reasoning exists; paraphrasing may not remove all encodings, and the chunked-experiment filtering rules and some scoring methods were not fully consistent.

[Source](https://alignment.anthropic.com/2025/distill-paraphrases)
