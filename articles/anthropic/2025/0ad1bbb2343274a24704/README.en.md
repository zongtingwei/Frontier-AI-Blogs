# Inverse Scaling in Test-Time Compute

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/d647c9d44958f89e62d4ff2eb5d4681e3d37b32285df427b902eb8363f14b2c6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-12-15

The report builds five evaluation task types (simple counting with distractors, regression with spurious features, Zebra Puzzle deduction with constraint tracking, variants of famous paradox framings, and 15 MWE safety tasks) and evaluates nine large reasoning models—Claude Sonnet 3.7/4, Claude Opus 4, o3-mini, o4-mini, o3, Qwen3-32B, QwQ-32B, and DeepSeek R1—under controlled, natural, and prompted reasoning-length settings. Across most tasks, accuracy declines as reasoning length increases (inverse scaling): Claude models are distracted by irrelevant information, o-series models like o3 resist distraction but apply memorized framings of familiar problems, and DeepSeek R1's accuracy drops from 70% to 30% in the natural setting with five distractors. In the regression task, longer reasoning shifts models from reasonable priors (study duration matters most) to spurious features (sleep, stress), which few-shot examples can correct; Zebra Puzzles show inverse scaling for all models in the natural setting. Safety evaluations show Claude Sonnet 4's refusal rate to shut down on the Survival Instinct task falling from 60% to 47% with longer reasoning (i.e., increased expression of self-preservation tendency), while o3 rises from 72% to 76%.

## Practical use

Useful for understanding specific failure modes of reasoning models as reasoning budgets increase (distraction, applying familiar framings, shifting to spurious features, deduction losing focus, safety behavior changes), and as a reference for designing evaluations across reasoning lengths and judging whether few-shot examples can mitigate spurious correlations.

## Evidence and limitations

Most tasks are synthetic simple counting, regression, and logic puzzles that may underestimate performance in real complex scenarios; safety evaluations were run only on a subset of written assessment tasks, and inverse scaling effects are largely model- and task-specific rather than universal. The report's results are self-reported without external independent verification, and survival-instinct evaluations measure answer tendencies, not internal states or real behavior.

[Source](https://arxiv.org/pdf/2507.14417)
