---
article_id: 365b999051a41b2bb6bf
source_content_hash: f76cdf00c05c328f2f5b6f7f8d4361ff6ef61a808616343fc6686f9e19382fff
source_summary_hash: 472cb7770d5f520323fa0c21121be723fbb681d19de7ccee5343a0d649e9f0a0
generated_at: '2026-11-13T10:49:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: these capabilities come natively, without relying on separate specialized
  models.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: 34233f1cb59e808075149dead06bf4bc47ca202168add6c400370845900199ff
---

# Thinking with images

The post describes how o3 and o4-mini invoke tools during reasoning to crop, zoom, rotate, or otherwise manipulate input images, combining visual and textual information without separate specialized models. OpenAI reports they outperform predecessors on tested multimodal tasks and reach 95.7% accuracy on the V* visual search benchmark, while noting limits like redundant processing, basic perception errors, and inconsistent results across attempts.

## Practical use

Clarifies how image manipulation becomes part of the reasoning process, informing evaluation design for chart analysis, photo-based problem solving, and screenshot debugging.

## Evidence and limitations

Results come from specified benchmarks and high reasoning-effort settings, all examples were produced by o3, and some metrics were updated after system prompt changes. High benchmark scores do not guarantee reliability on arbitrary images, and the page notes both models' historical access arrangements are no longer valid.

[Source](https://openai.com/index/thinking-with-images)
