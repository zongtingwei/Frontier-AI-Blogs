# Evaluating chain-of-thought monitorability

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-18

OpenAI proposes a framework for evaluating chain-of-thought monitorability, consisting of 13 evaluations with 24 environments, grouped into three archetypes: intervention, process, and outcome properties. The study finds that most mainstream frontier reasoning models are fairly monitorable, and that monitoring chains of thought is clearly better than monitoring only behavior and final outputs in nearly all scenarios; monitorability increases the longer a model thinks, and current frontier-scale RL training did not noticeably reduce monitorability. When deploying at low reasoning effort, a smaller model at higher reasoning effort can be used to gain monitorability at the cost of extra inference compute, which the authors call the "monitorability tax."

## Practical use

Shows how the three types of monitorability evaluations are designed and their main findings, useful for building an evaluation system for reasoning-model chain-of-thought monitoring; the "monitorability tax" and follow-up-questioning practices offer references for trading off capability against monitoring when deploying.

## Evidence and limitations

RL results come from only two training runs and are indicative only; monitorability loss at larger RL scale cannot be ruled out, pretraining-scale experiments trained each model once without accounting for training variance, and capability evaluation is limited to in-distribution tasks like math, science, and coding. The evaluations are controlled benchmarks that may suffer from insufficient realism or evaluation awareness, so results may not generalize to detecting real-world misbehavior; follow-up questioning was a preliminary experiment exploring only a few question formats.

[Source](https://openai.com/index/evaluating-chain-of-thought-monitorability)
