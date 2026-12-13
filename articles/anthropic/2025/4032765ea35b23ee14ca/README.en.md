# A small number of samples can poison LLMs of any size

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-09

Anthropic's alignment science team, with UK AISI and The Alan Turing Institute, trained 72 models from 600M to 13B parameters to test a denial-of-service backdoor triggered by the keyword <SUDO>. Regardless of model scale or training data size, injecting about 250 malicious documents (roughly 420,000 tokens) was enough to implant the backdoor; attack success depended on the absolute number of poisoned documents, not their proportion, and 100 documents were not consistently sufficient.

## Practical use

Useful for understanding the feasible scale of pretraining-data poisoning in LLMs and the experimental design involved, including measuring backdoor effectiveness via perplexity gaps and controlling poisoned-document counts against training data size—relevant to safety defenses and data screening research.

## Evidence and limitations

The findings come from a specific setup: a denial-of-service backdoor triggering low-risk behavior, with models capped at 13B parameters. It remains unclear whether the pattern extends to larger models, code backdoors, or bypassing safety guardrails—behaviors prior research found harder to achieve.

[Source](https://www.anthropic.com/research/small-samples-poison)
