# Our approach to EU text provenance rules

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-05

OpenAI describes textGrain, a text watermarking scheme introduced in response to the EU AI Act's requirement that generated text be machine-detectable. The technique embeds an invisible statistical signal in the model's word choices, letting a detector judge whether text carries an OpenAI watermark. Eligible text outputs from ChatGPT and Codex within the EU will be watermarked, API customers worldwide can enable watermarking on selected models, and the detector will initially be available only to approved researchers and expert institutions. Official evaluations show minimal impact on benchmark performance, but detection rates drop notably for short texts and tightly constrained content like math; substituting 10% synonyms cut detection of a 400-token passage from about 92% to 66%.

## Practical use

Helps readers understand the practical limits of text watermarking: detection rates by text length and topic, how much editing weakens the watermark, and the stated limits that a watermark cannot prove human authorship, user identity, or content accuracy—useful for assessing where AI text provenance schemes apply.

## Evidence and limitations

Detection and edit-robustness figures come from OpenAI's own evaluations on the ELI5 dataset. A detected watermark only indicates text was generated or processed by an OpenAI system—it cannot measure human contribution, establish attribution, or verify accuracy—and failure to detect does not mean the text was human-written; a textGrain technical report was planned for later release with open sourcing.

[Source](https://openai.com/index/eu-text-provenance)
