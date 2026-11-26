# Gemini 4 Neon Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/7d13a20db583ee82b070212c2b1fee4cf117466109cdd0d8f025066e44dfb4c5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-18

The report describes Gemini 4 Neon, a model adapted from Gemini 4 Carbon for complex coding, analytical reasoning, and production-grade enterprise workflows, positioned between Carbon (long-cycle complex projects) and Hydrogen (fast everyday execution), aimed at faster, cheaper frontier-level reasoning in high-frequency complex workflows. It supports text, image, audio, and video input with up to 1M total input/output token context, 64K default synchronous output extendable to 1M via background long decoding, and is distributed through the Gemini app, Gemini API, Google AI Studio, Gemini for business, and Google Antigravity with access varying by channel and subscription tier. Automated safety evaluations versus Hydrogen show 0.00pp text safety difference, -0.40pp multilingual safety, +1.90pp image-to-text safety, +1.25pp refusal tone, and -3.00pp unnecessary refusals (lower is better); under the Frontier Safety Framework (April 2026), MCC evaluations show a general capability increase over Gemini 4 Argon but below the MCC threshold, so T/CCL determinations for CBRN, cyber, harmful manipulation, and loss-of-control risk domains carry over from Argon. Knowledge cutoff is March 2026.

## Practical use

Useful for understanding the model's adaptation source, context and output specifications, distribution channels, automated safety evaluation comparisons, and the post-MCC risk determinations and mitigations (pre-training data filtering, post-training alignment, system-level safety filtering, CBRN and cyber enhanced protections). Suitable for enterprise selection or compliance review of official boundary information.

## Evidence and limitations

The report provides no concrete benchmark score tables, only noting results as of November 2026 and pointing to external evaluation methodology pages; all safety evaluations are automated rather than human assessment or red-teaming; training data, architecture, hardware, and software details defer to the Carbon model card. MCC evaluation used Argon as reference without a full critical capability evaluation suite, and the model may hallucinate and have outdated knowledge in some domains.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf)
