---
article_id: 2ef619bdd5bd429418f2
source_content_hash: 6ffe8a1126db62b1dcd88a3c8f7bd3bd1e75ad2ae525c68ca34ac83ea7ccabd8
source_summary_hash: 36556b03e59928a32ac61e6a58d88c508baafa2798ea0b688fabdd946e7a9be8
generated_at: '2026-12-09T01:07:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: ADR automatically generates a distribution over randomized environments
  of ever-increasing difficulty
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T01:08:28+00:00'
  input_hash: b811f5634a693f2badbbbb50253dc0ba0702c562a2053a61afb3906158618009
---

# OpenAI Technical Report: Solving Rubik's Cube with a Robot Hand via Automatic Domain Randomization (ADR)

OpenAI used a single Shadow Dexterous Hand to solve Rubik's Cube and perform block reorientation on real hardware, with all training data from simulation (MuJoCo physics plus ORRB rendering). The core method is Automatic Domain Randomization (ADR), which automatically expands the randomized environment distribution based on model performance; the policy is PPO with an LSTM, and the vision state estimator is a ResNet50 over three camera images. The cube simulation model has 66 degrees of freedom; training used 64 V100 GPUs and 920 32-core workers, accumulating roughly 13,000 years of experience. As ADR entropy rose from -0.881 to 0.393 npd, real-robot average successes on the block task rose from 1.4 to 32.0; the best cube policy averaged 26.8 completions on a fixed fair scramble set (43 successes total over 26 face rotations + 17 flips), with 60% success on 50% of sequences and 20% on full sequences. Perturbation experiments (LSTM state resets, dynamics resampling, broken joints) and predicting latent parameters like cube size and gravity from LSTM states (some above 80% accuracy) support the authors' claim of emergent test-time meta-learning.

## Practical use

Useful for understanding curriculum-style automatic domain randomization for sim2real transfer: ADR pseudocode, a randomization parameter list (physics, latency, observation noise, rendering, etc.), distributed implementation, and a vision decomposition scheme (active axis / mod pi/2 angles / top-face angle) are reusable in manipulation research; ablation data (real-robot pose error of 128.83 degrees without DR vs 7.81 degrees with the full model) supports arguments for domain randomization's necessity.

## Evidence and limitations

Results are from the 2019 Shadow Hand platform with only 10 real-robot trials per evaluation, so samples are limited; most experiments used a modified Giiker sensor cube to read face angles, while the pure-vision approach had 0% success and relied on removing the center sticker to break symmetry. The solve sequence came from a Kociemba solver (the report only addresses perception and control); the meta-learning claim is emergent simulation evidence plus author interpretation, not generalizable to other robots or tasks, and the authors note the cube dynamics were not precisely calibrated, relying on ADR to close the gap.

[Source](https://arxiv.org/pdf/1910.07113)
