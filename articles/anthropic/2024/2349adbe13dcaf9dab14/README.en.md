# Testing and mitigating elections-related risks

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-06

Anthropic describes its process for testing models' election-related risks ahead of 2024 elections in multiple countries. External experts first ran deep qualitative Policy Vulnerability Testing (PVT), then coverage was expanded with automated large-scale evaluations; mitigations included system prompt updates, fine-tuning, usage policy revisions, platform auditing, and query redirection, with effectiveness retested using the same protocol. Two case studies: adding a knowledge cutoff date to system prompts yielded a 47.2% improvement on one priority mitigation metric, and fine-tuning increased the model's citation of authoritative sources by 10.4% in appropriate scenarios.

## Practical use

Offers a reusable iterate framework for AI safety teams: expert testing, automated evaluation, mitigation, retesting—plus how to expand test question sets with few-shot prompting and sample human validation of automated eval quality (64 of 700+ EU election questions sampled, 89% relevant). The election questions evaluation dataset is released on Hugging Face for similar testing.

## Evidence and limitations

Improvement percentages come from Anthropic's own automated evaluations and self-reported data; the question set includes model-generated questions (about 11% of the sample was irrelevant) and some results are noisy. Testing focused on EU election administration and does not represent all regions or risk scenarios; the blog describes measures as of that time and does not claim risks were fully eliminated.

[Source](https://www.anthropic.com/news/testing-and-mitigating-elections-related-risks)
