# Google DeepMind and Singapore Government collaborate to build fine-tuned AI model for scam detection

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-14

Google DeepMind partnered with GovTech Singapore under a national AI cooperation framework to fine-tune a lightweight Gemma model with local scam conversation data, producing a privacy-preserving on-device scam detection model. The model processes conversations on-device and alerts users in real time when it detects manipulative tactics, using a two-stage pipeline: a lightweight classifier first screens messages, then the fine-tuned Gemma analyzes larger conversation segments to confirm or dismiss threats. Fine-tuning was done in a GovTech-managed GCP environment using anonymized scam report data without citizens' personal information; the model accesses on-device conversations only with user consent, and neither the government nor Google can retrieve the conversation content.

## Practical use

Offers a reference for on-device AI anti-scam design and governance, including the two-stage pipeline's energy trade-offs, the privacy advantages of on-device deployment over cloud scanning, and development practices such as Sovereign Sandbox and synthetic conversation stress testing—useful for modeling government–model provider collaboration in public safety.

## Evidence and limitations

The blog is an official self-description; deployment is still being rolled out in phases, with no effectiveness data or false positive rates disclosed. The Anti-Scam Pango app was in open Android beta at the time, so real-world interception performance awaits test results.

[Source](https://deepmind.google/blog/on-device-ai-scam-detection-mddi)
