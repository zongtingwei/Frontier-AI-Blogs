# Learning to Cooperate, Compete, and Communicate

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-06-08

The article introduces MADDPG, a multi-agent algorithm using centralized training with decentralized execution. During training, each agent's individual critic can access all agents' observations and actions; at test time no central critic is needed, and agents act based on their own observations and predictions of other agents' behavior. OpenAI reports that the method outperformed DDPG on all tested tasks, demonstrating cooperative chasing, information passing, and collision avoidance behaviors.

## Practical use

Helps readers understand the difficulty posed by other agents' changing policies in multi-agent training, and how a centralized critic provides more effective learning signals for cooperation and communication.

## Evidence and limitations

Evidence is limited to the simulated tasks in the article, with no complete numerical or statistical details; it does not support inferring that multi-agent systems at arbitrary scales or in arbitrary real environments will learn stably.

[Source](https://openai.com/index/learning-to-cooperate-compete-and-communicate)
