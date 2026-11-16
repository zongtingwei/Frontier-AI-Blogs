---
article_id: e9a194686567e1779632
source_content_hash: 8a31007f43d044b39e927832af4743747a5f2f98719496f3f76ca4d19495776d
source_summary_hash: 28f8b9c2a95d7679898608c8ed1029a09204554153f0bf19708c1d33c48998d4
generated_at: '2026-11-16T15:51:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'frontier performance in long-horizon agentic

  workflows across complex knowledge work, engineering, cybersecurity and scientific

  reasoning'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 8d90aa7dd1084a0fd94aa6417d02619353e7b048c55d2d3b0a40712fd4dcaf94
---

# Gemini 4 Carbon Model Card

This is Google DeepMind's November 2026 model card for Gemini 4 Carbon, a model built on Gemini 4 Argon and aimed at long-horizon agentic tasks in complex knowledge work, engineering, cybersecurity, and scientific reasoning. It supports text, image, audio, and video input with a combined input-plus-output context window of up to 1M tokens, text output, and configurable thinking levels to balance quality, latency, and cost. The card covers distribution channels (including Gemini App, Gemini API, Google AI Studio, Gemini for business, Google Antigravity, Google AI Mode, and the Fairwind Program for vetted cybersecurity defenders), evaluations through October 2026 across agentic coding, computer use, knowledge work, science and math, multimodal, long-context, and cybersecurity tasks, and safety results: internal automated safety evaluations versus Gemini 4 Argon showed +3.50 points text safety, +3.55 points multilingual safety, -1.00 points image-to-text safety, and 0.10-point changes each in tone and over-refusal; human red-teaming by experts independent of the development team found no severe issues with child safety meeting launch thresholds. Risk mitigation includes pretraining data filtering, post-training alignment, system-level filtering, and usage monitoring, plus strengthened Frontier Safety protections against CBRN and cybersecurity misuse.

## Practical use

Useful for understanding the model's capability positioning, distribution channels, context window specs, intended use cases (e.g., multi-step coding and debugging, scientific research, cybersecurity defense), and known limitations and safety evaluation data, informing model selection and usage terms.

## Evidence and limitations

Architecture, training data, hardware, and software details defer to the Gemini 4 Argon model card, and no concrete benchmark score tables are included; safety results are automated evaluations rather than human or red-team scores and are not directly comparable to earlier model cards. Knowledge cutoff is March 2026, and the report notes known limitations such as hallucination, jailbreak resistance, and timeouts.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf)
