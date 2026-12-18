# Improving language model behavior by training on a curated dataset

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-06-10

OpenAI research showing that fine-tuning GPT-3 (125M to 175B parameters) on roughly 80 question-answer format samples expressing targeted values (40–340 words each, about 120KB total) makes model behavior better align with those values. Evaluation used human ratings, Perspective API toxicity scores, and co-occurrence metrics for gender, race, and religion; the value-conditioned models matched target behavior better, with larger models benefiting more, without harming downstream task performance. The value categories were drawn from sources including US and international human rights law, covering eight areas such as violence, health, discrimination, politics, sexual content, and terrorism.

## Practical use

Demonstrates a small-sample fine-tuning approach for adjusting model behavior, useful for researchers studying behavior customization, small-data fine-tuning, and evaluation design; the category taxonomy and evaluation methods can serve directly as a template for behavioral benchmarks.

## Evidence and limitations

The work was early-stage: experiments used only question-answer format text, and robustness to real prompt distributions, non-English languages, and other generation modalities was untested; toxicity scoring itself carries demographic biases. The authors note open questions around value design and accountability remain unresolved, and these are research findings, not current product capabilities.

[Source](https://openai.com/index/improving-language-model-behavior)
