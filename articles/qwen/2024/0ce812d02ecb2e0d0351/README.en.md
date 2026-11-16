# Qwen1.5 Series Release: Six Sizes with transformers Integration and 32K Context

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-02-04

The blog introduces the Qwen1.5 series, open-sourcing Base and Chat models in six sizes (0.5B, 1.8B, 4B, 7B, 14B, 72B) plus an MoE model, all supporting 32K context, with Int4/Int8 GPTQ, AWQ, and GGUF quantized versions. Key improvements include code merged into Hugging Face transformers (usable from 4.37.0 without trust_remote_code), human preference alignment via DPO and PPO, and enhanced multilingual capability; official evaluations show Qwen1.5-72B outperforming Llama2-70B across benchmarks, and 72B-Chat scoring 8.61 on MT-Bench. The blog also presents RAG (RGB), agent (T-Eval), tool-use, and code interpreter results plus framework usage examples.

## Practical use

Provides complete practical information for deployment and fine-tuning: transformers loading, chat template usage, vLLM/SGLang/llama.cpp/Ollama support, quantized model choices, and quantitative RAG and tool-use evaluation data, enabling direct setup of OpenAI-compatible APIs or local inference.

## Evidence and limitations

Scores are officially self-reported; comparisons with closed models like GPT-4 rely on the team's chosen settings; the team acknowledges Qwen1.5-72B-Chat still lags GPT-4 significantly on code interpreter tasks; RGB and T-Eval evaluations were run without benchmark-specific optimization, reflecting general rather than tuned performance.

[Source](https://qwenlm.github.io/blog/qwen1.5)
