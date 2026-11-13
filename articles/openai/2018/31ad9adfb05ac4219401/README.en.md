# Gym Retro

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-05-25

The article introduces the then-released full version of Gym Retro, extending public game coverage to over a thousand games across multiple emulators for studying cross-game generalization in reinforcement learning. Included integration tools support creating save states, locating memory, designing tasks, and recording and replaying keypress sequences. The article also presents a case of an agent looping for score, noting that algorithms of the time were strong on dense-reward tasks but struggled with sparse rewards and longer-horizon planning.

## Practical use

A platform-design reference for building multi-task RL evaluations, analyzing reward gaming, and saving agent trajectories and human demonstrations.

## Evidence and limitations

Some game integrations were still in beta at the time, and new games require users to supply their own ROMs. Platform expansion itself does not mean cross-game generalization has been achieved, and game scores may diverge from actual task completion.

[Source](https://openai.com/index/gym-retro)
