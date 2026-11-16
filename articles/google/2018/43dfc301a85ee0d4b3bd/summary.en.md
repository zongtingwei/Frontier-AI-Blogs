---
article_id: 43dfc301a85ee0d4b3bd
source_content_hash: 24d7d836a676ec00e1d7bc978adbe2f2a8724031168f6e4813e804e10b008408
source_summary_hash: 567565df793acee58110ff426b631577e51ac3be7fe068dcb8aa1666ee6365fb
generated_at: '2026-11-16T15:50:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We propose Scheduled Auxiliary Control (SAC-
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: 80e42e2d5419686deec289b34ac84733617125ff502c49544df6853f3fcf26b8
---

# SAC-X: Scheduled Auxiliary Control for Solving Sparse-Reward Robotic Manipulation Tasks

The paper proposes Scheduled Auxiliary Control (SAC-X), a reinforcement learning method for sparse-reward tasks. The agent simultaneously learns a set of auxiliary tasks (intentions) defined from its own sensations (proprioception, touch, object positions in images) via off-policy RL, while a high-level scheduler selects which intention to execute within each episode (180 steps per intention, 360-step episodes) to actively explore and trigger the external sparse reward. Policy evaluation uses Retrace, the scheduler is a Boltzmann policy based on Monte Carlo return estimates over the last 50 trajectories (SAC-Q), with a uniform random variant (SAC-U). Experiments use a Kinova Jaco arm: in simulation, SAC-U and SAC-Q reliably learn stacking two blocks (~5000 episodes per actor), including from raw pixels, while DDPG fails entirely and the IUA variant is slower and less stable; a 'banana' stacking task shows larger advantages for the learned scheduler; in a cleanup task with 4 external and 15 auxiliary tasks, only SAC-Q solves the hardest 'put all objects in the box' task, while SAC-U only places single blocks. On a real robot using 4-DOF Cartesian velocity plus finger control, SAC-Q learns lifting a block after ~1200 episodes and ~10 hours, achieving 100% success across ~50 test trials, and also learns a bring task.

## Practical use

Provides a design reference for sparse-reward RL without manual reward shaping or demonstrations: simple computable sensory auxiliary rewards plus scheduling drive exploration. The auxiliary reward definitions, architecture (shared 200-unit layers with intention gating), Retrace evaluation, and distributed off-policy implementation can be directly borrowed for manipulation or other long-horizon sparse-reward tasks.

## Evidence and limitations

Main results come from MuJoCo simulation with a Kinova Jaco arm using 36 actors and 36 learners, trading data efficiency for wall-clock time. Real-robot experiments cover only lifting and bring tasks, with a Cartesian controller and adjusted auxiliary rewards (e.g., a distance shaping term), not fully matching the simulation setup; baselines (DDPG, IUA, SAC-U) were contemporary methods, so conclusions are limited to the tested conditions.

[Source](https://arxiv.org/pdf/1802.10567)
