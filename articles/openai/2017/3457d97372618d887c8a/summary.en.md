---
article_id: 3457d97372618d887c8a
source_content_hash: 892f8ba18c373e8f8f5111e9d92d1c69c0d008056fa2889b32a69abdc93108ae
source_summary_hash: bb20b74421dbfe47fe53fc5af8a3a065dce0c4d209219200f72b7c28cb86a317
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We see that policies trained with A3C, TRPO, and DQN are all susceptible
  to adversarial inputs.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: b6e45a0ac2084fdd686f1e9ce77bb4eb642c27248fea717e219f482f056406f0
---

# Evaluating Adversarial Perturbations and Cross-Model Transfer in Neural Reinforcement Learning Policies

The report studies the vulnerability of trained reinforcement learning policies to input perturbations at inference, comparing DQN, TRPO, and A3C on four Atari games using FGSM under three norm constraints in white-box settings with target-network access and black-box settings relying on transfer from independently trained policies. For each game–algorithm combination, up to three better-performing policies are selected from five random initializations, and each return result averages undiscounted cumulative reward over ten trajectories; all three algorithms degrade substantially under small perturbations, with mean return falling by at least 50% in many white-box settings and DQN more vulnerable than the other two algorithms in several games. Perturbations transfer across random initializations, training trajectories, and training algorithms, generally weakening as target information decreases but still causing substantial cross-algorithm performance losses in most games; adversarial training and inference-time input detection are proposed as future defenses, while the evidence remains confined to game simulators and validates neither physical attacks nor these defenses.

## Practical use

The work provides a framework for reinforcement learning robustness evaluation that compares cumulative returns, training algorithms, and cross-model transfer. It encourages checking whether strong normal-task scores conceal input sensitivity and explicitly stating what evaluators know about the environment and target model.

## Evidence and limitations

Black-box evaluation still assumes access to the training environment, rather than a completely unknown environment, and the specific feedforward networks, four games, and small set of selected policies do not establish a safety ranking for all reinforcement learning algorithms. Risks to real robots or autonomous driving are extrapolations discussed by the authors, and the defenses remain research suggestions.

[Source](https://arxiv.org/pdf/1702.02284)
