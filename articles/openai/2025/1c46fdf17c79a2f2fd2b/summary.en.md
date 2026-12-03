---
article_id: 1c46fdf17c79a2f2fd2b
source_content_hash: 6cac62dc6346f9cccd4ce1ccb567890cda9e7e712039bb480c658f85ca2addb5
source_summary_hash: a0ec6e440329203ea425a13618c41c2d0e485a9d2e607e79ece40152bb8d7a10
generated_at: '2026-12-03T01:54:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: two open-weight reasoning models available under the Apache 2.0 license
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:40+00:00'
  input_hash: 646be85b65b1bd029d3f9b442389aa90d130233573c9e1ee917dd14a1ea7bfad
---

# gpt-oss-120b & gpt-oss-20b Model Card

OpenAI released gpt-oss-120b and gpt-oss-20b as open-weight, text-only reasoning models under the Apache 2.0 license. Both support tool use, full chain-of-thought, structured outputs, adjustable reasoning effort, and compatibility with the Responses API. According to the model card, capability evaluations and adversarial fine-tuning tests under the Preparedness Framework concluded that gpt-oss-120b did not reach the High threshold in the biology/chemistry, cybersecurity, or AI self-improvement categories.

## Practical use

Explains the architecture features of the two open models (customizability, CoT, structured outputs, reasoning-effort control), the official safety evaluation process and conclusions, and the special risks of open-weight models, including the note that deployers must add their own safeguards.

## Evidence and limitations

The safety conclusions are OpenAI's self-reported evaluation results, and SAG review is an internal process rather than independent third-party verification. The model card states that fine-tuning to bypass safeguards cannot be revoked or remedied by OpenAI, and users must implement system-level protections themselves.

[Source](https://openai.com/index/gpt-oss-model-card)
