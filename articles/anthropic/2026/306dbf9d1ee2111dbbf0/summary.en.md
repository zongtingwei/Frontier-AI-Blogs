---
article_id: 306dbf9d1ee2111dbbf0
source_content_hash: 8d481e073b56a8a4793c6b34b5d54f01a03c26673101b4bc02fdd0bdb88b9295
source_summary_hash: 1fd8ac52a60f83c51a55609863c13516bafa18920a1a75b7916d392e20b9ae0c
generated_at: '2026-11-13T10:55:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GRAM produces all five from one run and switches between them by deleting
  weights at inference.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:17+00:00'
  input_hash: 3799825f5749f3f44a6d88aa52fccd59153189938c4dbd7fa7774ce0a99d56b0
---

# Modular Pretraining Enables Access Control

The article proposes Gradient-Routing Assisted Modules (GRAM), which selectively update general weights and domain modules during pretraining to isolate sensitive knowledge, allowing a single training run to produce a model switchable across multiple capability configurations. Experiments covered synthetic stories plus dual-use data in virology and cybersecurity at 50 million to 5 billion parameter scales, with performance approaching models trained on separately filtered data. Experiments on composing capabilities and incomplete labeling also suggested potential advantages over LoRA.

## Practical use

Provides a research reference for implementing per-domain model capability access control, with experimental comparisons to data filtering, LoRA, and post-hoc unlearning approaches.

## Evidence and limitations

The method has not been used in production models and evaluation relies mainly on loss metrics, with no validation at frontier scale or on downstream dangerous tasks. Scale advantages are relative to baselines, larger models may still have higher absolute capability after removal, and capability entanglement remains unsolved.

[Source](https://alignment.anthropic.com/2026/modular-pretraining)
