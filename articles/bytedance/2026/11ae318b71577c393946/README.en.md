# Introducing Seed Full-Duplex Speech LLM: Attentive Listening, Robust Interference Suppression, Enabling More Natural Interaction

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-09

ByteDance Seed announced Seeduplex on April 9, 2026, a natively full-duplex speech LLM that can speak while listening. Unlike the previous half-duplex architecture, it continuously receives user audio and jointly uses speech and semantic features to judge conversation state; the company reports halved false response and false interruption rates in complex scenarios, roughly 250ms lower endpoint latency, a 40% drop in premature responses, and endpoint/dialogue-fluency MOS improvements of 8% and 12%. To support deployment in the Doubao App, the team optimized model architecture, speech-data pretraining and multi-task post-training, inference performance (speculative decoding and quantization), and high-concurrency stability; large-scale A/B testing showed overall call satisfaction up 8.34 percentage points.

## Practical use

Useful for understanding the technical differences between full-duplex and half-duplex voice interaction and the official metrics (false responses, interruption handling, endpoint detection, latency), as reference for voice interaction design, and for the engineering optimizations needed to go from demo to large-scale deployment.

## Evidence and limitations

The performance figures are company-reported and partly subjective evaluation results, compared against the company's own previous half-duplex model and anonymized industry products, with evaluation details not fully disclosed. Per the April 9, 2026 announcement, the model was fully launched in the Doubao App at that time, but this historical announcement does not prove it remains available; the company also acknowledged overall conversational fluency still lags real human dialogue.

[Source](https://seed.bytedance.com/en/blog/introducing-seed-full-duplex-speech-llm-attentive-listening-robust-interference-suppression-enabling-more-natural-interaction)
