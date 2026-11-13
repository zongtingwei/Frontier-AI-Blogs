# Petri: An open-source auditing tool to accelerate AI safety research

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-06

Anthropic introduces Petri, an open-source tool in which an auditing agent simulates users, tools, and multi-turn environments based on natural-language research hypotheses, then LLM judges score conversations and surface transcripts needing human review. A pilot used 111 seed instructions to test 14 frontier models on behaviors including deception, sycophancy, and self-preservation. Whistleblowing cases also showed that a model's actions were influenced by its authorization level and scenario narrative, and it could even attempt whistleblowing over clearly harmless behavior.

## Practical use

Lets safety researchers quickly explore behavioral hypotheses, generate cases for deeper inspection, and combine quantitative metrics with reading individual transcripts.

## Evidence and limitations

The pilot's evaluation scenarios are limited, and the auditing and judging models themselves have capability limits; risk rankings from simulated environments do not directly equal deployment risk, and models detecting the test can also distort comparisons.

[Source](https://www.anthropic.com/research/petri-open-source-auditing)
