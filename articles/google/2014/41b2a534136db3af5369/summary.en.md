---
article_id: 41b2a534136db3af5369
source_content_hash: d418379875595728b9d204500eb70a8d462fc12135dc1013fdafbed89e55097b
source_summary_hash: 42b99a25d78fa377849a460b4d6bd0f6b4bb8fd3fe638cf82cea1cf3634d01a3
generated_at: '2026-11-16T12:47:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 99.6 percent accurate in predicting PUE
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:44+00:00'
  input_hash: 280f3fb51bc650b659100b06637b85adf4645f0cc468865ef0263c978c775611
---

# Better data centers through machine learning

The blog describes how Jim Gao, an engineer on Google's data center team, developed machine learning models through a 20% project to predict and improve data center efficiency. The models analyze operational data such as IT load, outside air temperature, and cooling equipment settings (PUE is measured every 30 seconds) and predict PUE with 99.6% accuracy; the team once used them to adjust cooling setups while some servers were temporarily offline, reducing the impact on PUE. Google also released a white paper on the approach.

## Practical use

Useful for understanding an early practice of applying machine learning to data center energy optimization; the white paper lets other operators attempt to replicate the approach.

## Evidence and limitations

Results are Google's self-reported model accuracy and a single anecdote; no long-term energy savings data is given, and the claim that its data centers use half the energy of typical ones is the company's own statement.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/better-data-centers-through-machine)
