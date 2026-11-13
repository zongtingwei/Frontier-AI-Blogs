---
article_id: e348e92308b875980759
source_content_hash: 3a9ce5e00bb44f763ef7e72fa384c7b508e977bab215451bc3d6880e015a3f5c
source_summary_hash: 7dc814ff8b0b54b2b6e0d6006e1b7d3bb09c3b95270fb777fce651202d3d5998
generated_at: '2026-11-13T10:56:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Today all existing API developers with a history of successful payments
  can access
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:10+00:00'
  input_hash: 8709a70b6625c21716d0842cff6a100106453e0377a2d76b293d5d4488939feb
---

# GPT-4 API General Availability and Deprecation of Older Models in the Completions API

OpenAI announced that 8K-context GPT-4 was being opened to existing API developers with a history of successful payments, and that the GPT-3.5 Turbo, DALL·E, and Whisper APIs moved to general availability. The company recommended migrating to the Chat Completions interface, which supports system messages, function calling, and multi-turn interactions. The announcement also listed replacement arrangements for older completion models, embedding models, and the Edits API on January 4, 2024, distinguishing between automatic upgrades, manual migration, and re-fine-tuning.

## Practical use

Provides a clear index for mapping historical API dependencies and migration responsibilities, particularly useful for identifying data pipelines that require re-fine-tuning or embedding regeneration.

## Evidence and limitations

This is a historical availability and deprecation announcement; the page's update date should not be treated as the date all events occurred. The claim that structured input reduces prompt injection risk is not a security guarantee.

[Source](https://openai.com/index/gpt-4-api-general-availability)
