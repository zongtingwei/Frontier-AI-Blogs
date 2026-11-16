# Qwen1.5-110B Release: The First 100B+ Model of the Qwen1.5 Series

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-25

The blog introduces Qwen1.5-110B, the first open-source model in the Qwen1.5 series exceeding 100 billion parameters, built with the same Transformer decoder architecture as other series models including GQA, supporting 32K context and multiple languages. Official evaluations show the base model at MMLU 80.4, MATH 49.6, and HumanEval 52.4, comparable to Meta-Llama3-70B; the Chat version scores 8.88 on MT-Bench and 43.90 LC Win Rate on AlpacaEval 2.0, clearly better than Qwen1.5-72B-Chat. The team attributes the improvement over 72B mainly to increased model size, with training recipes largely unchanged.

## Practical use

Provides comparison data between the 110B model and Llama-3-70B and Mixtral-8x22B on the same benchmarks, plus specific evidence on how scale affects chat model quality, useful as reference for studying the relationship between model size and performance.

## Evidence and limitations

Scores are officially self-reported; the attribution of performance differences to model size is the team's judgment; the 32K context and multilingual claims lack detailed evaluation tables; framework support information is subject to the Qwen1.5 blog at the time.

[Source](https://qwenlm.github.io/blog/qwen1.5-110b)
