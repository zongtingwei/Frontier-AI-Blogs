# Equivalence Between Policy Gradients and Soft Q-Learning Under Entropy Regularization

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/50523490ab88188d7582918a4060b06eb247da5cc6e6a953abfec6458538edad.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-10-14

Within reinforcement learning with a KL penalty relative to a reference policy, the report extends its analysis from multi-armed bandits to Markov decision processes, decomposes Q into a state value and a log-probability term relative to the reference policy, and proves that, with matched sampling and targets, the expected n-step soft Q-learning loss gradient equals a temperature-scaled policy gradient plus a value-fitting gradient; it also shows that correctly entropy-regularized returns must include future entropy and connects damped Q-regression with natural policy gradients under conditions including a fixed value function. Atari A2C comparisons using identical hyperparameters, 320 million training frames, and three random seeds find comparable or possibly slightly better performance when entropy enters the return; another experiment retains A2C's data collection and update procedures and adjusts policy- and value-head gradient weights, producing nearly identical online Q-learning and policy-gradient learning curves on most games without a target network or an epsilon-exploration schedule. At a temperature of 0.01, however, the unadjusted equivalence implies a value-loss weight of 100, far above the commonly used 0.5, and destabilizes both methods, showing that theoretical equivalence does not guarantee equal practical performance from simply replacing update formulas.

## Practical use

The work offers a theoretical reference for understanding value-based and actor–critic methods together, checking whether returns include all entropy terms and whether value-loss weights match the temperature. It also informs controlled algorithm comparisons that hold sampling procedures and network architectures constant.

## Evidence and limitations

The equivalence concerns expected gradients under specific conditions; finite-sample gradients and their variances may differ, so it does not establish complete equivalence between all Q-learning and policy-gradient algorithms. The Atari experiments are limited in scale, with only two runs per game in the DQN comparison, and gains from entropy rewards may reflect constant rewards encouraging longer episodes rather than the soft update itself.

[Source](https://arxiv.org/pdf/1704.06440)
