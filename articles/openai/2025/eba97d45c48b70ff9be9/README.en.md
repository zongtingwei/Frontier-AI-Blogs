# Introducing HealthBench

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-12

OpenAI introduces HealthBench, a healthcare AI benchmark built with 262 physicians who have practiced in 60 countries. It contains 5,000 multi-turn, multilingual realistic health conversations, each with physician-written rubrics totaling 48,562 items, scored by a model-based grader (GPT-4.1). Conversations span seven themes (emergencies, handling uncertainty, global health, etc.) with rubrics graded on accuracy, communication quality, context-seeking, and other axes; official results report o3 outperforming Claude 3.7 Sonnet and Gemini 2.5 Pro, and GPT-4.1 nano beating August 2024 GPT-4o at 25x lower cost. Two variants are also released: HealthBench Consensus (3,671 examples validated by multiple-physician consensus) and HealthBench Hard (1,000 examples where current frontier models still perform poorly); the benchmark and data are open on GitHub.

## Practical use

Developers can use the open benchmark to quantify model performance in medical scenarios, and researchers can use the themes, axes, and Consensus/Hard subsets to locate weaknesses (e.g., performance when context is missing, and worst-of-n reliability), with official scores serving as comparison baselines.

## Evidence and limitations

Scores come from a model-based grader (GPT-4.1); meta-evaluation shows its agreement with physicians is close to physician-physician agreement, but it remains automated model scoring rather than per-item human judgment. Conversations are synthetically generated with human adversarial testing to simulate real usage rather than real clinical data, and high benchmark scores do not imply clinical safety or efficacy; even the newest models reportedly have substantial room to improve on seeking context for underspecified queries and worst-case reliability.

[Source](https://openai.com/index/healthbench)
