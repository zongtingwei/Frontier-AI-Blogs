---
article_id: 24a2e8a642921bb9f53b
source_content_hash: 2fff5106eadfec7b662fe03c38938e1589537a89b6a86a321f7cc00e3f229431
source_summary_hash: 2629bd11cbb972c175ea176a1042e0c3e5e2e494f946704879a9119f58bde25a
generated_at: '2026-11-13T10:56:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The goal of character training is to make Claude begin to have more
  nuanced, richer traits
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:15+00:00'
  input_hash: ba531c56baeb431c05bff8f00428e3b56a049b20d1ac555d0551344e037c0717
---

# Claude's Character

The article describes how Claude 3 for the first time added 'character training' to alignment fine-tuning, aiming beyond harm avoidance to cultivate traits like curiosity, openness, thoughtfulness, and honesty, while helping users understand the model's biases and relationship boundaries. Training uses a variant of Constitutional AI in which Claude generates relevant prompts and candidate responses, ranks them itself, and trains a preference model; researchers define the traits and review behavioral changes.

## Practical use

It offers a reference for designing how assistants express values, behave in non-sycophantic ways, and set human-AI relationship boundaries, and shows how synthetic preference data can be combined with manual behavioral checks.

## Evidence and limitations

The article mainly presents design philosophy and training process without quantitative controlled experiments; user feedback that conversations felt more engaging cannot prove character training's independent effect and is not evidence that the model has consciousness.

[Source](https://www.anthropic.com/research/claude-character)
