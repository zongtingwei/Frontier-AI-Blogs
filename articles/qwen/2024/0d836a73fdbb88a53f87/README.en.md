# Qwen2.5-LLM Release: Seven Open Models from 0.5B to 72B with Benchmarks

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-09-19

The blog introduces the Qwen2.5 language model series, open-sourcing seven sizes (0.5B/1.5B/3B/7B/14B/32B/72B), with the pre-training dataset expanded from Qwen2's 7 trillion tokens up to 18 trillion. Official evaluations show the Qwen2.5-72B base model at MMLU 86.1 and MATH 62.1, and the Instruct version at MATH 83.1, LiveCodeBench 55.5, and Arena-Hard 81.2; long-text generation improved from about 1K to over 8K tokens, with most models supporting 128K context. The blog also reports multilingual instruction following, knowledge benchmarks (AMMLU, JMMLU, etc.), and BLEnD cultural understanding results.

## Practical use

Provides complete parameter tables (context length, licenses), cross-model comparisons of Base and Instruct models per size on the same benchmarks, and the evaluation position of API models like Qwen-Turbo, useful for open-model replacement or deployment decisions.

## Evidence and limitations

All scores are officially self-reported, including comparisons against GPT-4o-mini and Llama-3 under the team's chosen settings; 72B and 3B use the Qwen License and Qwen Research License, not all Apache 2.0; the extended MGSM8K and multilingual IFEval are internally translated benchmark sets.

[Source](https://qwenlm.github.io/blog/qwen2.5-llm)
