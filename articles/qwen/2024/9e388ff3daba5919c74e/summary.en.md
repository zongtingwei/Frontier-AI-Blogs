---
article_id: 9e388ff3daba5919c74e
source_content_hash: 10db3e8234caa33eb4240bd2f4a24bda140a749dfd87d820f640acea4d3c4b95
source_summary_hash: c1a42ce127528e5254c66e877eb78190fc9033efb50936cfce415b60e3055c31
generated_at: '2026-11-16T13:02:08+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Our latest release features the LLMs Qwen2.5, along with specialized
  models for coding
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:08+00:00'
  input_hash: 09844f8c3d6ea82fdd2f76ac914f2b2ef78b1a8994e9f9a9c6380be99d269b87
---

# Qwen2.5: A Family of Foundation and Specialized Models

The blog releases Qwen2.5, Qwen2.5-Coder, and Qwen2.5-Math in multiple parameter sizes, along with Qwen2-VL-72B. Qwen2.5 was pretrained on up to 18 trillion tokens, supports up to 128K context and more than 29 languages, and improves instruction following, long-text generation, structured-data understanding, and JSON output. Qwen2.5-Coder uses 5.5 trillion code-related tokens, while Qwen2.5-Math supports Chinese and English with CoT, PoT, and TIR; the blog also provides benchmark comparisons and deployment examples for Transformers, vLLM, and related tools.

## Practical use

Users can select general, coding, or mathematics models by task and use the documented Hugging Face, vLLM, Ollama, and tool-calling configurations for local or service deployment.

## Evidence and limitations

The reported scores come from the benchmarks, model versions, and official comparisons listed in the blog. The 3B and 72B variants are exceptions to the Apache 2.0 licensing statement, and API models differ from open-weight models in access and usage; reported evaluations do not establish performance on every real-world task.

[Source](https://qwenlm.github.io/blog/qwen2.5)
