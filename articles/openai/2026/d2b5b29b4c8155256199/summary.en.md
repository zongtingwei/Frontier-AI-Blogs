---
article_id: d2b5b29b4c8155256199
source_content_hash: f5b0beecc557a4316f75df8880c799471e0de64c0d470da64797a9201bf6abc0
source_summary_hash: 519c2731bf2c14e3fdfd4e669e9bbc0228f7037d048e9a3e1b040a8790476cf8
generated_at: '2026-12-03T01:54:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: adds an invisible statistical signal to the model’s word choices
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:40+00:00'
  input_hash: f6533e2d3a70be28b11bc54b0978ebe14a9bafc5c9608aed52d739eed0a0576c
---

# Our approach to EU text provenance rules

OpenAI describes textGrain, a text watermarking scheme introduced in response to the EU AI Act's requirement that generated text be machine-detectable. The technique embeds an invisible statistical signal in the model's word choices, letting a detector judge whether text carries an OpenAI watermark. Eligible text outputs from ChatGPT and Codex within the EU will be watermarked, API customers worldwide can enable watermarking on selected models, and the detector will initially be available only to approved researchers and expert institutions. Official evaluations show minimal impact on benchmark performance, but detection rates drop notably for short texts and tightly constrained content like math; substituting 10% synonyms cut detection of a 400-token passage from about 92% to 66%.

## Practical use

Helps readers understand the practical limits of text watermarking: detection rates by text length and topic, how much editing weakens the watermark, and the stated limits that a watermark cannot prove human authorship, user identity, or content accuracy—useful for assessing where AI text provenance schemes apply.

## Evidence and limitations

Detection and edit-robustness figures come from OpenAI's own evaluations on the ELI5 dataset. A detected watermark only indicates text was generated or processed by an OpenAI system—it cannot measure human contribution, establish attribution, or verify accuracy—and failure to detect does not mean the text was human-written; a textGrain technical report was planned for later release with open sourcing.

[Source](https://openai.com/index/eu-text-provenance)
