# Rocket generates agency-grade websites from a single prompt with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Rocket.new generates multi-page websites with forms, navigation, and design decisions from a single natural-language prompt. Its seven-layer decision architecture routes tasks across Claude models: Opus 4.6 handles deep research on site architecture and user flows, Sonnet 4.5 generates HTML/CSS/JavaScript code, and Haiku 4.5 handles speed- and cost-sensitive lightweight tasks. The team says they tuned system prompts and context through hundreds of experiments so Sonnet 4.5 can produce animation- and media-rich modern designs without iteration.

## Practical use

Shows engineering practice for multi-model routing and internal evaluation tools, with reference points on how to allocate tasks across Claude models by quality, cost, and speed, and how to improve generative design quality without switching models.

## Evidence and limitations

This is a company self-reported case (officially published by Anthropic); cost and time comparisons (roughly $200 and 15 minutes versus about $20,000 and a month for a traditional agency) and user counts come from Rocket and are not independently verified. Design quality judgments are subjective, and the website redesign feature and Agent SDK experiments are at an early stage.

[Source](https://claude.com/customers/rocket)
