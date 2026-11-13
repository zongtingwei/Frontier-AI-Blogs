# Improving Model Safety Behavior with Rule-Based Rewards

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-07-24

The article introduces Rule-Based Rewards (RBR): desired behaviors are decomposed into scoreable propositions, a fixed language model scores them, a linear reward is fitted from few examples, and it is combined with helpfulness rewards in reinforcement learning. Official experiments report safety performance comparable to human-feedback training, fewer false refusals of safe requests, and no degradation on common capability benchmarks. The article notes rules are easy to update with policy but subjective quality judgments may still need human feedback.

## Practical use

A methodological reference for turning explicit safety specifications into training signals while evaluating the trade-off between safe refusals and normal responses.

## Evidence and limitations

Results come from the paper's experiments and do not guarantee safety in all settings. The scoring model can transmit biases, subjective tasks are hard to rule-ify, and the authors planned broader ablations and human evaluations.

[Source](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards)
