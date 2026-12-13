---
article_id: 9bf6ddc329075d0e1e71
source_content_hash: bec3f0ad09ae77870f8e2ea8101dcd55b37178aed610b8fa18f7716dda400cd2
source_summary_hash: f1dd856f3ba54980684358d08e40c44778e79884330bd115e41838dc5d10ccdc
generated_at: '2026-12-13T12:41:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we found much higher corresponding neural activity than when we told
  the model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:24+00:00'
  input_hash: 8ec7e0a655ae272ca98895fda0be08070bcc1b1785a7763b6e2dad7ec16ceaf4
---

# Signs of introspection in large language models

Anthropic tested Claude models' introspective abilities using a "concept injection" method: after injecting activation vectors with known meanings, models could report detecting an anomalous internal state before mentioning the concept, though Opus 4.1 succeeded only about 20% of the time. Other experiments showed models judged whether prefilled outputs were their own based on prior internal "intent," and could modulate internal representations of concepts on instruction or with incentives. At the time of testing, Opus 4 and 4.1 performed best, and post-training significantly affected introspective performance.

## Practical use

Shows how activation vector injection can compare a model's self-reports against its actual internal states to distinguish genuine introspection from fabricated answers, useful for understanding the experimental design and limits of model transparency research.

## Evidence and limitations

Introspection is highly unreliable and depends on injection strength, with failure in most cases; mechanistic explanations remain speculative and concept vectors' meanings cannot be fully determined. The experiments are artificial scenarios and the results do not prove the models have consciousness.

[Source](https://www.anthropic.com/research/introspection)
