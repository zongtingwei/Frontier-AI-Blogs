---
article_id: b6096c30c708aaa15494
source_content_hash: 88184cc6853ec4b02d52bc7e312038234c9e400dbddc8d722402bf6b4d69b5a4
source_summary_hash: 7cc22282d45f8a79261b8b68d3f7849287bd5650a310997ac8b110285154a786
generated_at: '2026-11-13T10:50:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These examples then help to bootstrap training a new conditional language
  model
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: 3f992c239dad7732d2b22f871aefaae7bd3d1b95d2c271b556cbf4a0780cab24
---

# Evolution through large models

The study proposes Evolution through Large Models (ELM), using a code language model to generate human-like program mutations to improve genetic programming. The main experiments combine ELM with MAP-Elites to generate hundreds of thousands of runnable Python programs producing walking robots in the Sodarace domain, unseen in the model's pretraining, then use these samples to bootstrap training a conditional language model that outputs suitable walking robots for given terrains.

## Practical use

Provides research reference for combining program search, automatically generated samples, and conditional model training when target-domain training data is lacking.

## Evidence and limitations

The summary's main evidence comes from the Sodarace domain, without detailed success rates or cross-domain evaluation; no deployment capability for physical robots is validated.

[Source](https://openai.com/index/evolution-through-large-models)
