# Model Distillation in the API

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-01

The article introduces a then-new model distillation workflow integrating Stored Completions, the beta Evals, and fine-tuning, letting developers train cheaper models on outputs from models like GPT-4o and o1-preview. The example first establishes an evaluation for GPT-4o mini, then collects and filters GPT-4o input-output pairs, fine-tunes, and re-evaluates. If performance falls short, developers continue improving data, training parameters, or adding samples for weak scenarios to judge production readiness.

## Practical use

Provides a complete process from baseline evaluation and production sample curation to iterative fine-tuning, useful for designing cost and performance optimization experiments for specific tasks.

## Evidence and limitations

No measured performance or cost results for concrete tasks are given, and distillation does not guarantee smaller models fully match larger ones; product availability, beta status, and free credits reflect arrangements at the time.

[Source](https://openai.com/index/api-model-distillation)
