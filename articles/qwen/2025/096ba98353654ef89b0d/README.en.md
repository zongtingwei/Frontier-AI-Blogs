# Qwen2.5-1M: Open-Source Models with 1M-Token Context

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-01-27

The blog introduces the open-source Qwen2.5-7B-Instruct-1M and 14B-Instruct-1M, the first open-source Qwen models extended to 1M-token context, along with an open-sourced vLLM-based inference framework. Training used progressive extension (4K to 256K pretraining, two-stage SFT, short-text RL), combined with Dual Chunk Attention length extrapolation and MInference-based sparse attention improvements, achieving 3.2x to 6.7x prefill speedup on 1M-token inputs. Official evaluations report the 14B model surpassing Qwen2.5-Turbo and GPT-4o-mini on most long-context tasks.

## Practical use

Useful for learning the specific techniques of long-context training, length extrapolation, and sparse-attention inference; provides step-by-step local deployment guidance including VRAM requirements (at least 120GB for 7B, 320GB for 14B) and vLLM launch parameter examples.

## Evidence and limitations

Long-context evaluations are self-reported; the instruct models were trained on 256K context with 1M relying on extrapolation; VRAM and speedup figures are official test results under specific GPU configurations.

[Source](https://qwenlm.github.io/blog/qwen2.5-1m)
