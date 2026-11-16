# The Reactor: A Fast and Sample-Efficient Actor-Critic Agent for Reinforcement Learning (ICLR 2018 conference paper)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/297157d8a31af59aae274be010d977f776e6e51fc63bc0bd72a1ce907d33aeab.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This ICLR 2018 paper proposes the Reactor agent, combining the sample efficiency of off-policy experience replay with the time efficiency of asynchronous parallel training. Core contributions are: (1) Distributional Retrace(λ), which brings multi-step off-policy updates into distributional RL and generalizes to other multi-step policy evaluation algorithms; (2) the β-LOO policy gradient algorithm, using action values as baselines with truncated 1/µ coefficients to trade off bias and variance, reported to outperform TISLR; and (3) sequence-based prioritized replay (with lazy initialization and a Contextual Priority Tree built on an AVL tree, with O(ln n) insertion, deletion, and sampling) that exploits temporal correlation of TD errors to estimate priorities for unsampled sequences. The architecture uses an LSTM for observations, separate LSTMs for the policy and Q networks sharing convolutional layers, with blocked policy-head gradients, trained distributed on 10+1 or 20+1 workers. On 57 Atari 2600 games: with 200 million frames of training, Reactor achieves a median human-normalized score of 1.65 under random human starts, exceeding Rainbow's 1.53; under no-op starts Reactor scores 1.87, below Rainbow's 2.31. Ablations show prioritized replay contributes most, and the distributed version generalizes better under human starts. Training took less than 2 days on 10 machines, or under 1 day on 20 machines, to reach the reported then state-of-the-art performance.

## Practical use

Useful for RL researchers seeking to combine Retrace off-policy corrections, distributional value estimation, and prioritized sequence replay within an actor-critic framework. The appendix's β-LOO bias analysis, Contextual Priority Tree implementation details, and systematic comparison with Rainbow on n-step updates and exploration mechanisms offer concrete references for designing sample-efficient agents.

## Evidence and limitations

Results are based on 57 Atari 2600 games with a fixed single random seed, and the authors note no extensive cross-seed comparison was done; hyperparameters were tuned on only a 7-game subset, with batch size, sequence length, and prioritization hyperparameters unoptimized. Human starts and no-op starts evaluations differ, the ACER comparison scores come from that paper's curves and the authors note they are not directly comparable due to differing cumulative maximization handling, and training time depends on a 10-20 worker distributed setup, so conclusions are limited to this evaluation environment.

[Source](https://arxiv.org/pdf/1704.04651)
