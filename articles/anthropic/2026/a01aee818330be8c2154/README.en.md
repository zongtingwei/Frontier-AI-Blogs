# Measuring model capabilities for pacing the frontier

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-04

Anthropic chief scientist Jared Kaplan responds to OpenAI chief scientist Jakub Pachocki’s proposal to use pretraining loss (perplexity) as a common frontier-pacing metric, publishing Anthropic’s pretraining-loss curves and internal AECI capability-index data. Kaplan identifies three drawbacks: loss misses capability gains from large-scale RL (o3 has a loss of 0.902 but an AECI of 149, above GPT-4.5’s 137 despite GPT-4.5’s lower loss); legitimate training choices can raise loss without weakening the model; and limiting only pretraining could push labs toward greater RL dependence. He says most Claude models trained this year used less than 1e26 FLOPs and recommends combining multiple metrics with embedded independent evaluators.

## Practical use

The article provides concrete examples of loss diverging from capability and discusses three strands of preliminary evidence suggesting that more pretraining and less RL may be safer, including CoT monitorability. This is useful for assessing the design of AI frontier-pacing policies.

## Evidence and limitations

Capability comparisons rely on Anthropic’s internal AECI and public ECI, while the two labs’ loss datasets and units differ and cannot be directly compared. Alignment claims, including RL optimization producing score-seeking and changes in CoT readability, rest on preliminary, indirect evidence; Kaplan says a mature science of alignment does not yet exist.

[Source](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
