---
article_id: b658d3f9fbdc15ba9273
source_content_hash: e82336bba924ad39fb5544cdc629460b64c1def3fe2541129e4cbb5d0331e0b7
source_summary_hash: fc0fdd704c96da0d3a0e3ad110105d911a02433038e36f8017f298e7202497c5
generated_at: '2026-12-16T16:48:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: simultaneously achieves 97.9% on LIBERO, 73.7% on Simpler-WidowX, 86.1/87.2%
  on RoboTwin-Easy/Hard
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T16:49:35+00:00'
  input_hash: ecf6b0e4a8f4931efa538c4bb9aa62a573bf8fbdde45d2f438bdb8ab87356574
---

# Qwen-VLA: Unifying Vision-Language-Action Modeling across Tasks, Environments, and Robot Embodiments

Qwen-VLA is a unified embodied foundation model built on a Qwen3.5-4B vision-language backbone plus a ~1.15B DiT flow-matching action expert, unifying manipulation, navigation, egocentric human action, and trajectory prediction. It supports multiple robots via embodiment-aware prompt conditioning and a four-stage pipeline (T2A pretraining, CPT, SFT, and PPO RL only in SimplerEnv), with a pretraining mix of 74.2% robot manipulation trajectories including 10,000+ hours public real-robot data, 1,000+ hours proprietary, and 8M+ synthetic trajectories. Reported results include 97.9% on LIBERO, 73.7% on Simpler-WidowX, 86.1/87.2% on RoboTwin-Easy/Hard, VLN scores of R2R OSR 69.0% and RxR SR 59.6%, 76.9% average OOD success on real ALOHA, and 26.6% zero-shot on DOMINO dynamic manipulation versus PUMA's 17.2%.

## Practical use

Provides a complete technical recipe for unified VLA models: the unified action-trajectory representation and channel masking, embodiment prompt templates, four-stage training motivations, log-probability approximation for PPO on flow-matching policies, data ratios, and ablations on T2A data composition (~20% synthetic + 80% real), full-sequence prediction, Sigmoid-Normal timestep distribution, training length, cross-embodiment projection (Zero-Padding default), and state conditioning. Also shows vision-language co-training gains (+4.9 pp RoboCasa-GR1, +4.6 pp RoboTwin-2.0) and that RL gains are concentrated in the RL training environment.

## Evidence and limitations

Main results come from simulation benchmarks; real-robot validation is limited to the ALOHA platform with six task types. RL was run in a single simulated environment with small transfer gains, DOMINO is zero-shot with low absolute success (26.6%), and the authors note embodiment data remains small-scale, possible slight regressions on pure VL and navigation evaluations, and that long-horizon real-world deployment remains open. All figures are self-reported benchmark scores, not general physical-world performance.

[Source](https://arxiv.org/pdf/2605.30280)
