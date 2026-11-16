---
article_id: 8830c445afc4d6314a27
source_content_hash: 401413a60c55116df329170e46de6c7571d05ee06510d08c02a05f4a02938260
source_summary_hash: b35ff84d7b070578159e24c52b3bc8922b9ea0a48edeb4870322532181eee88c
generated_at: '2026-11-16T15:50:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We investigate the use of prior knowledge of human and animal movement
  to learn reusable locomotion
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:52+00:00'
  input_hash: 5aa0fc353ccd7ed8290c270b1d27e1739177e90f880b65cd7ca8fee2e5314813
---

# Imitate and Repurpose: Learning Reusable Robot Movement Skills From Human and Animal Behaviors

This technical report proposes training reusable locomotion skill modules for legged robots from human and animal MoCap data. The pipeline has four steps: retarget dog or human motion capture to the ANYmal B300 quadruped and OP3 humanoid; train imitation policies in MuJoCo with a hierarchical encoder-decoder (NPMP) framework, constraining latent actions with an AR(1) prior and KL regularization; freeze the low-level controller and train downstream task policies (steerable walking, ball dribbling) in its latent action space, with imitation-phase regularization β=0.3 and reuse-phase β=0.01; achieve zero-shot sim-to-real transfer via domain randomization and a learned actuator model. Zero-shot trajectory imitation on ANYmal achieved a maximum base deviation of 0.23m over a 30m path, with steerable walking and real-world dribbling successfully deployed; OP3 was validated mainly in simulation, with a notable sim-to-real gap. The reuse phase needs only a single task reward, with no extra gait shaping.

## Practical use

Demonstrates that low-level skill modules trained from MoCap data can replace complex reward engineering and serve as reusable components for multiple downstream tasks (imitation, steerable walking, object interaction), and provides full regularization coefficients, domain randomization parameters, and hyperparameter tables useful for hierarchical control and sim-to-real research in legged robots.

## Evidence and limitations

Results are as reported at the time: OP3's sim-to-real transfer quality is limited and its real-robot analysis incomplete; steerable walking did not learn foot-stuck reflexes, so the robot cannot move when its foot is caught; the MoCap dataset is small and mostly walking/turning, with high-speed command deviations attributable to insufficient running clips. The 'natural behavior' assessment is subjective, and there is no guarantee that biological motion is energy-optimal for a specific robot.

[Source](https://arxiv.org/pdf/2203.17138)
