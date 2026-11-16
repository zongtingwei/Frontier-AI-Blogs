---
article_id: b76b11a1199f73b7027f
source_content_hash: 2ead60e5272ca9a1dc720cb9a72bd5ea6daae36cb49d1a06a8fc63344b84a5db
source_summary_hash: 3ece997dba704b566f02a32dd1ab27ce2f1f6504aa15830709a0194d9fe8afec
generated_at: '2026-11-16T07:28:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we've fine-tuned a privacy-preserving, on-device scam detection model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:35+00:00'
  input_hash: fcb61df4adbd3a00d39ae05b39fe34a4496debb218c17bff2de9983df70fd5c3
---

# Google DeepMind and Singapore Government collaborate to build fine-tuned AI model for scam detection

Google DeepMind partnered with GovTech Singapore under a national AI cooperation framework to fine-tune a lightweight Gemma model with local scam conversation data, producing a privacy-preserving on-device scam detection model. The model processes conversations on-device and alerts users in real time when it detects manipulative tactics, using a two-stage pipeline: a lightweight classifier first screens messages, then the fine-tuned Gemma analyzes larger conversation segments to confirm or dismiss threats. Fine-tuning was done in a GovTech-managed GCP environment using anonymized scam report data without citizens' personal information; the model accesses on-device conversations only with user consent, and neither the government nor Google can retrieve the conversation content.

## Practical use

Offers a reference for on-device AI anti-scam design and governance, including the two-stage pipeline's energy trade-offs, the privacy advantages of on-device deployment over cloud scanning, and development practices such as Sovereign Sandbox and synthetic conversation stress testing—useful for modeling government–model provider collaboration in public safety.

## Evidence and limitations

The blog is an official self-description; deployment is still being rolled out in phases, with no effectiveness data or false positive rates disclosed. The Anti-Scam Pango app was in open Android beta at the time, so real-world interception performance awaits test results.

[Source](https://deepmind.google/blog/on-device-ai-scam-detection-mddi)
