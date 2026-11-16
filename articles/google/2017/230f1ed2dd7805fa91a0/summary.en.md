---
article_id: 230f1ed2dd7805fa91a0
source_content_hash: 85e63c14f976ad6f9e7dd0e9f0164e0829525f263b7e0077c9ece8e2b4a8515e
source_summary_hash: 126ac93b0b0f503b598cd14f1eae78fc61f421f1055870abd26d446d10f16cf8
generated_at: '2026-11-16T15:58:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: is capable of generating high-fidelity speech samples at more than
  20 times faster than real-time
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:58:10+00:00'
  input_hash: c95b19cfbf65a67c4b6f138df2f86135fcfd1908336296710ac6979bef6c1527
---

# Parallel WaveNet: Fast High-Fidelity Speech Synthesis

This technical report proposes Parallel WaveNet: a trained autoregressive WaveNet serves as a teacher, and a newly proposed Probability Density Distillation objective (based on KL divergence with an entropy term to prevent mode collapse) trains a feedforward IAF student network that can sample fully in parallel. The student is additionally trained with power loss, perceptual loss, and contrastive loss. To improve fidelity, the report upgrades audio from 16kHz 8-bit µ-law to 24kHz 16-bit PCM, modeled with a discretized logistic mixture distribution. On an NVIDIA P100 GPU, the distilled model samples at over 500,000 timesteps/second (batch size 1) versus 172 timesteps/second for the autoregressive model—a three-orders-of-magnitude speedup. In subjective evaluation, distilled WaveNet scored MOS 4.41±0.08, showing no significant difference from autoregressive WaveNet (4.41±0.07) and significantly outperforming a concatenative synthesis baseline (4.19±0.1); the multi-speaker model outperformed both parametric and concatenative baselines across 4 English and 1 Japanese speakers. Ablations showed a single-flow model scored MOS 4.21, rising to 4.41 with multiple flows; perceptual loss brought small gains, and contrastive loss mainly reduced perceived noise. The report states the system was at that time deployed in Google Assistant, serving multiple English and Japanese voices in real time.

## Practical use

Useful for understanding how to distill a slow autoregressive generative model into a parallelizable feedforward network. Its distillation loss design (with the entropy term) and auxiliary loss combination directly inform similar acceleration approaches, and the ablations clarify the role of each loss term.

## Evidence and limitations

Evaluation reflects the specific implementation and hardware of the 2017 report (TensorFlow/XLA, P100), so the speed figures depend on that configuration. The MOS scores come from subjective ratings with a limited set of speakers and test material, so the claimed 'no significant difference' in distilled quality holds only under those conditions; the production deployment is the report's own statement at the time, not necessarily the current state.

[Source](https://arxiv.org/pdf/1711.10433)
