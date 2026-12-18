# OpenAI Baselines: DQN

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-05-24

OpenAI open-sourced its Baselines project to reproduce reinforcement learning algorithms with performance matching published results, releasing DQN plus three variants (Double Q Learning, Prioritized Replay, Dueling DQN). The post offers implementation best practices: compare against random-action baselines, watch for silent bugs that don't error out (six of ten popular reimplementations sampled were found buggy), inspect observations from the agent's perspective with Gym's play function, fix bugs before tuning hyperparameters (epsilon decays to 0.1 within the first 1 million steps and to 0.01 over the next 24 million steps), and note that the two readings of error clipping in the paper correspond to Huber Loss.

## Practical use

Helps RL researchers avoid silent reproduction errors, use verified DQN implementations and trained agents, and compare variants via Atari benchmark scores provided in an iPython notebook.

## Evidence and limitations

Further algorithms were planned for monthly release, so coverage was incomplete at publication. Performance benchmarks cover only Atari games, and the bug estimate came from a spot check of ten popular reimplementations rather than a comprehensive survey.

[Source](https://openai.com/index/openai-baselines-dqn)
