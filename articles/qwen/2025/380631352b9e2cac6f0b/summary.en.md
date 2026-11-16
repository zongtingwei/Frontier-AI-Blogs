---
article_id: 380631352b9e2cac6f0b
source_content_hash: b18a0b8f0efa74a7915fa718e05e11d567c100ae61daffa27ee1e906d2698364
source_summary_hash: a0fded64d533d7fa3f891c8942ad737269a43c6aeab0dbab2141269c765da646
generated_at: '2026-11-16T12:47:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the dataset for Qwen3 has been significantly expanded compared to Qwen2.5
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:17+00:00'
  input_hash: 78fa55b3033cf966f0ff05f225f2e0ac567c77f26ecaa9627923470c6bf07fa7
---

# Qwen3 Release: Hybrid Thinking Modes and 119-Language Support

The blog releases the Qwen3 series; flagship Qwen3-235B-A22B (235B total, 22B active parameters) is officially claimed to be competitive with DeepSeek-R1, o1, o3-mini, Grok-3 and Gemini-2.5-Pro on coding and math benchmarks. Two MoE models and six dense models (0.6B to 32B) are open-weighted under Apache 2.0. Key features include hybrid thinking/non-thinking modes with thinking-budget control, support for 119 languages and dialects, and improved MCP and tool-calling. Pre-training used ~36 trillion tokens in three stages; post-training used four stages: long-CoT cold start, reasoning RL, mode fusion, and general RL.

## Practical use

Provides concrete code and configurations for deploying Qwen3 with transformers, SGLang, vLLM, Ollama and more; the /think and /no_think soft switches and Qwen-Agent examples can be used directly for tool-calling applications; the pre- and post-training pipelines serve as training-method references.

## Evidence and limitations

Comparisons with closed-source models are officially self-reported benchmarks; actual performance varies by task and requires independent verification; the depth of 119-language support is not detailed per language.

[Source](https://qwenlm.github.io/blog/qwen3)
