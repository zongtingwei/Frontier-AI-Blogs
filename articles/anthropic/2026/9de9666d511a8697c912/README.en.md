# Designing AI-resistant technical evaluations

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-21

The article recounts three iterations of Anthropic's performance engineering hiring exercise: candidates first optimized programs on a simulated accelerator, but as Claude improved, timed scores no longer distinguished the strongest candidates from the model. After trying harder optimization problems, the authors moved to novel puzzles built on a highly restricted instruction set and incorporated judgment about when to invest in debugging tools. They also released the original problems, noting that under untimed conditions the best human solutions still beat the model results reported in the piece.

## Practical use

Provides calibration ideas for AI-assisted technical hiring, reminding designers to check model baselines, time budgets, tool-use judgment, and real-world job representativeness simultaneously.

## Evidence and limitations

Evidence comes from a single team's hiring and internal model testing; some results depend on manual prompting, thinking budgets, and the run harness, the new problems' effectiveness shows only early signs, and some work realism was sacrificed.

[Source](https://www.anthropic.com/research/AI-resistant-technical-evaluations)
