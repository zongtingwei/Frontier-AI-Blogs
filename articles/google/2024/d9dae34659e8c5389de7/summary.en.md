---
article_id: d9dae34659e8c5389de7
source_content_hash: fe4db2ef71a4dbc7967bf9e9f2bf42fb7829eed20e54b2e20252652b0a0ec372
source_summary_hash: c900da9013764cb11fafe50bc6d5dc0a869d2e35fedc4ba2beb911548850151e
generated_at: '2026-11-16T11:22:38+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: You can fine-tune Gemma models on your own data to adapt to specific
  application needs
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:39+00:00'
  input_hash: bc207475a52c702d0cf7414ebef273c5a0f36b990aed250926e10c836e346764
---

# Gemma launch: open 2B and 7B model weights, fine-tuning support and safety tools

The blog released Gemma 2B and 7B open model weights, each with pretrained and instruction-tuned variants, and described JAX, PyTorch and TensorFlow toolchains alongside local and cloud deployment support. Google reported that the models outperformed some larger models on key benchmarks and described training-data filtering, fine-tuning and reinforcement learning from human feedback for instruction-tuned variants, plus red-teaming and adversarial evaluations. An accompanying toolkit offered safety classification, behavior debugging and development guidance; the terms at the time permitted responsible commercial use and distribution.

## Practical use

The article provides a starting point for selecting lightweight models and adapting them for summarization or retrieval-augmented generation, with pointers to inference, supervised fine-tuning, safety classification and debugging tools.

## Evidence and limitations

Performance claims came from Google, and the supplied body text did not list specific benchmark scores or test configurations; those details require the technical report and model card. Safety measures do not guarantee the elimination of risk, and open weights do not mean that commercial use is free of contractual restrictions.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-open-models)
