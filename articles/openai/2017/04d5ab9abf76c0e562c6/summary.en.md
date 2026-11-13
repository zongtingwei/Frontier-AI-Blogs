---
article_id: 04d5ab9abf76c0e562c6
source_content_hash: 5d708537f1de435a442fe919745c35b127dfffcad09d7ab413488ce51497995e
source_summary_hash: 299eca7e9ca3abdecf9c650e5d722ff7c1469f6a13a81c0416832dc9a4c40a23
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We show that asymmetric inputs for training outperforms symmetric inputs
  by significant margins.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 3014fa2c7f514d371b3910e18ab7e961ddb92d7e8ac9175ba6eaacb7092dcf88
---

# Asymmetric Actor-Critic: Training Visual Robot Policies with Full Simulation State

The report proposes an asymmetric actor-critic in which the critic receives the full simulation state, goal state, and action during training, while the policy receives only current and goal images and requires no full state at deployment; the implementation builds on DDPG, combines hindsight experience replay for sparse rewards with an auxiliary bottleneck layer that predicts the full state to improve training efficiency. Comparisons of symmetric inputs, asymmetric inputs, and DAgger imitation learning in Particle, Reacher, and Fetch Pick simulations report better final performance for the asymmetric method, faster initial learning but earlier saturation for imitation learning, and improved learning speed or stability with the bottleneck, with curves showing variation across five random seeds. With texture, lighting, camera, and depth randomization, simulation-only training produced policies that succeeded in all five real Fetch-arm trials for each of three tasks—picking, forward pushing, and moving a block—whereas all three tasks failed when all randomization was removed; however, the small real-world sample and preprocessing such as depth-hole filling and recoloring parts of the robot prevent direct generalization to arbitrary objects or scenes.

## Practical use

The work provides an experimental-design reference for visual robot learning that uses full state available during training for value estimation and combines it with replay for sparse rewards. Randomization ablations help identify conditions important for simulation-to-real transfer.

## Evidence and limitations

Each real-world task was tested only five times, while simulated Fetch Pick fixes gripper rotation and starts half of training episodes with the block already grasped. Real-world evaluation uses a specific arm, camera, and block, mainly with simulated goal images, and does not establish reliability in complex open environments.

[Source](https://arxiv.org/pdf/1710.06542)
