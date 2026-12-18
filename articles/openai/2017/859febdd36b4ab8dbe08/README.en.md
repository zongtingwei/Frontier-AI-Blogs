# Learning to Cooperate, Compete, and Communicate

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-06-08

The blog covers MADDPG, a multi-agent reinforcement learning algorithm proposed by OpenAI, which uses centralized learning with decentralized execution in an actor-critic structure: during training the critic sees all agents' observations and actions, while at test time each agent acts using only its own observations and predictions of others' behavior. The method outperforms DDPG across cooperative, adversarial, and communication tasks, for example four red agents learning to collaboratively chase two green agents, which learn to disperse and evade.

## Practical use

Readers learn why traditional decentralized RL (such as DDPG and deep Q-learning) struggles in multi-agent settings and how a centralized critic turns an unpredictable environment into a predictable one. It also shows a communication failure case where the listener ignores messages due to inconsistent speaker information, plus a proposed solution, useful for designing multi-agent cooperation and competition strategies.

## Evidence and limitations

The results come from OpenAI's preliminary research on self-designed simulated tasks with no real-world validation. The blog states the area still requires substantial research, and support for adversarial scenarios like conflicting reward structures is based on algorithm design descriptions rather than comprehensive evaluation.

[Source](https://openai.com/index/learning-to-cooperate-compete-and-communicate)
