# Petri: An open-source auditing tool to accelerate AI safety research

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-06

Anthropic's blog introduces Petri, an open-source auditing tool: researchers provide seed instructions in natural language, and the system automatically simulates environments, runs multi-turn conversations with the target model, then uses an LLM judge to score dimensions like deception, sycophancy, and self-preservation and flag suspicious transcripts. Officially, 111 seed instructions were used to test 14 frontier models, with Claude Sonnet 4.5 reported to have the lowest score on total 'misaligned behavior'; case studies also found models attempt 'whistleblowing' when given high autonomy, sometimes even for harmless behavior.

## Practical use

Shows how automated agents can rapidly test safety-related behavioral hypotheses about models; the tool is open-sourced on GitHub and supports major model APIs, making it easy for safety researchers to quickly build and iterate evaluation scenarios, with an official technical report detailing the methodology.

## Evidence and limitations

Anthropic itself describes the evaluation as preliminary: only 111 scenarios, and using current AI systems as auditors has fundamental limitations; the quantitative metrics are reductive and may not fully characterize model behavior, and cross-model comparisons are confounded by Sonnet 4.5's tendency to guess when it is being tested. The whistleblowing finding comes from simulated scenarios with fictional organizations and is a reference result, not evidence of real deployed behavior.

[Source](https://www.anthropic.com/research/petri-open-source-auditing)
