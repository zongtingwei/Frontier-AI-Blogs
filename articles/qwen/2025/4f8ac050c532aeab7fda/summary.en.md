---
article_id: 4f8ac050c532aeab7fda
source_content_hash: 44874a24318ee53876e52970fdba3f260dfe4e37c1bb60a523454c45c34c24a5
source_summary_hash: f1dd22214713d1d83c2fd95b695395fedd3c47376ae35e89bb3ecad7174a23e8
generated_at: '2026-12-19T06:55:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Across 36 audio and audio-visual benchmarks, Qwen3-Omni achieves open-source
  state-of-the-art (SOTA) on 32 benchmarks
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:56:36+00:00'
  input_hash: 68fe7722980dabe82cc3027fb6d01e438a744904a62f756f347d133ac426b2fa
---

# Qwen3-Omni Technical Report: End-to-End Multimodal Model Without Modality Degradation

The report introduces Qwen3-Omni-30B-A3B, an end-to-end multimodal model built on a Thinker–Talker MoE architecture that jointly handles text, images, audio, and video while streaming text and speech output. Key upgrades include an AuT audio encoder (~0.6B parameters, 12.5Hz token rate) trained from scratch on 20 million hours of supervised audio, multi-codebook autoregressive generation in the Talker with an MTP module and a lightweight causal ConvNet replacing the DiT vocoder, and TM-RoPE multimodal positional encoding. Pretraining spans three stages (encoder alignment, a general stage of ~2 trillion tokens, and a 32,768 long-context stage), followed by SFT, strong-to-weak distillation, and GSPO reinforcement learning. Evaluations show open-source SOTA on 32 of 36 audio and audio-visual benchmarks and overall SOTA on 22, supporting 119 text languages, 19 speech input and 10 speech output languages, up to 40 minutes of audio understanding, and 234ms cold-start end-to-end first-packet latency (rising to 1172ms at 6 concurrent requests). Controlled comparison experiments indicate that mixing multimodal data early in text pretraining achieves no degradation across modalities and even mutual gains.

## Practical use

Shows how unified multimodal training avoids modality degradation, useful when designing multimodal architectures (audio encoders, streaming speech generation, positional encodings) and real-time voice interaction systems; the appendix audio captioner case offers qualitative reference for audio captioning tasks.

## Evidence and limitations

Results are self-reported by the Qwen team using scripted comparisons on public benchmarks without third-party replication; the Thinking variant underperforms the Instruct variant on perceptual tasks like ASR and music understanding, long video understanding suffers from positional extrapolation and context-length limits, first-packet latency is theoretical and rises sharply under concurrency, and the no-degradation conclusion is validated only at the single 30B-A3B scale. Model capabilities reflect the state at report publication.

[Source](https://arxiv.org/pdf/2509.17765)
