---
article_id: 93dc5dee213209423c58
source_content_hash: 235d1178525213ead5eb00eec8d6198aedfa44deab5ca5802a160c574ad015f8
source_summary_hash: 0cb5131dc9c8ab73a36a3b02973bfedbc6c85dc5ccbea357c453fa5bf48ec0e8
generated_at: '2026-11-26T01:47:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini 4 Neon showed an increase in general capability under our MCC
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-26T01:48:14+00:00'
  input_hash: 7dd28fc573f19c3ead67a0eb0be83a82af67e1e84b8724dd3e9edf1cf5136309
---

# Gemini 4 Neon Model Card

The report describes Gemini 4 Neon, a model adapted from Gemini 4 Carbon for complex coding, analytical reasoning, and production-grade enterprise workflows, positioned between Carbon (long-cycle complex projects) and Hydrogen (fast everyday execution), aimed at faster, cheaper frontier-level reasoning in high-frequency complex workflows. It supports text, image, audio, and video input with up to 1M total input/output token context, 64K default synchronous output extendable to 1M via background long decoding, and is distributed through the Gemini app, Gemini API, Google AI Studio, Gemini for business, and Google Antigravity with access varying by channel and subscription tier. Automated safety evaluations versus Hydrogen show 0.00pp text safety difference, -0.40pp multilingual safety, +1.90pp image-to-text safety, +1.25pp refusal tone, and -3.00pp unnecessary refusals (lower is better); under the Frontier Safety Framework (April 2026), MCC evaluations show a general capability increase over Gemini 4 Argon but below the MCC threshold, so T/CCL determinations for CBRN, cyber, harmful manipulation, and loss-of-control risk domains carry over from Argon. Knowledge cutoff is March 2026.

## Practical use

Useful for understanding the model's adaptation source, context and output specifications, distribution channels, automated safety evaluation comparisons, and the post-MCC risk determinations and mitigations (pre-training data filtering, post-training alignment, system-level safety filtering, CBRN and cyber enhanced protections). Suitable for enterprise selection or compliance review of official boundary information.

## Evidence and limitations

The report provides no concrete benchmark score tables, only noting results as of November 2026 and pointing to external evaluation methodology pages; all safety evaluations are automated rather than human assessment or red-teaming; training data, architecture, hardware, and software details defer to the Carbon model card. MCC evaluation used Argon as reference without a full critical capability evaluation suite, and the model may hallucinate and have outdated knowledge in some domains.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf)
