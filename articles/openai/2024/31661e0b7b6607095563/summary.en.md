---
article_id: 31661e0b7b6607095563
source_content_hash: 57363f4b5ad399ee8028e009b0703131267f95ebc22ed36cbc9537f3d401d6ed
source_summary_hash: a50b87e45c206543001a3f9109c0f0d419a9f6d2ee772b4b5ae10ec5d69121c3
generated_at: '2026-11-13T10:56:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Automatically produce one full fine-tuned model checkpoint during each
  training epoch
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:10+00:00'
  input_hash: 3728e9472259ccd4c9384069d4171a8a566f9354b33743849970d82b19229b26
---

# Introducing improvements to the fine-tuning API and expanding our custom models program

OpenAI announced per-epoch checkpoints, a side-by-side comparison UI, full validation set metrics, third-party integrations, and console configuration for the fine-tuning API, distinguishing self-serve fine-tuning, assisted fine-tuning, and deeply customized training. Case studies from Indeed, SK Telecom, and Harvey illustrate company-reported gains in cost, task quality, and domain knowledge. A May 2026 update added to the page notes the fine-tuning platform is being phased out: new users can no longer access it, and existing fine-tuned models can run inference until their base models are retired.

## Practical use

Useful as a reference for comparing levels of model customization, and as a reminder that projects should plan for training data, human evaluation, checkpoint selection, and service lifecycle together.

## Evidence and limitations

Case metrics come from OpenAI and partner companies with differing tasks and evaluation criteria, so they cannot be directly compared across cases. The original feature announcement does not reflect current service availability.

[Source](https://openai.com/index/introducing-improvements-to-the-fine-tuning-api-and-expanding-our-custom-models-program)
