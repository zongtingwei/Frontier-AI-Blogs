# Evolution Strategies as a Scalable Alternative to Reinforcement Learning: Technical Report

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/16ed1ee42f14c9d79be64f23c95a87ac6056962570833d75209ce455c813c77f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report explores Evolution Strategies (ES), a black-box optimization algorithm, as an alternative to MDP-based Q-learning and policy-gradient methods: it applies isotropic Gaussian perturbations to policy parameters and stochastic gradient ascent using a score-function estimator, requiring only scalar returns from complete episodes rather than backpropagation or value-function approximation, with virtual batch normalization improving Atari exploration reliability alongside antithetic sampling, rank-based fitness shaping, and weight decay. Shared random seeds allow each worker to communicate only scalars, enabling near-linear parallel speedups: training took about one hour per Atari game on 720 Amazon EC2 CPUs, while the MuJoCo 3D Humanoid walking task was solved in under 10 minutes on 1,440 CPU cores. ES matched A3C’s final performance on most Atari games using 3–10 times as much data, performing better on 23 games and worse on 28, and matched TRPO’s final policy performance on MuJoCo with no more than 10 times the samples while achieving up to three times better sample efficiency in simple environments; the report also analyzes variance advantages of smoothing in parameter space rather than policy gradients’ action-space smoothing and demonstrates invariance to the frame-skip parameter.

## Practical use

The report explains how to parallelize black-box optimization at scale for neural-network policy training and when ES may be useful relative to policy gradients, including long episodes, delayed rewards, and settings without a value function. Algorithms 1 and 2 and the parallel implementation details provide practical references.

## Evidence and limitations

Results cover MuJoCo continuous control and 51 Atari 2600 games, with Atari scores based on deterministic-policy evaluation averaged over 10 reruns and comparisons limited to DQN, A3C, and HyperNEAT results reported at the time. ES was less sample-efficient than A3C and was not validated in supervised learning; the report notes that random finite-difference methods can require a number of steps growing linearly with parameter dimension in the worst case, with practical performance depending on the problem’s intrinsic dimensionality.

[Source](https://arxiv.org/pdf/1703.03864)
