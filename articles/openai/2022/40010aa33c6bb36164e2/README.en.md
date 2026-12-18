# Lessons learned on language model safety and misuse

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-03-03

OpenAI shares two years of safety lessons from deploying GPT-3, Codex, and InstructGPT via API. Misuse actually detected (e.g., spam promoting suspicious medical products, racist roleplay) differed from initially anticipated risks like influence operations. Academic benchmarks poorly reflect real safety risks, so OpenAI built toxicity evaluation metrics and internal classifiers for sexual content, hate speech, and violence, used to filter pretraining data; deployment strategies included pre-launch risk analysis, red teaming, starting with small-scale users, use-case review, and post-incident retrospectives.

## Practical use

Helps AI developers understand the iterative safety approach of API-based deployment, the real forms of misuse encountered, and specific limitations of existing evaluation datasets (e.g., over-focus on single dimensions, multiple-choice formats that don't test generative output), useful as a reference for designing safety evaluation and monitoring processes.

## Evidence and limitations

The blog is based on OpenAI's own API deployment experience and mainly applies to API-style deployments; the authors note different deployment modes involve different cost-benefit tradeoffs and it should not be seen as a universal solution for all actors. Misuse figures are self-reported, and the company's discussion of labor market impacts is preliminary, with OpenAI itself stating it lacks understanding of net effects.

[Source](https://openai.com/index/language-model-safety-and-misuse)
