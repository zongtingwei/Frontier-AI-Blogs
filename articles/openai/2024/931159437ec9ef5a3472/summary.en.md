---
article_id: 931159437ec9ef5a3472
source_content_hash: 2dba169620af457d691d8a0e17ec1ddf4a549d539332f2dbc4c1a18842b614a6
source_summary_hash: aaa47dfcdedc2966f0100f774c73dfe69c1c90ad9e1938ccc38460c90b4aed43
generated_at: '2026-12-17T05:41:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: generating human-like audio from just text and 15-seconds of sample
  speech
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:38+00:00'
  input_hash: 61d571b63c1c457100138ceeb76207d9e7cf0e4338b26ba10d99822bbd749723
---

# Expanding on how Voice Engine works and our safety research

The post explains Voice Engine's technical basis: a text-to-speech model that generates human-like audio from just text and a 15-second speech sample, without speaker-specific fine-tuning, using a diffusion process that gradually denoises random noise. Developed in late 2022, it powered ChatGPT's voice mode in September 2023, drove six preset voices in the TTS API in November 2023, and was previewed to a small number of trusted partners for custom voices in March 2024. Safety measures include usage policies barring impersonation without consent (requiring explicit permission from the original speaker and disclosure to listeners), plus watermarking and proactive monitoring.

## Practical use

Explains the generation mechanism (15-second sample plus text, diffusion denoising, no fine-tuning), the official deployment timeline (ChatGPT Voice Mode, TTS API, partner pilot), and the safety constraints in place at the time, useful for assessing synthetic voice applications and risks.

## Evidence and limitations

Voice Engine was not broadly available at the time; custom voice was only previewed to a small set of trusted partners. Safety measures and watermarking are company-reported with no independent verification, and GPT-4o-related risks and mitigations were only said to be covered in a later system card.

[Source](https://openai.com/index/expanding-on-how-voice-engine-works-and-our-safety-research)
