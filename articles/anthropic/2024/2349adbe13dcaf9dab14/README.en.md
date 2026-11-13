# Testing and Mitigating Elections-Related Risks

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-06

Anthropic combined external experts' policy gap testing with large-scale automated evaluations to check election information accuracy, political fairness, and refusal of harmful requests. To address issues like outdated voting information, the team adjusted system prompts, fine-tuned reward models, and used policy- and query-guided interfaces, then re-ran evaluations; the company reports improved knowledge-cutoff disclosures and recommendations of authoritative sources, and released some evaluation sets.

## Practical use

Offers a workflow for time-sensitive domains—experts find issues, scaled testing follows, interventions are applied, and behavior is re-tested—useful for evaluation set construction and layered safeguards.

## Evidence and limitations

Automatically generated questions contain noise; in EU election question sampling, 89% were judged relevant extensions. Improved behavioral metrics do not mean factual accuracy improved by the same degree, and cross-model comparisons cannot fully isolate the effect of individual interventions.

[Source](https://www.anthropic.com/news/testing-and-mitigating-elections-related-risks)
