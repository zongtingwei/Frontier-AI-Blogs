---
article_id: 8460e613f277c420dc0c
source_content_hash: b4a7275b868e041feafb0446da15105808f0878a222d79b84e0ebc67fda9f898
source_summary_hash: 68198961cd72cfff9a5d275a5ab84adfaaa0351eced397b880a0d3a3c8b4d0c2
generated_at: '2026-11-16T15:50:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our approach outperforms policies learned from demonstrations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 3138b09d29b22e763b06b9d67e03859e9c28dfdcc93e94d4b37a0a12810afcd7
---

# DemoStart: Demonstration-led auto-curriculum applied to sim-to-real with multi-fingered robots

DemoStart is an auto-curriculum reinforcement learning method that uses a small number of simulated demonstrations to generate starting states of varying difficulty. It combines zero-variance filtering (training only on starting states that sometimes succeed and sometimes fail) with a bias toward early demonstration states, training a privileged-observation teacher policy with MPO under sparse rewards, then distills it via behavior cloning into a student policy using only RGB images and proprioception, achieving zero-shot sim-to-real transfer through domain randomization and photorealistic rendering. Experiments used a Kuka LBR iiwa 14 arm with a three-finger DEX-EE Hand (12 DoF) and an 18-dimensional action space; all five simulated tasks (plug lifting, plug insertion, cube reorientation, nut-threading, screwdriver-to-cup) exceeded 98% success, and real-robot transfer achieved 97% plug lifting, 97% cube reorientation, and 64% plug insertion, outperforming SAC-X distillation and behavior cloning from real-robot teleoperation demonstrations (insertion only 1% and 2% respectively). Compared to learning directly from demonstrations, it requires two orders of magnitude fewer demonstrations (20 in simulation, about half an hour of collection, versus 2753 for the real-robot baseline, about 27 hours).

## Practical use

Useful for understanding how to train high-DoF dexterous manipulation policies with very few demonstrations and only sparse binary rewards, then transfer them zero-shot to real robots. The three-mechanism design, ablations (camera count, photorealistic rendering, observation representation effects on real-robot performance), and failure-mode analysis offer direct reference for building sim-to-real pipelines and demonstration collection schemes.

## Evidence and limitations

Results are based on a specific platform (Kuka iiwa 14 + DEX-EE three-finger hand) and five tasks with partially fixed object positions; generalization was not systematically evaluated. Plug insertion zero-shot success was only 64%, real-robot solving time was notably longer than simulation, ZVF may misjudge valuable starting states in highly stochastic environments, and it discards much data with sparse rewards, making it more computationally costly than dense-reward methods; success rates are self-reported with only 100 episodes per real-robot task.

[Source](https://arxiv.org/pdf/2409.06613)
