---
article_id: 11ae318b71577c393946
source_content_hash: 72e6d90338bfcd2caec2aa4d4b85aee8400f791e31572578ade36f97998af3c9
source_summary_hash: b51771f83c696fade7331e34d298cdeb33d0a708865bfa18c5a72d60659a902f
generated_at: '2026-11-16T07:28:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: false response rate and false interruption rate have been reduced by
  half
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:38+00:00'
  input_hash: 356db7c1cc3dec7c3950ee98c8b7303f48a52a412de5c33876d99e88806eff52
---

# Introducing Seed Full-Duplex Speech LLM: Attentive Listening, Robust Interference Suppression, Enabling More Natural Interaction

ByteDance Seed announced Seeduplex on April 9, 2026, a natively full-duplex speech LLM that can speak while listening. Unlike the previous half-duplex architecture, it continuously receives user audio and jointly uses speech and semantic features to judge conversation state; the company reports halved false response and false interruption rates in complex scenarios, roughly 250ms lower endpoint latency, a 40% drop in premature responses, and endpoint/dialogue-fluency MOS improvements of 8% and 12%. To support deployment in the Doubao App, the team optimized model architecture, speech-data pretraining and multi-task post-training, inference performance (speculative decoding and quantization), and high-concurrency stability; large-scale A/B testing showed overall call satisfaction up 8.34 percentage points.

## Practical use

Useful for understanding the technical differences between full-duplex and half-duplex voice interaction and the official metrics (false responses, interruption handling, endpoint detection, latency), as reference for voice interaction design, and for the engineering optimizations needed to go from demo to large-scale deployment.

## Evidence and limitations

The performance figures are company-reported and partly subjective evaluation results, compared against the company's own previous half-duplex model and anonymized industry products, with evaluation details not fully disclosed. Per the April 9, 2026 announcement, the model was fully launched in the Doubao App at that time, but this historical announcement does not prove it remains available; the company also acknowledged overall conversational fluency still lags real human dialogue.

[Source](https://seed.bytedance.com/en/blog/introducing-seed-full-duplex-speech-llm-attentive-listening-robust-interference-suppression-enabling-more-natural-interaction)
