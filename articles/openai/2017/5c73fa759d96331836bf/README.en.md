# Proximal Policy Optimization Algorithms

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/e78feadadbdbb0b601b3c2bcc81404722cd431a489b307545f9b7bea1e8c4f5b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-08-28

OpenAI's John Schulman et al. propose the PPO family of policy gradient methods, centered on a clipped surrogate objective LCLIP that clips the probability ratio rt(θ) to [1−ε, 1+ε] (e.g., ε=0.2) and takes the minimum of clipped and unclipped objectives, forming a pessimistic bound on policy performance. This allows multiple epochs of minibatch updates on the same sampled data, unlike vanilla policy gradient; an adaptive KL-penalty alternative and a combined actor-critic objective with value error, entropy bonus, and clipped GAE are also given. Experiments: on 7 MuJoCo tasks (1M timesteps, averaged over 21 runs), no-clip/no-penalty scored -0.39 while clipping ε=0.2 scored best at 0.82, beating fixed and adaptive KL penalties; PPO beat TRPO, CEM, A2C on nearly all continuous-control tasks and worked on Roboschool 3D humanoid running, turning, and getting-up tasks; on 49 Atari games, PPO beat ACER 30–18 and A2C 1 by full-game average reward, while by last-100-episode average reward ACER won 28 and PPO 19.

## Practical use

Directly usable to implement or reproduce PPO: the report gives the clipped surrogate derivation, adaptive KL update rules, actor-critic pseudocode, and full hyperparameter tables for MuJoCo, Roboschool, and Atari experiments (e.g., T=2048, 10 epochs, γ=0.99, λ=0.95), easing hyperparameter selection and baseline comparison.

## Evidence and limitations

Results are the authors' 2017 empirical comparisons on specific benchmarks (MuJoCo -v1, Roboschool, the then-current 49 Atari games); sample-efficiency advantages are empirical claims, and the KL penalty underperformed only within the tested tasks and hyperparameter ranges. On Atari, PPO and ACER each win under different metrics, and the report does not cover later environments or larger-scale applications.

[Source](https://arxiv.org/pdf/1707.06347)
