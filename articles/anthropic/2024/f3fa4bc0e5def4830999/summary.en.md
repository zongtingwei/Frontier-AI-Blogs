---
article_id: f3fa4bc0e5def4830999
source_content_hash: 1226fbb34d2b6be8f6db2085905196786d821e567eaaa909900a8377f9207513
source_summary_hash: e7facee4f3d81c28adf274c562ac6274a735c8df607346b6304e60e18c3bff4b
generated_at: '2026-11-13T10:50:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Training Claude to count pixels accurately was critical. Without this
  skill, the model finds it difficult
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:14+00:00'
  input_hash: ee281bb3c9a8527cdd84a9c79bd7b2b14423159078b691c5f7de13d006198652
---

# Developing a computer use model

The article describes the computer-use capability then in public beta for Claude 3.5 Sonnet: the model reads screenshots, judges pixel positions, and moves the mouse and types via tools, generalizing from training on a small number of simple software programs. Anthropic reports an OSWorld score of 14.9%, still far below the human range of roughly 70-75%, and discusses prompt injection, misuse monitoring, and issues like slowness, error-proneness, and screenshots missing transient events.

## Practical use

Offers R&D insights from visual understanding to interface operation, and helps developers identify reliability bottlenecks and safety testing priorities for screenshot-based agents.

## Evidence and limitations

Results correspond to the model and specific benchmarks at the time; ASL-2 is an official risk assessment and does not mean operational risks are absent, and demonstrated generalization does not equal reliable completion of general software tasks.

[Source](https://www.anthropic.com/news/developing-computer-use)
