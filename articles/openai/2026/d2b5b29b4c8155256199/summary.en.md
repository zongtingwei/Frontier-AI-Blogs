---
article_id: d2b5b29b4c8155256199
source_content_hash: 91dc0cf3205f8c3b17e515852671e9211dbea88371e821257962cab3d372747a
source_summary_hash: 1886229b951c8c0ec47d35923c5a4c18467688e293450f4b3c03088f3583c9f3
generated_at: '2026-12-09T00:50:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: adds an invisible statistical signal to the model’s word choices
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:50:54+00:00'
  input_hash: 7923bbf99de9b2494d8a8eb15486f9536275a4c79ac9d696a00e10997456e459
---

# Our approach to EU text provenance rules

OpenAI introduces textGrain, a text watermarking scheme to comply with the EU AI Act's requirement for machine-readable marking of generated text. It embeds an invisible statistical signal in the model's word choices, letting a detector judge whether text carries an OpenAI watermark. The rollout is phased: API customers can opt in to enable watermarking, qualifying text outputs from ChatGPT and Codex within the EU are gradually watermarked, and the detector will initially only be available to approved researchers and expert institutions. Evaluations show minimal impact on model capability, but detection reliability is limited.

## Practical use

Shows the practical limits of text watermarking with concrete figures: at a target 1% false positive rate, detection is about 80% for 200-token passages and about 95% for 400 tokens, notably lower for math-heavy text; replacing 10% of synonyms drops detection from roughly 92% to 66%, and 25% drops it to 17%. Useful for assessing the reliability and appropriate use cases of watermark detection.

## Evidence and limitations

Text watermarking is an early-stage technology with false positives and false negatives: short texts and vocabulary-constrained content like math are hard to detect, and paraphrasing or translation weakens the signal. Watermarks cannot measure human contribution, establish ownership or liability, identify users, or verify content authenticity, and failure to detect a watermark does not prove human authorship. The detector is not initially open to the public, and evaluation data is based on the ELI5 dataset and self-reported results.

[Source](https://openai.com/index/eu-text-provenance)
