# Our approach to EU text provenance rules

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-05

OpenAI introduces textGrain, a text watermarking scheme to comply with the EU AI Act's requirement for machine-readable marking of generated text. It embeds an invisible statistical signal in the model's word choices, letting a detector judge whether text carries an OpenAI watermark. The rollout is phased: API customers can opt in to enable watermarking, qualifying text outputs from ChatGPT and Codex within the EU are gradually watermarked, and the detector will initially only be available to approved researchers and expert institutions. Evaluations show minimal impact on model capability, but detection reliability is limited.

## Practical use

Shows the practical limits of text watermarking with concrete figures: at a target 1% false positive rate, detection is about 80% for 200-token passages and about 95% for 400 tokens, notably lower for math-heavy text; replacing 10% of synonyms drops detection from roughly 92% to 66%, and 25% drops it to 17%. Useful for assessing the reliability and appropriate use cases of watermark detection.

## Evidence and limitations

Text watermarking is an early-stage technology with false positives and false negatives: short texts and vocabulary-constrained content like math are hard to detect, and paraphrasing or translation weakens the signal. Watermarks cannot measure human contribution, establish ownership or liability, identify users, or verify content authenticity, and failure to detect a watermark does not prove human authorship. The detector is not initially open to the public, and evaluation data is based on the ELI5 dataset and self-reported results.

[Source](https://openai.com/index/eu-text-provenance)
