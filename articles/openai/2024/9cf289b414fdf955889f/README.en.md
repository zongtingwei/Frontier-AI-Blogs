# Deliberative alignment: reasoning enables safer language models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-20

The article proposes deliberative alignment, in which reasoning models directly learn human-written safety specifications and reason about their application before answering. The method first does supervised fine-tuning on chain-of-thought data citing the specifications, then reinforcement learning with a specification-accessible reward model, with no human-labeled answers; OpenAI reported o1 reduces both harmful responses and false refusals of benign requests across safety benchmarks and shows out-of-distribution generalization.

## Practical use

A methodological reference for studying specification-driven alignment training, especially for analyzing how synthetic data, process supervision, and outcome rewards jointly shape safety boundaries.

## Evidence and limitations

Results mainly measure specification adherence and jailbreak robustness on selected benchmarks and do not prove comprehensive safety; needing no human-labeled answers does not mean no human-written specifications, and growing capability may still expand potential risks.

[Source](https://openai.com/index/deliberative-alignment)
