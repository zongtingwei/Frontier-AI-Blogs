# OpenAI o1-mini: A Cost-Efficient Model for STEM Reasoning

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-12

The blog introduces o1-mini, a smaller model optimized for STEM reasoning during pretraining and trained with the same high-compute reinforcement learning pipeline as o1. At release (September 2024), it scored 70.0% on AIME math competition problems (vs. 74.4% for o1 and 44.6% for o1-preview), reached 1650 Elo on Codeforces, and beat GPT-4o on some benchmarks like GPQA and MATH-500, but was weaker on non-STEM factual knowledge tasks like MMLU. It was initially available to tier 5 API users at 80% lower cost than o1-preview, and as an alternative for ChatGPT Plus, Team, Enterprise, and Edu users with higher rate limits and lower latency—roughly 3-5x faster than o1-preview in examples.

## Practical use

Useful for understanding o1-mini's positioning and performance data at the time: suited to applications needing reasoning without broad world knowledge. Its safety evaluations (e.g., StrongREJECT jailbreak score of 0.83 vs. GPT-4o's 0.22) serve as a reference for comparing model safety.

## Evidence and limitations

Data reflects the September 2024 release; o1-mini has since been retired from the API. Results are officially self-reported benchmarks and human preference evaluations, not third-party reviewed; non-STEM factual knowledge (dates, biographies, common-sense QA) was only comparable to smaller models like GPT-4o mini.

[Source](https://openai.com/index/openai-o1-mini-advancing-cost-efficient-reasoning)
