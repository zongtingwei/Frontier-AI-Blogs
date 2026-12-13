# Evolved Policy Gradients: Meta-Learning Differentiable Loss Functions for RL with Evolution Strategies

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/4cd39c0dea34be4771024b78a7765ff4a6796273878092e85fcf4bb1ffad0018.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-04-29

Evolved Policy Gradients (EPG), by Rein Houthooft, Richard Y. Chen and others from OpenAI, UC Berkeley, and MIT, uses evolution strategies as an outer-loop optimizer to evolve a differentiable loss function, built from temporal convolutions over the agent's history; in the inner loop the policy is trained by gradient descent on this loss to maximize return across a task distribution. On randomized MuJoCo continuous control environments (RandomHopper, RandomWalker, RandomReacher, DirectionalHopper, GoalAnt, Fetch, etc., with randomized gravity, friction, masses, link lengths, or goal positions), EPG adapts faster than tuned PPO at test time and requires no reward observations at test time (rewards were used in the ES objective during training); the learned loss produces exploratory behavior and adaptively scales gradient update magnitudes. Compared with MAML and RL2, EPG's loss generalizes better to out-of-distribution tasks (e.g., GoalAnt goals extending from the positive to the negative x-axis), where RL2 and MAML overfit to the training distribution, though RL2 is faster on in-distribution tasks; the report also examines jointly evolving the policy initialization (EPG+I) and transfer to longer training horizons and different policy architectures.

## Practical use

Shows how black-box evolutionary optimization can meta-learn RL loss functions and how such learned losses compare with policy-level meta-learning methods like MAML and RL2 in speed, exploration, and out-of-distribution generalization; code was released at github.com/openai/EPG, enabling reproduction of the MuJoCo randomized-environment experiments.

## Evidence and limitations

Results are limited to the tested randomized MuJoCo continuous control environments, each requiring separate meta-training; the learned loss may not transfer to very different tasks (e.g., Space Invaders). Computation is extremely expensive (e.g., RandomReacher experiments needed roughly 196 million steps per inner-loop worker), and EPG trades performance for generality—standard RL losses remain more broadly applicable.

[Source](https://arxiv.org/pdf/1802.04821)
