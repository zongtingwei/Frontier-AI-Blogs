---
article_id: 1dcea8b0f8acab144d94
source_content_hash: a5e12b9376bb278cbd632945481fb46d315fa2a524c8782946cb1adf9b0626ed
source_summary_hash: bd6fec391c9aa05c4cbe3c966b0665f42988a496074c58c973fa265a16e8b857
generated_at: '2026-12-18T01:58:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reduced image generation latency by up to 50% compared with Images
  2.0
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:35+00:00'
  input_hash: bcfe61e15e26adecba355c6215d5ea67887e8a09cb15b61fe7d590f6ffb75ef5
---

# Introducing ChatGPT Images 2.5

OpenAI released ChatGPT Images 2.5, with sharper detail, more natural lighting and texture, better preservation of subjects from reference photos, editing of only specified parts, and consistency across multi-turn edits. The company reports generation latency is reduced by up to 50% versus Images 2.0. New ChatGPT features include Sketch hand-drawn references, templates, and shareable prompts; the API adds two models: GPT-Image-2.5 Flare (default, faster) and GPT-Image-2.5 Sunburst (longer generation, finer control).

## Practical use

Readers can learn the specific capability boundaries for reference-image transformation, precise editing, and multi-turn revision, plus how Sketch and templates work; developers can choose between Flare and Sunburst based on speed versus fine control.

## Evidence and limitations

The capability descriptions and latency figures are official company reports, and early customer feedback is included without supporting data. Safety mechanisms (prompt and image checks, C2PA metadata, invisible watermarks) are only outlined, with details deferred to the system card.

[Source](https://openai.com/index/introducing-chatgpt-images-2-5)
