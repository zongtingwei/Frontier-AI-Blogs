---
article_id: d6aa18c5f02ff355fee8
source_content_hash: f091c8caf24124f8e095b13cde538bf29b4a91d1641eccaa1500c87f96cb9ce3
source_summary_hash: 10febfe8b7f9db18576d4af08fa0f2fa277fb357038c079d0a17fd1028918c34
generated_at: '2026-12-20T01:21:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: block research on pretraining, the first stage of building large language
  models (LLMs)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-20T01:21:48+00:00'
  input_hash: 493c2c21612f1a722c955f1bd11e9f7b0706a5ef29a42ab0e95827d3d0f9dc63
---

# Expanding our safeguards on AI research

Anthropic announced two measures: starting with the next Opus model, it will block research related to LLM pretraining data, tokenizers, architectures, optimizers, and scaling across all model sizes. It will also adjust how publicly released models are trained, limiting per-model advances in pretraining methods, architectures, and kernels, with the goal of preventing model capabilities from significantly exceeding Claude Opus 5.5. Blocking is visible to users, and affected work can fall back to earlier Claude models; internal research models are exempt. Stated reasons include dangerous model proliferation, progress exceeding human control, and the risk of algorithm leakage narrowing the gap with China.

## Practical use

Clarifies the specific scope of Anthropic's AI research restrictions, the distinction between fallback mechanisms and training-level limits, and the company's argument about compute multiplier proliferation risks—useful for assessing the impact on research users.

## Evidence and limitations

The blog admits blocking is imperfect and may catch legitimate research, especially LLM-training-related work. The effectiveness and side effects of training limits rest mainly on Anthropic's self-reported internal evaluations without independent verification, and all measures are voluntary.

[Source](https://www.anthropic.com/news/expanding-safeguards-ai-research)
