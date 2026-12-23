# OpenAI Releases IH-Challenge: Reinforcement Learning to Improve Instruction Hierarchy in Frontier LLMs

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-10

OpenAI introduced IH-Challenge, a reinforcement learning training dataset for teaching models to resolve instruction conflicts according to the trust hierarchy System > developer > user > tool. Tasks follow three principles: instructions are simple, gradable objectively with a simple Python script, and offer no cross-task shortcuts. OpenAI reports that its internal model GPT-5 Mini-R, trained on the dataset, improved on multiple instruction-hierarchy benchmarks — e.g., TensorTrust (dev-user) rose from 0.76 to 0.91 — with no regression on capability evals like GPQA Diamond, greater responsiveness to system-prompt safety rules, and more robustness to prompt-injection attacks in tool outputs.

## Practical use

Shows how objectively gradable RL task design avoids training pitfalls such as LLM-judge misjudgments and over-refusal; researchers can directly use the public IH-Challenge dataset to reproduce instruction-hierarchy training experiments.

## Evidence and limitations

Results come from OpenAI's self-reported internal model GPT-5 Mini-R, with benchmark scores as reported in the blog; Chat WinRate and Preference Score slightly declined (-0.05 and -0.06), and the prompt-injection robustness gains are based on static evals, with no claim of full defense against real attacks.

[Source](https://openai.com/index/instruction-hierarchy-challenge)
