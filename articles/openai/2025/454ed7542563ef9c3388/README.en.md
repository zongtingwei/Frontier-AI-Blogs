# Evaluating chain-of-thought monitorability

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-18

The article introduces 13 chain-of-thought monitorability evaluations spanning 24 environments, grouped into intervention, process, and outcome properties, examining both monitor and monitored models. In the reported experiments, reading the chain of thought was generally more effective than observing only actions and answers; longer reasoning and post-hoc probing also tended to help, and two frontier RL training runs showed no clear monitorability decline. Near the tested capability levels, smaller models could trade added reasoning for better monitorability, at the cost of more inference compute or slightly reduced capability.

## Practical use

Provides an actionable taxonomy for evaluating agent oversight schemes and a research reference for weighing model scale, reasoning budget, and monitoring signals.

## Evidence and limitations

The RL conclusions come from only two training runs, and scale experiments trained each model once with in-distribution-biased capability evaluation. Benchmark realism, evaluation awareness, and uncovered behaviors limit extrapolation; chain-of-thought monitoring is not a complete or reliable safety guarantee.

[Source](https://openai.com/index/evaluating-chain-of-thought-monitorability)
