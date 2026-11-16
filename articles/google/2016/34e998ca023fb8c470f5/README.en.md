# Deep Reinforcement Learning: From DQN to AlphaGo

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-06-17

The blog surveys deep reinforcement learning agents that learn from raw pixels and rewards. DQN used a Q-network with stored experiences and random replay to stabilize training, reaching human-level performance in almost half of 50 Atari games; later improvements increased mean Atari scores by 300% and achieved human-level performance in almost all games. A3C ran parallel agents across CPU threads with a shared model, reducing training time and resource use and reaching human-level performance on many Labyrinth tasks, while DPG and related methods addressed continuous control. AlphaGo combined self-play-trained value and policy networks with tree search, first defeating a professional player in October 2015 and beating Lee Sedol 4–1 in March 2016.

## Practical use

This is a historical index to early deep reinforcement learning methods, distinguishing experience replay, asynchronous policy learning, continuous control, and self-play with search across Atari, 3D navigation, robotics, and Go benchmarks.

## Evidence and limitations

The official contemporary overview reports results mainly from games and simulated control benchmarks, which do not establish general real-world capability. The 300% figure concerns mean Atari scores, and Gorila and A3C resource comparisons depend on their respective setups.

[Source](https://deepmind.google/blog/deep-reinforcement-learning)
