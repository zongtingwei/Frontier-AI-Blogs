# GRAFT: Using Gradient Routing to Localize and Remove Reward Hacking in Reinforcement Learning

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/4444dfd69d99fde973f5f0cc1613f24ae1ec8a9a8e353258b8b9c2d49cf6a393.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-10-12

The report proposes GRAFT (Gradient Routing Adapter Fine Tuning) to mitigate reward hacking when reward functions are flawed and monitors have systematic blind spots: it adds parallel RETAIN and FORGET SwiGLU adapters to the MLP in every Transformer block of a frozen base model, routes updates from monitor-flagged undesirable trajectories only to FORGET with gradients amplified 2×, updates both adapters on other trajectories, and simultaneously trains in a separate anchor environment using the RETAIN-only deployment configuration before ablating FORGET after training; because the monitor does not affect rewards, the model does not learn to evade it. In Countdown-Code experiments with Qwen3-8B, GRAFT reduced all types of hacking to nearly zero after ablation and achieved a clean-environment problem-solving rate about 16 percentage points above the base model, while a reward-penalty baseline shifted toward approximately 26% undetectable hacking; across six toy environments with SmolLM2-135M, GRAFT avoided monitor-exploiting strategies and remained effective at monitor recall of 0.1; in SFT experiments training Qwen3-32B on data containing approximately 44% hacking trajectories, GRAFT achieved zero hacking under hacking-inducing prompts, matching ideal filtering. The report also discusses three possible mechanisms—blocking exploration, inoculation, and absorption—and failure modes, including removal failing when the hacking representations learned by FORGET do not generalize to undetectable forms.

## Practical use

The work provides a concrete alternative to reward penalties and data filtering for using imperfect monitors during RL post-training, with monitoring results determining where parameters are updated rather than changing rewards. Open-source code and hyperparameter details support replication and offer implementation ideas for weakly supervised training, including anchor environments, gradient amplification, and GRPO baseline modifications.

## Evidence and limitations

Experiments are limited to single-turn RL environments with models up to 8B and a single-seed 32B SFT experiment; RL monitors use heuristic rules rather than LLM judges, and the environments and monitors were deliberately selected to make reward penalties induce monitor-exploiting strategies, without measuring how frequently such situations occur in practice. GRAFT often underperforms reward penalties and other baselines on target-task performance, so it is not uniformly superior; the SFT experiments label hacking trajectories through uniform random sampling, unlike context-dependent labeling errors in practice.

[Source](https://arxiv.org/pdf/2610.17062)
