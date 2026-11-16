---
article_id: 9f65ab81f004257904cb
source_content_hash: 473636fe8919d52d0fe89ab2a668a442fc225e49d564dfdfae23c300cc577845
source_summary_hash: 3b4de2de3aeae2b890cadfd8a59ea3299ff30c76fd5882e3878e2ba77168e888
generated_at: '2026-11-16T11:12:05+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: To address many of these issues, we created a dataset of purposefully
  designed videos of real-world activities
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:05+00:00'
  input_hash: c7145abefee86db978efeb381ff435f3c34a5d97c70756b8f900b1ecd32d0f9f
---

# Perception Test: Multimodal Perception Evaluation with Real-World Video

Perception Test evaluates general perception using real-world activity videos, audio, and text across six tasks: object and point tracking, temporal action and sound localisation, and multiple-choice and grounded video question answering. More than 100 participants filmed variations of 37 scripts, producing 11,609 videos averaging 23 seconds, with spatial and temporal annotations. An optional 20% fine-tuning split is provided; the remainder comprises public validation data and a held-out test set evaluated only through a server. Diagnostics cover semantics, physics, temporal memory, and abstraction.

## Practical use

It enables multimodal models to be compared on shared data and tasks and helps identify weaknesses in memory, tracking through occlusion, temporal understanding, and other areas by computational task, situation, and reasoning type.

## Evidence and limitations

The data mainly depict scripted simple games and everyday activities and cannot by themselves establish open-environment or human-level perception. The optional fine-tuning split and external-pretraining assumption also affect comparability. No model rankings are reported, and diversity goals for participants and scenes do not guarantee comprehensive representation.

[Source](https://deepmind.google/blog/measuring-perception-in-ai-models)
