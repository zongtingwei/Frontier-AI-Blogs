# Estimating AI productivity gains from Claude conversations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-25

Anthropic used its privacy-preserving analysis system (Clio) to sample 100,000 real Claude.ai conversations and had Claude estimate how long each task would take with and without AI assistance. It estimated tasks would average about 90 minutes without AI, and that AI speeds up individual tasks by roughly 80%; assuming full adoption within ten years with current models, this would raise annual US labor productivity growth by 1.8 percentage points, about double recent rates. Validation showed Claude's time estimates correlate across prompt variants at r=0.89–0.93 and achieve ρ=0.44 on a JIRA software-task benchmark, slightly below developers' own ρ=0.50, with estimates compressed—overestimating short tasks and underestimating long ones.

## Practical use

Useful for understanding a method to quantify AI productivity from real conversation data, the validation process (self-consistency checks and external benchmarks), and the macroeconomic extrapolation framework (Hulten theorem); its limitations analysis is a useful reference for evaluating similar AI productivity studies.

## Evidence and limitations

Time estimates are self-reported by Claude and lack validation against real-world data; the analysis excludes time users spend reviewing and editing outputs outside the conversation, which may overstate gains. The sample is drawn only from Claude.ai, introducing selection bias, and the 1.8% figure assumes full adoption with unchanged model capabilities—the blog explicitly frames it as an exploratory estimate based on current usage patterns, not a prediction.

[Source](https://www.anthropic.com/research/estimating-productivity-gains)
