# UNREAL: Reinforcement Learning with Unsupervised Auxiliary Tasks

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/325d47327e008eb8606ece1017e1812607402cada7ce79b5f0d490ef2c816d96.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-11-16

The paper proposes the UNREAL agent, which augments an A3C CNN-LSTM baseline with three auxiliary tasks: pixel control (n-step Q-learning to maximize pixel change in grid regions of the input), reward prediction (predicting positive/negative/zero reward of the next frame from three-frame history with skewed sampling of reward events), and value function replay (extra value regression from a 2k-experience replay buffer). The auxiliary tasks share the CNN and LSTM representation with the main policy and are optimized in a joint loss without extra environment supervision. On 13 first-person 3D Labyrinth levels UNREAL averages 87% expert human normalized score (vs 54% for A3C), with median rising from 45% to 92%, learning roughly 10x faster on average (median 11x, up to 18x) using under 10% of A3C's data; on 57 Atari games it averages 880% and median 250% human normalized score, beating A3C (853%) and Prioritized Dueling DQN (592%), and is more robust to learning rate and entropy cost hyperparameters. Ablations show all three tasks contribute, pixel control beats input change prediction, and input reconstruction actually lowers final scores.

## Practical use

Useful for understanding how auxiliary control and prediction tasks over shared representations speed up RL in sparse-reward settings; the ablation design and hyperparameter robustness analysis serve as an evaluation template; the finding that pixel control outperforms pure reconstruction directly informs auxiliary task design.

## Evidence and limitations

Results come only from simulated environments (57 Atari games and 13 Labyrinth levels), and human-normalized scores depend on the expert test benchmarks of that time; the authors note the auxiliary policies are not used directly, and feature control combined with other tasks was preliminary. Hyperparameter sweeps used 50 random settings per game, and cross-environment generalization was not verified.

[Source](https://arxiv.org/pdf/1611.05397)
