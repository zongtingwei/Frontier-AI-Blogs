---
article_id: 0ce812d02ecb2e0d0351
source_content_hash: fbfc3c721960c5321630c56856a80027ab3b1760ca032906b4e3bf67e57c4439
source_summary_hash: 76421a7bc60260396eaf02ea0af323b0282a607c96beee37b2d68bba9946d6ba
generated_at: '2026-11-16T12:47:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: making it accessible with `transformers>=4.37.0` without needing `trust_remote_code`
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:32+00:00'
  input_hash: 1030dcdc24fc00a25b459812a66ad5b4600e9ba0fe49eb8c56eed236eee9fa11
---

# Qwen1.5 Series Release: Six Sizes with transformers Integration and 32K Context

The blog introduces the Qwen1.5 series, open-sourcing Base and Chat models in six sizes (0.5B, 1.8B, 4B, 7B, 14B, 72B) plus an MoE model, all supporting 32K context, with Int4/Int8 GPTQ, AWQ, and GGUF quantized versions. Key improvements include code merged into Hugging Face transformers (usable from 4.37.0 without trust_remote_code), human preference alignment via DPO and PPO, and enhanced multilingual capability; official evaluations show Qwen1.5-72B outperforming Llama2-70B across benchmarks, and 72B-Chat scoring 8.61 on MT-Bench. The blog also presents RAG (RGB), agent (T-Eval), tool-use, and code interpreter results plus framework usage examples.

## Practical use

Provides complete practical information for deployment and fine-tuning: transformers loading, chat template usage, vLLM/SGLang/llama.cpp/Ollama support, quantized model choices, and quantitative RAG and tool-use evaluation data, enabling direct setup of OpenAI-compatible APIs or local inference.

## Evidence and limitations

Scores are officially self-reported; comparisons with closed models like GPT-4 rely on the team's chosen settings; the team acknowledges Qwen1.5-72B-Chat still lags GPT-4 significantly on code interpreter tasks; RGB and T-Eval evaluations were run without benchmark-specific optimization, reflecting general rather than tuned performance.

[Source](https://qwenlm.github.io/blog/qwen1.5)
