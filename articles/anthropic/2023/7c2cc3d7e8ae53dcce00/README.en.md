# Challenges in evaluating AI systems

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-10-04

Drawing on Anthropic's practice, the article reviews difficulties with multiple-choice benchmarks, third-party frameworks, human evaluation, expert red-teaming, model-generated tests, and independent audits. Cases show that prompt formatting, data contamination, implementation errors, and refusal behavior can distort scores, and audits must balance independence with developer technical support; the authors recommend stronger reproducible evaluation, engineering implementation, and ongoing robustness research, plus better information sharing and legal protections for testing sensitive risks.

## Practical use

Useful for reviewing evaluation plans: verify prompt protocols and implementation versions, add controls like actual responses, and judge whether scores reflect target capabilities or risks based on task outputs.

## Evidence and limitations

The article mainly summarizes one organization's practical experience, not a systematic comparison of all evaluation frameworks. Descriptions of difficulties with BIG-bench and HELM reflect the models and infrastructure of that time, and the policy recommendations lack validated implementation outcomes.

[Source](https://www.anthropic.com/research/evaluating-ai-systems)
