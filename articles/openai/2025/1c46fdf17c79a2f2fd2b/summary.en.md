---
article_id: 1c46fdf17c79a2f2fd2b
source_content_hash: 7b6d5af52de6d34764a21e2da415c3f905184b0afbbd52d4efa8b650a120e704
source_summary_hash: 720bd28a0a3c1f63a63999f0867c83dfd2cb2e7cbced161cb558551961f40f11
generated_at: '2026-11-13T10:49:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: these text-only models are compatible with our Responses API and are
  designed
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:02+00:00'
  input_hash: b54f0bdcdd0240bee66aeb2465dd0c913ed2c75a461828e08ec9b7efe24c6d2c
---

# gpt-oss-120b & gpt-oss-20b Model Card

The page introduces two open-weight, text-only reasoning models released under the Apache 2.0 license and a usage policy, supporting adjustable reasoning effort, tool use, structured outputs, and full chain-of-thought. OpenAI reports that the default gpt-oss-120b did not reach High indicator thresholds across three tracked capability categories, and adversarial fine-tuning tests for biology-chemistry and cyber domains also did not reach those levels. It stresses that once weights are open, access cannot be revoked or uniform safeguards added, so deployers bear responsibility for system-level safety design.

## Practical use

Helps distinguish a model's default safety behavior from deployers' safeguards and explains why open-weight risk assessment needs to include malicious fine-tuning scenarios.

## Evidence and limitations

The input is a model card overview without full experimental details; the primary safety testing targeted the 120b, and failure to reach thresholds in specific fine-tuning experiments does not prove all attack methods or downstream systems are safe.

[Source](https://openai.com/index/gpt-oss-model-card)
