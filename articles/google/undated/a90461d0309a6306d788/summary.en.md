---
article_id: a90461d0309a6306d788
source_content_hash: d82df93116e2818b97e06f9635d9c86fc0bd17c2f06f53dfa4ec0efd19a1ab77
source_summary_hash: 7cda480dfe90a73c3c0956969516d5a26d2adb65ede28c2628b17f0c0a0cc6b2
generated_at: '2026-11-16T15:51:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Reactor reaches state-of-the-art performance after 200 million frames
  and less than a day of training
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: 8761c87b8e45f51302aedf3bc366d645fec21642db8e509f6ab204f6f4217fc3
---

# The Reactor: A Fast and Sample-Efficient Actor-Critic Agent for Reinforcement Learning (ICLR 2018 conference paper)

This ICLR 2018 paper proposes the Reactor agent, combining the sample efficiency of off-policy experience replay with the time efficiency of asynchronous parallel training. Core contributions are: (1) Distributional Retrace(λ), which brings multi-step off-policy updates into distributional RL and generalizes to other multi-step policy evaluation algorithms; (2) the β-LOO policy gradient algorithm, using action values as baselines with truncated 1/µ coefficients to trade off bias and variance, reported to outperform TISLR; and (3) sequence-based prioritized replay (with lazy initialization and a Contextual Priority Tree built on an AVL tree, with O(ln n) insertion, deletion, and sampling) that exploits temporal correlation of TD errors to estimate priorities for unsampled sequences. The architecture uses an LSTM for observations, separate LSTMs for the policy and Q networks sharing convolutional layers, with blocked policy-head gradients, trained distributed on 10+1 or 20+1 workers. On 57 Atari 2600 games: with 200 million frames of training, Reactor achieves a median human-normalized score of 1.65 under random human starts, exceeding Rainbow's 1.53; under no-op starts Reactor scores 1.87, below Rainbow's 2.31. Ablations show prioritized replay contributes most, and the distributed version generalizes better under human starts. Training took less than 2 days on 10 machines, or under 1 day on 20 machines, to reach the reported then state-of-the-art performance.

## Practical use

Useful for RL researchers seeking to combine Retrace off-policy corrections, distributional value estimation, and prioritized sequence replay within an actor-critic framework. The appendix's β-LOO bias analysis, Contextual Priority Tree implementation details, and systematic comparison with Rainbow on n-step updates and exploration mechanisms offer concrete references for designing sample-efficient agents.

## Evidence and limitations

Results are based on 57 Atari 2600 games with a fixed single random seed, and the authors note no extensive cross-seed comparison was done; hyperparameters were tuned on only a 7-game subset, with batch size, sequence length, and prioritization hyperparameters unoptimized. Human starts and no-op starts evaluations differ, the ACER comparison scores come from that paper's curves and the authors note they are not directly comparable due to differing cumulative maximization handling, and training time depends on a 10-20 worker distributed setup, so conclusions are limited to this evaluation environment.

[Source](https://arxiv.org/pdf/1704.04651)
