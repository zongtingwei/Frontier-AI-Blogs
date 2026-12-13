# Claude Models Explained: Choosing the Best Model for Your Use Case

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-24

The article explains the Claude model family (Mythos/Fable, Opus, Sonnet, Haiku), their positioning, and suitable use cases, recommending starting by default with the smartest model and adjusting the effort level, since a stronger model may cost less per task. It offers four questions for model selection—task difficulty, latency needs, access restrictions, and unit economics—and introduces the advisor strategy, where a cheaper model calls a stronger model to check its plans when needed: on SWE-bench Pro, Sonnet 5 with a Fable 5 advisor reaches about 90% of Fable 5's score at 63% of the price.

## Practical use

Helps developers match models across intelligence, speed, and cost: use the four-question framework for per-task selection, apply the advisor strategy to cut multi-agent costs, and follow the article's approach of deciding with real workloads or custom evaluations instead of saturated benchmarks.

## Evidence and limitations

The content is Anthropic's official selection guidance, with capability descriptions based on self-reported benchmarks (e.g., GDPval-AA, Terminal-Bench 2.1) and example data. Mythos is available only to organizations under Project Glasswing, and pricing and availability change over time, so official documentation should be consulted.

[Source](https://claude.com/resources/articles/claude-models-explained-choosing-the-best-model-for-your-use-case)
