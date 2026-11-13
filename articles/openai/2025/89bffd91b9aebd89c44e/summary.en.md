---
article_id: 89bffd91b9aebd89c44e
source_content_hash: efe4d2f7c1ae87bcdc7bc3b0b353340d6547d173e8048e7e2b218877427463b4
source_summary_hash: a993ef0d2c71269564d7b84a379cfac4009aea8dc65b9bd86c40a4510c92220c
generated_at: '2026-11-13T10:49:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We are replacing the existing GPT‑4o‑based model for Operator with
  a version based on OpenAI o3.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:08+00:00'
  input_hash: 93c62bcd75dd8fce7738c45ac43a4b881c99c0b4a65cfeb2a8841a943b465326
---

# Addendum to OpenAI o3 and o4-mini system card: OpenAI o3 Operator

This system card addendum describes Operator switching from a GPT-4o-based model to an o3-based version, while the API version remains based on 4o. o3 Operator retains the layered safety design and adds safety fine-tuning data targeting computer use, confirmation, and refusal boundaries; it inherits o3's coding ability but has no native code environment or terminal access.

## Practical use

Helps readers distinguish between the Operator product and API model versions, and understand the boundaries among browser-action capabilities, safety training, and execution environment permissions.

## Evidence and limitations

The text only outlines the version change and safety design, with no safety evaluation numbers or real task performance; it cannot be taken to mean all computer-use risks have been resolved.

[Source](https://openai.com/index/o3-o4-mini-system-card-addendum-operator-o3)
