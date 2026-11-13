# OpenAI Five

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-06-25

The article describes OpenAI Five, a team of five neural networks trained via large-scale PPO self-play without human game data, which under restricted rules defeated amateur teams and won some semi-pro practice matches. Each hero gets a separate LSTM, and the system learns cooperation and long-term strategy through reward design, training randomization, and gradually increasing team reward weight. Challenging top professional teams remained a goal at the time, and the article does not report achieving it.

## Practical use

A concrete case study for long-horizon reinforcement learning, multi-agent cooperation, and distributed training, also showing how historical opponent sampling and environment randomization aid exploration.

## Evidence and limitations

Results come from matches with restricted heroes and game mechanics; item builds, skill leveling, and courier management still involve scripting. The system reads game state directly and reacts faster than humans, so the results cannot demonstrate full professional-level play or generalization to real-world tasks.

[Source](https://openai.com/index/openai-five)
