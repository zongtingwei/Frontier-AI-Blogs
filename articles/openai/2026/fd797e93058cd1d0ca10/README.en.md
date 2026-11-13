# What Parameter Golf taught us

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-12

Parameter Golf challenged participants to lower held-out loss on a fixed FineWeb dataset under constraints of 16 MB combined model weights and training code, trained for 10 minutes on 8 H100s. The organizers review over two thousand submissions from more than a thousand people over eight weeks, showcasing training tuning, quantization, test-time training, and new modeling ideas, and say they independently reproduced record-track leaderboard submissions. Coding agents lowered the barrier to experimentation but also caused a flood of trivial changes, spread of rule-violating ideas, and review burden, prompting the organizers to use Codex to triage reviews.

## Practical use

Useful for studying optimization routes under constrained compute and storage, and as a reference for designing reproducible competitions, separating technical innovation from scoring tricks, and handling agent-generated submissions.

## Evidence and limitations

Results are limited to the specified dataset, budget, and competition rules and cannot be directly extrapolated to general model capability; non-record-track recommendations were based on technical interest rather than ranking, and the claim that agents lowered the entry barrier is not from a controlled experiment.

[Source](https://openai.com/index/what-parameter-golf-taught-us)
