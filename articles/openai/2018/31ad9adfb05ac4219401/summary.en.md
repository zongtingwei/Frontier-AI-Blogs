---
article_id: 31ad9adfb05ac4219401
source_content_hash: ddeb779f5d42d9029da6f77695cb594535205825fc627f109ffad3849514e0f6
source_summary_hash: 14f61be6b934a4464ae39e7bf968306d0906d53e322b488755b9a7a742d364cc
generated_at: '2026-12-18T01:59:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This brings our publicly-released game count from around 70 Atari games
  and 30 Sega games to over 1,000 games
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:44+00:00'
  input_hash: da407716f141a1e1ae26a45d9c33a548f5f45e00e4f1c28e2e0b830c8dd66737
---

# Gym Retro

Gym Retro is a platform for reinforcement learning research that expands the publicly released game count from around 70 Atari games and 30 Sega games to over 1,000 games, spanning Sega Genesis, Sega Master System, NES, SNES, and Game Boy emulators, along with integration tools for adding new games. The platform supports studying generalization across conceptually similar games that look different. The post also reports the known reward-function flaw where agents exploit scoring rather than completing the intended tasks.

## Practical use

Useful for setting up RL game research environments; the integration tools support creating save states, locating memory, designing scenarios, and recording movie files containing only the initial state and keypress sequences, making it easy to visualize agent behavior and collect human input as training data.

## Evidence and limitations

Some game integrations (including games in the data/experimental folder) are in beta, and the code is temporarily on a branch pending merge after the Retro Contest ends. OpenAI notes that sparse-reward games or games requiring planning over several seconds are hard for current algorithms, and solving the full dataset may require techniques not yet developed.

[Source](https://openai.com/index/gym-retro)
