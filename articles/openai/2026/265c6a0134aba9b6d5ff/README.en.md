# How Enabling Two Settings Tripled Our Scores on the ARC-AGI-3 Benchmark

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-29

OpenAI found that GPT-5.6 Sol scored only 7.8% on ARC-AGI-3 (GPT-5.5 just 0.4%), and traced the problem to the official evaluation framework discarding private reasoning after each action and using rolling truncation to drop older action records. Switching to the Responses API to retain reasoning and replace rolling truncation with compaction raised GPT-5.6 Sol from 13.3% to 38.3% on the public task set while cutting output tokens roughly 6x. The blog accordingly recommends API developers retain reasoning, enable compaction, and use the Responses API.

## Practical use

Helps developers understand that benchmark results can be affected by API settings and framework design, and gives concrete practice for retaining reasoning and enabling compaction in the Responses API to improve long-horizon agent performance; evaluators can use it to judge whether a benchmark matches real deployment configurations.

## Evidence and limitations

The data are OpenAI self-reported results for GPT-5.6 Sol on its public task set; scores use the RHAE metric, the model does not know the scoring method, and the blog estimates the average human tester scores 48%. The findings are observations under this benchmark and model/framework configuration; applicability to other tasks or models is unverified.

[Source](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores)
