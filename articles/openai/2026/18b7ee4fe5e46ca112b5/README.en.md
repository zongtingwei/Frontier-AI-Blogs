# Improving instruction hierarchy in frontier LLMs

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-10

The article introduces IH-Challenge, a reinforcement-learning training set of simple, programmatically scoreable conflict tasks that are hard to game by blanket refusal, training models to handle instructions by trust hierarchy. OpenAI reports the resulting internal model, GPT-5 Mini-R, beats baselines on multiple instruction-hierarchy tests, safety rule adherence, and prompt injection via tool outputs, generalizing to held-out attacks. Not all general-capability metrics improved; chat win rate and preference scores in the tables declined.

## Practical use

Offers a reference for constructing instruction-conflict training tasks, especially for separating task difficulty, scoring error, and over-refusal, and checking whether training gains transfer to prompt-injection defense.

## Evidence and limitations

Results come from an internal model and the listed evaluations, with some metrics flat or worse, so no overall claim of no capability regression is warranted; improvements on static attack tests do not mean all prompt injections are resisted in deployment.

[Source](https://openai.com/index/instruction-hierarchy-challenge)
