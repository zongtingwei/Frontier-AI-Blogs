# Seed-Coder Open-Sourced: Building Code Training Data with LLM Filtering

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-19

ByteDance Seed introduced a model-centric code data pipeline that uses LLMs to filter data for readability, modularity, clarity, and reusability, and employed a 1.3B scorer to scale GitHub code processing. It produced a 6-trillion-token pretraining corpus and 1.2 trillion tokens of web code data. The resulting 8B Seed-Coder family includes Base, Instruct, and Reasoning versions; the team reported a 19.2% resolved rate on SWE-bench Verified, 146.5 on IOI'2024, and a Codeforces ELO of 1,553.

## Practical use

It documents concrete procedures for code pretraining-data filtering, instruction-data construction, and LongCoT reinforcement learning, offering a reference for low-human-effort data pipelines and small code-model training.

## Evidence and limitations

The performance and ablation results are self-reported, and the blog presents only part of the evaluation. Because the models were pretrained solely on 6 trillion code tokens, the team explicitly notes limited general natural-language understanding and broader-task capability; the results do not establish general-purpose model quality.

[Source](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated)
