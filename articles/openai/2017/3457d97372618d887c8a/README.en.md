# Evaluating Adversarial Perturbations and Cross-Model Transfer in Neural Reinforcement Learning Policies

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/020f43c7a196e1ea9bb967ea48b5a1010f99e616f0df041a64391b03edf228d7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-02-08

The report studies the vulnerability of trained reinforcement learning policies to input perturbations at inference, comparing DQN, TRPO, and A3C on four Atari games using FGSM under three norm constraints in white-box settings with target-network access and black-box settings relying on transfer from independently trained policies. For each game–algorithm combination, up to three better-performing policies are selected from five random initializations, and each return result averages undiscounted cumulative reward over ten trajectories; all three algorithms degrade substantially under small perturbations, with mean return falling by at least 50% in many white-box settings and DQN more vulnerable than the other two algorithms in several games. Perturbations transfer across random initializations, training trajectories, and training algorithms, generally weakening as target information decreases but still causing substantial cross-algorithm performance losses in most games; adversarial training and inference-time input detection are proposed as future defenses, while the evidence remains confined to game simulators and validates neither physical attacks nor these defenses.

## Practical use

The work provides a framework for reinforcement learning robustness evaluation that compares cumulative returns, training algorithms, and cross-model transfer. It encourages checking whether strong normal-task scores conceal input sensitivity and explicitly stating what evaluators know about the environment and target model.

## Evidence and limitations

Black-box evaluation still assumes access to the training environment, rather than a completely unknown environment, and the specific feedforward networks, four games, and small set of selected policies do not establish a safety ranking for all reinforcement learning algorithms. Risks to real robots or autonomous driving are extrapolations discussed by the authors, and the defenses remain research suggestions.

[Source](https://arxiv.org/pdf/1702.02284)
