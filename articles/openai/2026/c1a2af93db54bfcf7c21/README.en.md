# MedChemBench: A Benchmark for Evaluating AI Medicinal Chemistry Reasoning

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

OpenAI released MedChemBench, a benchmark for evaluating AI reasoning in medicinal chemistry tasks. It contains 99 questions covering 761 molecule structures drawn from 117 papers and patents, testing four areas: molecule structure reconstruction, scientific reasoning, compound ranking and selection, and property prediction. Evaluating 11 GPT models, GPT-6 Astra scored 83.3% at the xhigh reasoning setting, reaching 95.4% on structure reconstruction but only about half on compound selection and numerical property prediction.

## Practical use

Readers can understand the benchmark's composition and specific score gaps across models on structure reconstruction, evidence interpretation, compound selection, and property prediction, useful for assessing model capability boundaries in medicinal chemistry reasoning and areas needing improvement.

## Evidence and limitations

Results are based on reasoning tasks from historical literature and do not demonstrate that models can discover new drugs or improve lab decision-making; prior exposure of models to published sources cannot be ruled out. Each answer was a single attempt with no tools, feedback, or new experiments.

[Source](https://openai.com/index/introducing-medchembench)
