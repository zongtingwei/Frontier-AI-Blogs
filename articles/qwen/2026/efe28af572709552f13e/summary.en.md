---
article_id: efe28af572709552f13e
source_content_hash: 5b1d8c074f56b663c148b9fdc84581ad95d784465ead405bcf7a151d84be011a
source_summary_hash: ca611d98e2a86c7694f8d2163b71b73fa566bfa6a524de22eb7e7639a340db56
generated_at: '2026-11-16T08:45:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we inserted and trained Sparse Autoencoders (SAEs) within Qwen’s hidden
  layers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:46+00:00'
  input_hash: 24c496a30de2c338785686668e30f8a0a0f226ee17623a7ed871e494509cb711
---

# Qwen-Scope: Decoding Intelligence, Unleashing Potential

Qwen-Scope is an official sparse autoencoder (SAE) interpretability toolkit for the Qwen3 and Qwen3.5 series, covering 7 large models (dense and MoE). The team released 14 sets of SAE weights, each trained on 0.5B pretraining tokens, with SAE widths from 32K to 128K. Four applications are shown: controlling outputs at inference via feature activation (language, entities, style); text classification (e.g., toxic text) with few seed examples plus targeted data synthesis from inactive features, with a reported ~15x gain in training data efficiency; designing SFT losses or RL sampling strategies targeting anomalous features like code-switching and repetition; and using feature coverage analysis to detect benchmark redundancy.

## Practical use

Useful for understanding internal feature representations of Qwen models and as a reference for feature-guided data synthesis, targeted fine-tuning, and benchmark dataset selection. The open-source SAE weights are available on Hugging Face and ModelScope.

## Evidence and limitations

The efficiency gain (~15x) and classification results are company-reported, with experimental details deferred to the technical report. SAEs were trained on only 0.5B tokens per model, limiting feature coverage, and results may not generalize beyond the Qwen3 and Qwen3.5 series.

[Source](https://qwen.ai/blog?id=qwen-scope)
