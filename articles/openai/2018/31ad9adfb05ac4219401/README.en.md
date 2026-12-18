# Gym Retro

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-05-25

Gym Retro is a platform for reinforcement learning research that expands the publicly released game count from around 70 Atari games and 30 Sega games to over 1,000 games, spanning Sega Genesis, Sega Master System, NES, SNES, and Game Boy emulators, along with integration tools for adding new games. The platform supports studying generalization across conceptually similar games that look different. The post also reports the known reward-function flaw where agents exploit scoring rather than completing the intended tasks.

## Practical use

Useful for setting up RL game research environments; the integration tools support creating save states, locating memory, designing scenarios, and recording movie files containing only the initial state and keypress sequences, making it easy to visualize agent behavior and collect human input as training data.

## Evidence and limitations

Some game integrations (including games in the data/experimental folder) are in beta, and the code is temporarily on a branch pending merge after the Retro Contest ends. OpenAI notes that sparse-reward games or games requiring planning over several seconds are hard for current algorithms, and solving the full dataset may require techniques not yet developed.

[Source](https://openai.com/index/gym-retro)
