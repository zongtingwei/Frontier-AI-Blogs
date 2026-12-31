# Playco cut manual fixes 50% prototyping games with GPT-6 Astra

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-03

Playco used GPT-6 Astra while building Playbot, an AI IDE for professional game developers. The tool connects to engines like Unity and Godot, letting the model edit scenes, run and test games, verify changes, and work in parallel. From a themeless grey box prototype made of simple geometry, the team generated three themed game prototypes in one pass; most worked on first run, with only a cyberpunk version needing performance fixes. Compared with previous models, manual fixes dropped 50%, with improvements in spatial reasoning, reconstruction from reference images, responsive UI in Unity, and game feel.

## Practical use

Shows a concrete approach to having a model build, playtest, and self-verify changes inside a game engine, useful as a reference for wiring AI models into game engines for prototype iteration and evaluating the benefits.

## Evidence and limitations

Data is self-reported by Playco based on a small sample (three prototypes) from its grey box workflow, with no independent evaluation; the cited model capability improvements are the team's subjective observations and do not generalize.

[Source](https://openai.com/index/playco-game-prototyping-with-astra)
