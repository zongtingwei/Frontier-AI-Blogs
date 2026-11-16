# Qwen1.5-32B Release: A Mid-Size Model Between 14B and 72B

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-02

The blog introduces Qwen1.5-32B and Qwen1.5-32B-Chat, new additions to the Qwen1.5 series with the same architecture plus GQA, positioned as a middle size balancing performance against memory and inference cost. Official evaluations show the base model at MMLU 73.4, GSM8K 77.4, MATH 36.1, and BBH 66.8, weaker than 72B but surpassing Llama2-34B and Mixtral-8x7B on most tasks; the Chat version scores 8.30 on MT-Bench, close to the 72B's 8.61. The blog also reports multilingual evaluation across 12 languages (average 56.91) and the Needle in a Haystack test at 32K context.

## Practical use

Provides a compromise option for users constrained by 72B memory and inference costs who need more than 14B capability (especially in agent scenarios); the Base/Chat/multilingual/long-context data supports capacity planning and model replacement comparisons.

## Evidence and limitations

Scores are officially self-reported; comparisons with same-scale and larger models rely on the team's chosen evaluation settings; long context is only reported via Needle in a Haystack; deployment and fine-tuning usage is deferred to the main Qwen1.5 blog.

[Source](https://qwenlm.github.io/blog/qwen1.5-32b)
